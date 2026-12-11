"""Kamus Skill/Domain/Technology/JobRole dan pemeriksaan taksonomi.

Bagian Andie (kamus skill, domain, taksonomi). Modul ini hanya membaca berkas kurasi di
``resource/dictionaries`` lalu menyediakan:

- relasi kurasi ``ISA`` (Technology/Domain -> Domain) dan ``PART_OF`` (Skill -> Domain);
- validasi: nama unik per label, nama tidak dipakai bersama Skill & Technology,
  induk/kategori yang dirujuk harus ada, alias tidak menunjuk dua entitas berbeda,
  level domain konsisten, dan taksonomi ``ISA`` bebas siklus.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass, field
from pathlib import Path

DICTIONARY_DIR = Path("resource/dictionaries")
ROLE_NOUNS = (
    "developer", "engineer", "programmer", "analyst", "analis", "scientist", "designer",
    "administrator", "admin", "tester", "manager", "master", "owner", "architect",
    "specialist", "consultant", "technician", "teknisi", "officer", "researcher",
    "coordinator", "annotator", "labeler", "sysadmin", "dba", "pentester", "writer",
    "helpdesk", "help desk", "support", "staff", "pengembang",
)


def _split(value: str, sep: str = ";") -> list[str]:
    return [part.strip() for part in (value or "").split(sep) if part.strip()]


@dataclass
class Entity:
    label: str
    name: str
    parents: list[str]            # Domain induk (ISA untuk Technology, PART_OF untuk Skill)
    aliases: list[str] = field(default_factory=list)
    short_aliases: list[str] = field(default_factory=list)


@dataclass
class Role:
    name: str
    priority: int
    domains: list[str]
    default_for: list[str]
    title_patterns: list[str]

    @property
    def text_patterns(self) -> list[str]:
        """Sebutan peran eksplisit di kalimat harus memuat kata benda peran."""
        return [p for p in self.title_patterns if any(noun in p for noun in ROLE_NOUNS)]


@dataclass
class Knowledge:
    domains: dict[str, dict]
    technologies: dict[str, Entity]
    skills: dict[str, Entity]
    roles: dict[str, Role]

    # ---- relasi kurasi -------------------------------------------------
    def isa_edges(self) -> list[tuple[str, str, str]]:
        """(label asal, nama asal, domain tujuan)."""
        edges = [("Domain", name, row["parent"]) for name, row in self.domains.items() if row["parent"]]
        for tech in self.technologies.values():
            edges += [("Technology", tech.name, parent) for parent in tech.parents]
        return edges

    def part_of_edges(self) -> list[tuple[str, str]]:
        return [(skill.name, parent) for skill in self.skills.values() for parent in skill.parents]

    def requires_domain_edges(self) -> list[tuple[str, str]]:
        return [(role.name, domain) for role in self.roles.values() for domain in role.domains]

    # ---- penelusuran ISA* -----------------------------------------------
    def domain_ancestors(self, domain: str) -> list[str]:
        chain, seen = [], set()
        current = domain
        while current and current not in seen:
            seen.add(current)
            chain.append(current)
            current = self.domains.get(current, {}).get("parent", "")
        return chain

    def entity_domains(self, label: str, name: str) -> set[str]:
        """Semua domain yang dicapai entitas lewat ISA*/PART_OF lalu ISA*."""
        table = self.technologies if label == "Technology" else self.skills
        result = set()
        for parent in table[name].parents:
            result.update(self.domain_ancestors(parent))
        return result

    def level_of(self, domain: str) -> int:
        return int(self.domains[domain]["level"])


def _read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, strict=True))


def load_knowledge(directory: Path = DICTIONARY_DIR) -> Knowledge:
    domains = {}
    for row in _read(directory / "domain.csv"):
        name = row["name"].strip()
        if name in domains:
            raise ValueError(f"Domain ganda: {name}")
        domains[name] = {"parent": row["parent"].strip(), "level": int(row["level"]),
                         "description": row["description"].strip()}

    technologies = {}
    for row in _read(directory / "technology.csv"):
        name = row["name"].strip()
        if name in technologies:
            raise ValueError(f"Technology ganda: {name}")
        aliases = _split(row["aliases"])
        technologies[name] = Entity("Technology", name, _split(row["category"], "|"),
                                    aliases, _split(row.get("short_aliases", "")))

    skills = {}
    for row in _read(directory / "skill.csv"):
        name = row["name"].strip()
        if name in skills:
            raise ValueError(f"Skill ganda: {name}")
        aliases = _split(row["aliases_id"]) + _split(row["aliases_en"])
        skills[name] = Entity("Skill", name, _split(row["domain"], "|"), aliases)

    roles = {}
    for row in _read(directory / "jobrole.csv"):
        name = row["name"].strip()
        if name in roles:
            raise ValueError(f"JobRole ganda: {name}")
        roles[name] = Role(name, int(row["priority"]), _split(row["domains"]),
                           _split(row["default_for_domains"]), _split(row["title_patterns"]))
    return Knowledge(domains, technologies, skills, roles)


def find_cycles(edges: list[tuple[str, str]]) -> list[list[str]]:
    """Cari siklus pada graf berarah (DFS tiga warna, iteratif)."""
    graph: dict[str, list[str]] = {}
    for source, target in edges:
        graph.setdefault(source, []).append(target)
        graph.setdefault(target, [])
    color = {node: 0 for node in graph}  # 0 putih, 1 abu (di stack), 2 hitam
    cycles = []
    for root in graph:
        if color[root]:
            continue
        stack = [(root, iter(graph[root]))]
        path = [root]
        color[root] = 1
        while stack:
            node, children = stack[-1]
            child = next(children, None)
            if child is None:
                color[node] = 2
                stack.pop()
                path.pop()
            elif color[child] == 1:
                cycles.append(path[path.index(child):] + [child])
            elif color[child] == 0:
                color[child] = 1
                stack.append((child, iter(graph[child])))
                path.append(child)
    return cycles


def check_knowledge(knowledge: Knowledge) -> dict:
    """Validasi kamus; kembalikan ringkasan atau lempar ValueError berisi daftar masalah."""
    problems = []
    domains = knowledge.domains

    for name, row in domains.items():
        parent = row["parent"]
        if parent and parent not in domains:
            problems.append(f"Induk domain tidak dikenal: {name} -> {parent}")
        elif parent and domains[parent]["level"] != row["level"] - 1:
            problems.append(f"Level domain tidak konsisten: {name} ({row['level']}) -> {parent}")
        elif not parent and row["level"] != 1:
            problems.append(f"Domain tanpa induk harus level 1: {name}")

    for table, kind in ((knowledge.technologies, "Technology"), (knowledge.skills, "Skill")):
        for entity in table.values():
            if not entity.parents:
                problems.append(f"{kind} tanpa domain induk: {entity.name}")
            for parent in entity.parents:
                if parent not in domains:
                    problems.append(f"{kind} {entity.name} menunjuk domain tidak dikenal: {parent}")
            if not entity.aliases and not entity.short_aliases:
                problems.append(f"{kind} tanpa alias: {entity.name}")

    for role in knowledge.roles.values():
        for domain in role.domains + role.default_for:
            if domain not in domains:
                problems.append(f"JobRole {role.name} menunjuk domain tidak dikenal: {domain}")
        if not role.title_patterns:
            problems.append(f"JobRole tanpa pola judul: {role.name}")

    shared = {n.casefold() for n in knowledge.technologies} & {n.casefold() for n in knowledge.skills}
    problems += [f"Nama dipakai sebagai Skill dan Technology: {name}" for name in sorted(shared)]
    label_names = {}
    for label, names in (("Domain", domains), ("Technology", knowledge.technologies),
                         ("Skill", knowledge.skills), ("JobRole", knowledge.roles)):
        for name in names:
            label_names.setdefault(name, []).append(label)

    owners: dict[str, tuple[str, str]] = {}
    for table in (knowledge.technologies, knowledge.skills):
        for entity in table.values():
            for alias in {a.casefold() for a in entity.aliases + entity.short_aliases}:
                owner = owners.setdefault(alias, (entity.label, entity.name))
                if owner != (entity.label, entity.name):
                    problems.append(f"Alias '{alias}' dipakai {owner[1]} dan {entity.name}")

    isa = [(f"{label}:{source}", f"Domain:{target}") for label, source, target in knowledge.isa_edges()]
    cycles = find_cycles(isa)
    problems += ["Siklus ISA: " + " -> ".join(cycle) for cycle in cycles]

    if problems:
        raise ValueError("Kamus tidak valid:\n- " + "\n- ".join(problems))

    depth = {}
    for tech in knowledge.technologies.values():
        longest = max(len(knowledge.domain_ancestors(parent)) for parent in tech.parents)
        depth[longest] = depth.get(longest, 0) + 1
    return {
        "domains": len(domains),
        "domains_per_level": {str(level): sum(1 for r in domains.values() if r["level"] == level)
                              for level in sorted({r["level"] for r in domains.values()})},
        "technologies": len(knowledge.technologies),
        "skills": len(knowledge.skills),
        "job_roles": len(knowledge.roles),
        "aliases": len(owners),
        "isa_edges": len(isa),
        "part_of_edges": len(knowledge.part_of_edges()),
        "requires_domain_edges": len(knowledge.requires_domain_edges()),
        "isa_cycles": 0,
        "technology_isa_chain_length": {str(k): v for k, v in sorted(depth.items())},
        "names_shared_across_labels": {n: l for n, l in label_names.items() if len(l) > 1},
        "example_chain": " -> ".join(["Laravel"] + knowledge.domain_ancestors("Backend Framework"))
        if "Laravel" in knowledge.technologies else "",
    }
