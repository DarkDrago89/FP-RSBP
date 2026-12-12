"""Explanation & justification: menjelaskan BAGAIMANA sistem sampai pada sebuah kesimpulan.

    rsbp explain --role "Backend Developer"                    # kebutuhan peran dan alasannya
    rsbp explain --role "Backend Developer" --entity Laravel   # mengapa Laravel terkait peran ini

Logika aturan TIDAK ditulis ulang: semua kesimpulan diambil dari ``OfflineGraph`` (cermin Python
aturan Cypher yang sudah diuji sama dengan Neo4j), lalu dijelaskan dengan angka dan jalurnya.
Justifikasi berupa kalimat lowongan asli dari ``evidence.csv`` dengan penyebutannya ditandai
``[[...]]``. Kalimat dari split test tidak ditampilkan (kecuali ``include_test``) supaya penjelasan
tidak dipakai untuk menyetel aturan dengan data uji.
"""

from __future__ import annotations

import csv
import difflib
import re
from collections import Counter
from pathlib import Path

from rsbp.inference import OfflineGraph, role_parameters

RULES = {"R1": "R1 Pewarisan domain", "R2": "R2 Teknologi implisit", "R3": "R3 Skill inti",
         "R4": "R4 Skill pelengkap", "R5": "R5 Penetapan JobRole"}
METHOD_TEXT = {"title": "judul lowongan", "text_explicit": "sebutan peran di kalimat",
               "dominant_domain": "domain dominan dari entitas yang ditemukan", "unknown": "tidak dapat ditentukan"}


def _read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _num(value: float) -> str:
    return f"{value:.1f}".replace(".", ",")


def _fmt(value: float) -> str:
    return f"{value:.1%}".replace(".", ",")


def _check(name: str, valid: list[str], kind: str) -> None:
    if name not in valid:
        guess = difflib.get_close_matches(name, valid, n=3, cutoff=0.5)
        hint = f" Mungkin maksudnya: {', '.join(guess)}." if guess else ""
        raise ValueError(f"{kind} '{name}' tidak ada di basis pengetahuan.{hint}")


class Explainer:
    def __init__(self, data_dir: Path = Path("data/processed"),
                 split_path: Path = Path("data/annotation/split.csv"), include_test: bool = False):
        self.graph = OfflineGraph(data_dir / "nodes.csv", data_dir / "edges.csv")
        self.data_dir = data_dir
        hidden = set()
        if split_path.exists() and not include_test:
            hidden = {r["entry_id"] for r in _read(split_path) if r["split"] == "test"}
        self.hidden = hidden
        self.predictions = {r["entry_id"]: r for r in _read(data_dir / "entry_predictions.csv")}

    # ---- jalur taksonomi -------------------------------------------------------------------
    def _chains(self, start) -> list[list[str]]:
        """Semua jalur ISA dari simpul sampai domain akar (jalur terpanjang per akar)."""
        paths = [p for _, p in self.graph._isa_paths(start)]
        ends = [p for p in paths if not self.graph.isa.get(p[-1])]
        return [[n[1] for n in p] for p in sorted(ends, key=lambda p: (-len(p), [n[1] for n in p]))]

    def _r1(self, label: str, name: str) -> dict:
        if label == "Technology":
            chains = self._chains((label, name))
            text = (f"{name} diwarisi ke domain lewat rantai ISA: " + "; ".join(" → ".join(c) for c in chains)
                    if chains else f"{name} tidak punya induk ISA.")
            return {"aturan": RULES["R1"], "hasil": bool(chains), "alasan": text,
                    "angka": {"jalur": chains[0] if chains else [], "semua_jalur": chains}}
        domains = [end[1] for end, _ in self.graph.out.get(((label, name), "PART_OF"), [])]
        chains = [[name] + c for d in domains for c in (self._chains(("Domain", d)) or [[d]])]
        text = (f"{name} adalah bagian (PART_OF) dari domain {', '.join(domains)}; rantainya: "
                + "; ".join(" → ".join(c) for c in chains)) if domains else f"{name} tidak punya domain."
        return {"aturan": RULES["R1"], "hasil": bool(domains), "alasan": text,
                "angka": {"jalur": chains[0] if chains else [], "semua_jalur": chains}}

    # ---- aturan per peran ------------------------------------------------------------------
    def _role_domains(self, role: str) -> list[str]:
        return sorted(end[1] for end, _ in self.graph._role_edges(role, "REQUIRES_DOMAIN"))

    def _r2(self, role: str, tech: str) -> dict:
        rows = {r["teknologi"]: r for r in self.graph.implicit_technology(role)}
        domains = self._role_domains(role)
        if tech not in rows:
            return {"aturan": RULES["R2"], "hasil": False, "angka": {"domain_peran": domains},
                    "alasan": f"{tech} tidak berada di bawah domain yang dibutuhkan {role} "
                              f"({', '.join(domains)}), jadi tidak disimpulkan sebagai teknologi peran ini."}
        row = rows[tech]
        path = min((p for d, p in self.graph._isa_paths(("Technology", tech)) if d[1] in row["domain_peran"]),
                   key=len)
        chain = " → ".join(n[1] for n in path)
        if row["status"] == "eksplisit":
            text = (f"{tech} berada di bawah domain {', '.join(row['domain_peran'])} yang dibutuhkan {role} "
                    f"({chain}) DAN disebut bersama peran ini di {row['bukti_eksplisit']} entri, "
                    f"sehingga berstatus eksplisit.")
        else:
            text = (f"{tech} hanya disimpulkan dari taksonomi ({chain}): domainnya dibutuhkan {role}, tetapi "
                    f"{tech} tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti.")
        return {"aturan": RULES["R2"], "hasil": True, "alasan": text,
                "angka": {"status": row["status"], "bukti_eksplisit": row["bukti_eksplisit"],
                          "domain_peran": row["domain_peran"], "jalur": [n[1] for n in path]}}

    def _r3(self, role: str, skill: str, params: dict) -> dict:
        total = self.graph.role_entries(role)
        freq = next((int(e["frequency"]) for end, e in self.graph._role_edges(role, "REQUIRES_SKILL")
                     if end[1] == skill), 0)
        share = freq / total if total else 0.0
        core = {r["skill"] for r in self.graph.core_skill(**params)}
        need_f, need_s = params["min_frequency"], params["min_share"]
        angka = {"frekuensi": freq, "entri_peran": total, "proporsi": round(share, 4),
                 "ambang_frekuensi": need_f, "ambang_proporsi": need_s}
        if skill in core:
            text = (f"{skill} muncul di {freq} dari {total} entri {role} ({_fmt(share)}), memenuhi ambang "
                    f"frekuensi ≥ {need_f} dan proporsi ≥ {_fmt(need_s)}, sehingga menjadi skill inti.")
        else:
            gaps = []
            if freq < need_f:
                gaps.append(f"frekuensi {freq} < {need_f}")
            if share < need_s:
                gaps.append(f"proporsi {_fmt(share)} < {_fmt(need_s)}")
            text = f"{skill} bukan skill inti {role}: " + " dan ".join(gaps or ["tidak memenuhi ambang"]) + "."
        return {"aturan": RULES["R3"], "hasil": skill in core, "alasan": text, "angka": angka}

    def _r4(self, role: str, label: str, name: str, params: dict) -> dict:
        rows = {r["rekomendasi"]: r for r in self.graph.complementary(**params)}
        if name in rows:
            row = rows[name]
            text = (f"{name} berasosiasi kuat dengan kebutuhan kuat {role} ({', '.join(row['karena'])}): "
                    f"jumlah NPMI {len(row['karena'])} pemicu terkuat itu {_num(row['skor'])} (dari {row['jumlah_pemicu']} "
                    f"pemicu), artinya muncul bersama lebih sering daripada kebetulan. "
                    f"Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap.")
            return {"aturan": RULES["R4"], "hasil": True, "alasan": text,
                    "angka": {"skor": row["skor"], "karena": row["karena"], "jumlah_pemicu": row["jumlah_pemicu"]}}
        kind = "REQUIRES_SKILL" if label == "Skill" else "USES_TECH"
        freq = next((int(e["frequency"]) for end, e in self.graph._role_edges(role, kind) if end[1] == name), 0)
        if freq >= params["min_frequency"]:
            text = f"{name} sudah menjadi kebutuhan kuat {role} (frekuensi {freq}), jadi bukan pelengkap."
        else:
            text = (f"{name} tidak masuk {params['limit']} pelengkap teratas {role}: bobot co-occurrence-nya "
                    f"dengan kebutuhan kuat peran ini kurang dari {params['min_weight']} atau jumlah NPMI-nya kalah.")
        return {"aturan": RULES["R4"], "hasil": False, "alasan": text, "angka": {"frekuensi_peran": freq}}

    def _r5(self, role: str, limit: int = 1) -> dict:
        rows = [r for r in self.predictions.values() if r["role"] == role]
        methods = Counter(r["role_method"] for r in rows)
        examples = []
        for method in methods:
            visible = sorted((r for r in rows if r["role_method"] == method and r["entry_id"] not in self.hidden),
                             key=lambda r: r["entry_id"])
            examples += [{"entry_id": r["entry_id"], "metode": method, "bukti": r.get("role_evidence", "")}
                         for r in visible[:limit]]
        parts = ", ".join(f"{n} dari {METHOD_TEXT.get(m, m)}" for m, n in methods.most_common())
        text = f"{len(rows)} entri ditetapkan ke {role}: {parts}." if rows else f"Tidak ada entri untuk {role}."
        return {"aturan": RULES["R5"], "hasil": bool(rows), "alasan": text,
                "angka": {"entri": len(rows), "metode": dict(methods), "contoh": examples}}

    # ---- justifikasi -----------------------------------------------------------------------
    def evidence(self, role: str, label: str, name: str, limit: int) -> list[dict]:
        entries = {r["entry_id"]: r for r in _read(self.data_dir / "entries.csv")}
        found, seen = [], set()
        for row in _read(self.data_dir / "evidence.csv"):
            entry_id = row["entry_id"]
            if (row["label"] != label or row["name"] != name or entry_id in seen or entry_id in self.hidden
                    or self.predictions.get(entry_id, {}).get("role") != role):
                continue
            seen.add(entry_id)
            entry = entries[entry_id]
            start, end = int(row["span_start"]), int(row["span_end"])
            text = entry["text"]
            marked = text[:start] + "[[" + text[start:end] + "]]" + text[end:]
            found.append({"entry_id": entry_id, "sumber": entry["source"], "korpus": entry["corpus"],
                          "kalimat": re.sub(r"\s+", " ", marked).strip()[:400]})
        found.sort(key=lambda r: (r["korpus"] != "primer", r["entry_id"]))  # korpus primer didahulukan
        return found[:limit]

    # ---- antarmuka ------------------------------------------------------------------------
    def explain(self, role: str, entity: str | None = None, max_evidence: int = 2) -> dict:
        roles = sorted(n for (l, n) in self.graph.nodes if l == "JobRole")
        _check(role, roles, "Peran")
        params = role_parameters(self.graph, role)
        if entity is None:
            return self._summary(role, params)
        entities = {n: l for (l, n) in self.graph.nodes if l in ("Skill", "Technology")}
        _check(entity, sorted(entities), "Entitas")
        label = entities[entity]
        conclusions = [self._r5(role), self._r1(label, entity)]
        if label == "Technology":
            conclusions.append(self._r2(role, entity))
        else:
            conclusions.append(self._r3(role, entity, params))
        conclusions.append(self._r4(role, label, entity, params))
        bukti = self.evidence(role, label, entity, max_evidence)
        return {"pertanyaan": f"Mengapa {entity} ({label}) terkait peran {role}?", "peran": role,
                "entitas": {"nama": entity, "label": label}, "kesimpulan": conclusions, "bukti": bukti,
                "penjelasan": [c["alasan"] for c in conclusions]
                + ([f"Contoh kalimat lowongan: \"{b['kalimat']}\" ({b['sumber']})" for b in bukti]
                   or [f"Tidak ada kalimat di luar split test yang menyebut {entity} pada entri {role}."])}

    def _summary(self, role: str, params: dict) -> dict:
        core = self.graph.core_skill(**params)
        implicit = self.graph.implicit_technology(role)
        explicit = [r for r in implicit if r["status"] == "eksplisit"]
        complementary = self.graph.complementary(**params)[:5]
        domains = self._role_domains(role)
        chains = {d: (self._chains(("Domain", d)) or [[d]])[0] for d in domains}
        conclusions = [
            self._r5(role),
            {"aturan": RULES["R1"], "hasil": bool(domains), "angka": {"domain_peran": chains},
             "alasan": f"{role} membutuhkan domain " + "; ".join(" → ".join(c) for c in chains.values())
                       + ". Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA."},
            {"aturan": RULES["R2"], "hasil": bool(implicit),
             "angka": {"eksplisit": len(explicit), "kandidat": len(implicit) - len(explicit),
                       "teratas": [{"teknologi": r["teknologi"], "bukti_eksplisit": r["bukti_eksplisit"]}
                                   for r in explicit[:5]]},
             "alasan": f"{len(explicit)} teknologi eksplisit (disebut bersama peran), misalnya "
                       + ", ".join(f"{r['teknologi']} ({r['bukti_eksplisit']})" for r in explicit[:5])
                       + f"; {len(implicit) - len(explicit)} lainnya hanya kandidat dari taksonomi."},
            {"aturan": RULES["R3"], "hasil": bool(core),
             "angka": {"skill_inti": core, "ambang_frekuensi": params["min_frequency"],
                       "ambang_proporsi": params["min_share"]},
             "alasan": f"Skill inti (frekuensi ≥ {params['min_frequency']} dan proporsi ≥ "
                       f"{_fmt(params['min_share'])}): "
                       + (", ".join(f"{r['skill']} ({r['frekuensi']}; {_fmt(r['proporsi'])})" for r in core)
                          or "tidak ada") + "."},
            {"aturan": RULES["R4"], "hasil": bool(complementary), "angka": {"pelengkap": complementary},
             "alasan": "Pelengkap teratas: " + ("; ".join(
                 f"{r['rekomendasi']} (NPMI {_num(r['skor'])}, karena {', '.join(r['karena'][:3])})"
                 for r in complementary) or "tidak ada") + "."},
        ]
        return {"pertanyaan": f"Apa kebutuhan peran {role}, dan mengapa?", "peran": role, "entitas": None,
                "kesimpulan": conclusions, "bukti": [], "penjelasan": [c["alasan"] for c in conclusions]}


def to_markdown(result: dict) -> str:
    lines = [f"# {result['pertanyaan']}", ""]
    for c in result["kesimpulan"]:
        mark = "✓" if c["hasil"] else "✗"
        lines += [f"## {c['aturan']} {mark}", "", c["alasan"], ""]
    if result["bukti"]:
        lines += ["## Justifikasi (kalimat lowongan asli, split test tidak ditampilkan)", ""]
        lines += [f"- `{b['entry_id']}` ({b['sumber']}, {b['korpus']}): {b['kalimat']}" for b in result["bukti"]]
        lines.append("")
    lines.append("*Dihasilkan oleh `rsbp explain` dari basis pengetahuan (`nodes.csv`/`edges.csv`).*")
    return "\n".join(lines) + "\n"


def explain(role: str, entity: str | None = None, data_dir: Path = Path("data/processed"),
            split_path: Path = Path("data/annotation/split.csv"), out_dir: Path = Path("reports/explanation"),
            include_test: bool = False, max_evidence: int = 2) -> dict:
    result = Explainer(data_dir, split_path, include_test).explain(role, entity, max_evidence)
    safe = lambda s: re.sub(r"[^\w.-]+", "_", s).strip("_")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / (safe(role) + (f"__{safe(entity)}" if entity else "") + ".md")
    path.write_text(to_markdown(result), encoding="utf-8")
    result["berkas"] = str(path)
    return result
