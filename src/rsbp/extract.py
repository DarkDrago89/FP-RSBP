"""Ekstraksi entitas berbasis kamus, penetapan JobRole, dan agregasi graf.

Bagian Pradipta (ekstraksi entitas, JobRole, co-occurrence). Keluaran di data/processed:

- ``evidence.csv``: satu baris per penyebutan entitas (span asli, alias, metode, versi aturan).
- ``entry_predictions.csv``: himpunan Technology/Skill dan JobRole per entri (untuk evaluasi).
- ``nodes.csv`` dan ``edges.csv``: kontrak impor Neo4j. Bobot dihitung ulang dari evidence
  unik sehingga menjalankan ulang tidak menggandakan nilai.

Pencocokan memakai batas token khusus teknologi: ``(?<![\\w.#+])alias(?![\\w#+])`` sehingga
Java tidak cocok di dalam JavaScript, JS tidak cocok di dalam Node.js, .NET tidak cocok di
dalam ASP.NET, dan C tidak cocok di dalam C++/C#.
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

from rsbp.taxonomy import Knowledge, load_knowledge
from rsbp.text import match_view

RULE_VERSION = "kamus-v1"
LEFT = r"(?<![\w.#+])"
RIGHT = r"(?![\w#+])"

# Alias bermakna ganda yang ditolak bila diikuti pola tertentu.
NEGATIVE_FOLLOW = {
    "excel": re.compile(r"\s+(in|at|as|di)\b"),
    "react": re.compile(r"\s+(to|quickly|fast|promptly|accordingly|cepat)\b"),
    "reporting": re.compile(r"\s+(to|directly|langsung)\b"),
    "reports": re.compile(r"\s+(to|directly|langsung)\b"),
    "spring": re.compile(r"\s+(semester|season)\b"),
    "swift": re.compile(r"\s+(response|action|decision|resolution)\b"),
    "sketch": re.compile(r"\s+(out|ideas)\b"),
    # "Python (Programming Language)": nama bahasa sudah ditangkap; ini bukan skill pengembangan PL.
    "programming": re.compile(r"\s+languages?\b"),
}
# Alias pendek (Go, R, C) hanya diterima sebagai item daftar bahasa pemrograman.
LIST_BEFORE = re.compile(r"(?:^|[,/(;:]|\b(?:and|or|dan|atau|such as|seperti|like|e\.g\.|in|with|using|menggunakan|dengan|of))\s*$")
LIST_AFTER = re.compile(r"^\s*(?:$|[,/);.]|\b(?:and|or|dan|atau|language|programming|lang)\b)")
PROGRAMMING_CONTEXT = re.compile(r"programming|pemrograman|bahasa|language|coding|developer")
# Pola USES_TECH: skill ... (using|with|...) ... teknologi dalam jarak dekat.
USES_LINK = re.compile(r"\b(using|use|with|menggunakan|dengan|via|berbasis|based on|in|on|pada)\b")
USES_MAX_GAP = 60


@dataclass(frozen=True)
class Mention:
    label: str
    name: str
    alias: str
    start: int
    end: int
    method: str = "dictionary"


def _alias_regex(alias: str) -> str:
    parts = [re.escape(part) for part in alias.casefold().split()]
    return r"\s+".join(parts)


class Extractor:
    def __init__(self, knowledge: Knowledge):
        self.knowledge = knowledge
        self.lookup: dict[str, tuple[str, str]] = {}
        for table in (knowledge.technologies, knowledge.skills):
            for entity in table.values():
                for alias in entity.aliases:
                    self.lookup[" ".join(alias.casefold().split())] = (entity.label, entity.name)
        ordered = sorted(self.lookup, key=len, reverse=True)
        self.pattern = re.compile(LEFT + "(?:" + "|".join(_alias_regex(a) for a in ordered) + ")" + RIGHT)

        self.short_lookup = {}
        for tech in knowledge.technologies.values():
            for alias in tech.short_aliases:
                self.short_lookup[alias.casefold()] = tech.name
        self.short_pattern = (re.compile(LEFT + "(?:" + "|".join(map(re.escape, self.short_lookup)) + ")" + RIGHT)
                              if self.short_lookup else None)

        self.role_patterns = []
        for role in knowledge.roles.values():
            for pattern in role.title_patterns:
                self.role_patterns.append((role.priority, -len(pattern), role.name, pattern,
                                           pattern in role.text_patterns))
        self.role_patterns.sort()
        self.role_regex = {p[3]: re.compile(LEFT + _alias_regex(p[3]) + RIGHT) for p in self.role_patterns}
        self.default_role = {domain: role.name for role in knowledge.roles.values()
                             for domain in role.default_for}

    # ---- entitas ---------------------------------------------------------
    def mentions(self, text: str) -> list[Mention]:
        view = match_view(text)
        found = []
        for match in self.pattern.finditer(view):
            alias = " ".join(match.group().split())
            negative = NEGATIVE_FOLLOW.get(alias)
            if negative and negative.match(view, match.end()):
                continue
            label, name = self.lookup[alias]
            found.append(Mention(label, name, text[match.start():match.end()], match.start(), match.end()))
        found += self._short_mentions(text, view, found)
        return sorted(found, key=lambda m: (m.start, m.end))

    def _short_mentions(self, text: str, view: str, found: list[Mention]) -> list[Mention]:
        if not self.short_pattern:
            return []
        languages = {m.name for m in found if m.label == "Technology"
                     and "Programming Language" in self.knowledge.technologies[m.name].parents}
        if not languages and not PROGRAMMING_CONTEXT.search(view):
            return []
        taken = [(m.start, m.end) for m in found]
        result = []
        for match in self.short_pattern.finditer(view):
            start, end = match.span()
            if any(s < end and start < e for s, e in taken):
                continue
            if end < len(view) and view[end] == "-":
                continue
            if not (LIST_BEFORE.search(view[max(0, start - 12):start]) and LIST_AFTER.match(view[end:end + 14])):
                continue
            name = self.short_lookup[match.group()]
            if not (languages - {name}):
                continue
            result.append(Mention("Technology", name, text[start:end], start, end, "short_alias_list"))
        return result

    # ---- peran -----------------------------------------------------------
    def role_from(self, text: str, explicit_only: bool) -> tuple[str, str] | None:
        view = match_view(text)
        for _, _, role, pattern, is_text_pattern in self.role_patterns:
            if explicit_only and not is_text_pattern:
                continue
            match = self.role_regex[pattern].search(view)
            if match:
                return role, text[match.start():match.end()]
        return None

    def dominant_domain_role(self, mentions: list[Mention]) -> tuple[str, str] | None:
        counts = Counter()
        for mention in {(m.label, m.name) for m in mentions}:
            for domain in self.knowledge.entity_domains(*mention):
                if self.knowledge.level_of(domain) == 2 and domain not in ("Programming Language", "Office Tool"):
                    counts[domain] += 1
        if not counts:
            return None
        ranked = counts.most_common()
        if len(ranked) > 1 and ranked[0][1] == ranked[1][1]:
            return None
        domain = ranked[0][0]
        role = self.default_role.get(domain)
        return (role, f"domain dominan {domain} ({ranked[0][1]})") if role else None

    def assign_role(self, title: str, text: str, mentions: list[Mention]) -> tuple[str, str, str]:
        if title:
            found = self.role_from(title, explicit_only=False)
            if found:
                return found[0], "title", found[1]
        found = self.role_from(text, explicit_only=True)
        if found:
            return found[0], "text_explicit", found[1]
        found = self.dominant_domain_role(mentions)
        if found:
            return found[0], "dominant_domain", found[1]
        return "Unknown", "unknown", ""


def uses_tech_pairs(text: str, mentions: list[Mention]) -> set[tuple[str, str]]:
    """Skill USES_TECH Technology bila teknologi menyusul skill lewat kata penghubung."""
    view = match_view(text)
    pairs = set()
    ordered = sorted(mentions, key=lambda m: m.start)
    for index, skill in enumerate(ordered):
        if skill.label != "Skill":
            continue
        for other in ordered[index + 1:]:
            gap = view[skill.end:other.start]
            if other.start - skill.end > USES_MAX_GAP:
                break
            if other.label == "Skill":
                break
            if USES_LINK.search(gap):
                pairs.add((skill.name, other.name))
    return pairs


def _read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _write(path: Path, fields: list[str], rows) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


EVIDENCE_FIELDS = ["evidence_id", "entry_id", "doc_id", "source", "corpus", "flag", "unit",
                   "label", "name", "matched_alias", "span_start", "span_end", "raw_start",
                   "raw_end", "method", "rule_version"]
PREDICTION_FIELDS = ["entry_id", "source", "corpus", "split_hint", "technologies", "skills",
                     "role", "role_method", "role_evidence"]
NODE_FIELDS = ["label", "name", "level", "frequency", "frequency_primary", "entries", "origin"]
EDGE_FIELDS = ["type", "start_label", "start_name", "end_label", "end_name", "frequency",
               "frequency_primary", "explicit_frequency", "origin", "rule"]


def extract_corpus(entries_path: Path = Path("data/processed/entries.csv"),
                   out_dir: Path = Path("data/processed"), report_dir: Path = Path("reports/extraction"),
                   knowledge: Knowledge | None = None,
                   split_path: Path = Path("data/annotation/split.csv")) -> dict:
    knowledge = knowledge or load_knowledge()
    extractor = Extractor(knowledge)
    entries = [e for e in _read(entries_path) if e["in_scope"] == "1"]
    split = {row["entry_id"]: row["split"] for row in _read(split_path)} if split_path.exists() else {}

    evidence, predictions = [], []
    entity_freq, entity_primary = Counter(), Counter()
    role_entries, role_primary = Counter(), Counter()
    req_skill, uses_role, uses_skill, cooc = (defaultdict(Counter) for _ in range(4))
    role_methods = Counter()
    coverage = defaultdict(Counter)

    for entry in entries:
        mentions = extractor.mentions(entry["text"])
        role, method, role_evidence = extractor.assign_role(entry["title"], entry["text"], mentions)
        primary = entry["corpus"] == "primer"
        explicit = method in ("title", "text_explicit")
        offset = int(entry["raw_start"])
        for mention in mentions:
            evidence.append({
                "evidence_id": f"E{len(evidence) + 1:06d}", "entry_id": entry["entry_id"],
                "doc_id": entry["doc_id"], "source": entry["source"], "corpus": entry["corpus"],
                "flag": entry["flag"], "unit": entry["unit"], "label": mention.label,
                "name": mention.name, "matched_alias": mention.alias, "span_start": mention.start,
                "span_end": mention.end, "raw_start": offset + mention.start,
                "raw_end": offset + mention.end, "method": mention.method, "rule_version": RULE_VERSION,
            })
        if role != "Unknown":
            evidence.append({
                "evidence_id": f"E{len(evidence) + 1:06d}", "entry_id": entry["entry_id"],
                "doc_id": entry["doc_id"], "source": entry["source"], "corpus": entry["corpus"],
                "flag": entry["flag"], "unit": entry["unit"], "label": "JobRole", "name": role,
                "matched_alias": role_evidence, "span_start": "", "span_end": "", "raw_start": "",
                "raw_end": "", "method": f"role_{method}", "rule_version": RULE_VERSION,
            })

        unique = sorted({(m.label, m.name) for m in mentions})
        techs = [n for l, n in unique if l == "Technology"]
        skills = [n for l, n in unique if l == "Skill"]
        predictions.append({
            "entry_id": entry["entry_id"], "source": entry["source"], "corpus": entry["corpus"],
            "split_hint": split.get(entry["entry_id"], ""), "technologies": ";".join(techs),
            "skills": ";".join(skills), "role": role, "role_method": method,
            "role_evidence": role_evidence,
        })
        role_methods[method] += 1
        group = coverage[entry["source"]]
        group["entries"] += 1
        group["with_entity"] += bool(unique)
        group["flagged"] += bool(entry["flag"])
        group["flagged_with_entity"] += bool(entry["flag"]) and bool(unique)

        for key in unique:
            entity_freq[key] += 1
            entity_primary[key] += primary
        for a, b in combinations(unique, 2):
            cooc[a][b] += 1
            cooc[a][("primary", b)] += primary
        for skill, tech in uses_tech_pairs(entry["text"], mentions):
            uses_skill[skill][tech] += 1
            uses_skill[skill][("primary", tech)] += primary
        if role != "Unknown":
            role_entries[role] += 1
            role_primary[role] += primary
            for name in skills:
                req_skill[role][name] += 1
                req_skill[role][("primary", name)] += primary
                req_skill[role][("explicit", name)] += explicit
            for name in techs:
                uses_role[role][name] += 1
                uses_role[role][("primary", name)] += primary
                uses_role[role][("explicit", name)] += explicit

    out_dir.mkdir(parents=True, exist_ok=True)
    _write(out_dir / "evidence.csv", EVIDENCE_FIELDS, evidence)
    _write(out_dir / "entry_predictions.csv", PREDICTION_FIELDS, predictions)

    nodes = []
    for name, row in knowledge.domains.items():
        nodes.append({"label": "Domain", "name": name, "level": row["level"], "frequency": 0,
                      "frequency_primary": 0, "entries": 0, "origin": "kurasi"})
    for table in (knowledge.technologies, knowledge.skills):
        for entity in table.values():
            key = (entity.label, entity.name)
            nodes.append({"label": entity.label, "name": entity.name, "level": "",
                          "frequency": entity_freq[key], "frequency_primary": entity_primary[key],
                          "entries": entity_freq[key], "origin": "kamus"})
    for role in knowledge.roles.values():
        nodes.append({"label": "JobRole", "name": role.name, "level": "",
                      "frequency": role_entries[role.name], "frequency_primary": role_primary[role.name],
                      "entries": role_entries[role.name], "origin": "kamus"})

    edges = []
    for label, source, target in knowledge.isa_edges():
        edges.append(_edge("ISA", label, source, "Domain", target, origin="kurasi", rule="taksonomi"))
    for skill, domain in knowledge.part_of_edges():
        edges.append(_edge("PART_OF", "Skill", skill, "Domain", domain, origin="kurasi", rule="kamus skill"))
    for role, domain in knowledge.requires_domain_edges():
        edges.append(_edge("REQUIRES_DOMAIN", "JobRole", role, "Domain", domain, origin="kurasi",
                           rule="aturan peran"))
    for role, counter in req_skill.items():
        for name, count in _plain(counter):
            edges.append(_edge("REQUIRES_SKILL", "JobRole", role, "Skill", name, count,
                               counter[("primary", name)], counter[("explicit", name)],
                               "ekstraksi", "agregasi entri role x skill"))
    for role, counter in uses_role.items():
        for name, count in _plain(counter):
            edges.append(_edge("USES_TECH", "JobRole", role, "Technology", name, count,
                               counter[("primary", name)], counter[("explicit", name)],
                               "ekstraksi", "agregasi entri role x technology"))
    for skill, counter in uses_skill.items():
        for name, count in _plain(counter):
            edges.append(_edge("USES_TECH", "Skill", skill, "Technology", name, count,
                               counter[("primary", name)], "", "ekstraksi",
                               "pola skill + kata penghubung + technology"))
    for (la, na), counter in cooc.items():
        for (lb, nb), count in _plain(counter):
            edges.append(_edge("CO_OCCURS_WITH", la, na, lb, nb, count, counter[("primary", (lb, nb))],
                               "", "ekstraksi", "satu pasangan unik per entri"))
    # Urutan tetap: hash nodes/edges dipakai sebagai import_version di Neo4j, dan urutan Counter
    # bergantung pada urutan pemrosesan, sehingga tanpa pengurutan data yang sama bisa dianggap versi baru.
    edges.sort(key=lambda e: (e["type"], e["start_label"], e["start_name"], e["end_label"], e["end_name"]))
    _write(out_dir / "nodes.csv", NODE_FIELDS, nodes)
    _write(out_dir / "edges.csv", EDGE_FIELDS, edges)

    total = sum(c["entries"] for c in coverage.values())
    with_entity = sum(c["with_entity"] for c in coverage.values())
    flagged = sum(c["flagged"] for c in coverage.values())
    flagged_with = sum(c["flagged_with_entity"] for c in coverage.values())
    summary = {
        "rule_version": RULE_VERSION,
        "entries": total,
        "entries_with_entity": with_entity,
        "entries_without_entity_pct": round(100 * (total - with_entity) / total, 2) if total else None,
        "coverage_by_source": {
            source: {"entries": c["entries"], "with_entity": c["with_entity"],
                     "without_entity_pct": round(100 * (c["entries"] - c["with_entity"]) / c["entries"], 2)}
            for source, c in sorted(coverage.items())},
        "primary_flagged_entries": flagged,
        "primary_flagged_without_entity_pct": round(100 * (flagged - flagged_with) / flagged, 2) if flagged else None,
        "mentions": sum(1 for e in evidence if e["label"] != "JobRole"),
        "mentions_by_label": dict(Counter(e["label"] for e in evidence if e["label"] != "JobRole")),
        "short_alias_mentions": sum(1 for e in evidence if e["method"] == "short_alias_list"),
        "distinct_entities_found": {label: sum(1 for (l, _), c in entity_freq.items() if l == label and c)
                                    for label in ("Technology", "Skill")},
        "role_methods": dict(role_methods),
        "role_entries": dict(role_entries.most_common()),
        "edges_by_type": dict(Counter(e["type"] for e in edges)),
        "top_technologies": [[n, c] for (l, n), c in entity_freq.most_common() if l == "Technology"][:20],
        "top_skills": [[n, c] for (l, n), c in entity_freq.most_common() if l == "Skill"][:20],
    }
    report_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


def _plain(counter: Counter):
    return sorted((key, value) for key, value in counter.items() if not (isinstance(key, tuple) and key
                                                                        and key[0] in ("primary", "explicit"))
                  and value)


def _edge(kind, start_label, start, end_label, end, frequency=1, primary="", explicit="", origin="", rule=""):
    return {"type": kind, "start_label": start_label, "start_name": start, "end_label": end_label,
            "end_name": end, "frequency": frequency, "frequency_primary": primary,
            "explicit_frequency": explicit, "origin": origin, "rule": rule}


_TOKEN = re.compile(r"[a-z][a-z+#.\-]{1,}")
_STOP = set("""
yang dan di ke dari untuk dengan dalam pada atau serta akan dapat ini itu adalah sebagai memiliki
mampu minimal pengalaman tahun bidang the and of to in a an for with on or as be is are will at by
your our you we from that this have has able experience years year work working team skills skill
strong good knowledge ability other related etc must including such can more all their within
""".split())


def unmapped_terms(entries_path: Path = Path("data/processed/entries.csv"),
                   predictions_path: Path = Path("data/processed/entry_predictions.csv"),
                   split_path: Path = Path("data/annotation/split.csv"), top: int = 60) -> list:
    """Kata/bigram tersering pada entri tanpa entitas, TANPA split test (hindari kebocoran)."""
    test = {row["entry_id"] for row in _read(split_path) if row["split"] == "test"} if split_path.exists() else set()
    empty = {row["entry_id"] for row in _read(predictions_path) if not row["technologies"] and not row["skills"]}
    counts = Counter()
    for entry in _read(entries_path):
        if entry["entry_id"] in empty and entry["entry_id"] not in test:
            tokens = [t.strip(".-") for t in _TOKEN.findall(match_view(entry["text"]))]
            tokens = [t for t in tokens if t and t not in _STOP]
            counts.update(set(tokens))
            counts.update({f"{a} {b}" for a, b in zip(tokens, tokens[1:])})
    return counts.most_common(top)
