"""Conformité du registre de Léo, sans réseau, sans CLI et sans session utilisateur."""
from collections import Counter
import json
from pathlib import Path
import re
import tomllib
import unittest

from scripts.check_codex_workflows import discovery_fields


ROOT = Path(__file__).resolve().parents[1]
GUIDES = ROOT / "docs/organisation/equipe-agentique"
IDS = {f"AG-{n:02}" for n in range(1, 45)}
DOMAINS = {
    "Direction": 1,
    "Produit et innovation": 8,
    "Factory": 16,
    "Back-office": 5,
    "Supervision": 5,
    "Communication": 5,
    "Gouvernance et qualité": 4,
}


def table(path):
    """Les trois tableaux descriptifs peuvent ordonner les mêmes agents différemment."""
    rows = [line.strip("|").split("|") for line in (GUIDES / path).read_text(encoding="utf-8").splitlines()
            if line.startswith("| AG-")]
    index = {row[0].strip().split()[0]: [cell.strip() for cell in row] for row in rows}
    if set(index) != IDS or len(rows) != len(IDS):
        raise ValueError(f"{path} doit décrire chacun des 44 identifiants exactement une fois")
    return index


class AgentCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads((GUIDES / "agents.json").read_text(encoding="utf-8"))
        cls.agents = cls.registry["agents"]

    def test_cardinality_and_unique_identifiers(self):
        self.assertEqual(self.registry["version"], 1)
        self.assertEqual(len(self.agents), len(IDS))
        self.assertEqual({a["id"] for a in self.agents}, IDS)
        self.assertEqual(Counter(a["domain"] for a in self.agents), DOMAINS)
        for key in ["name", "profile", "example", "expected"]:
            self.assertEqual(len({a[key].strip().casefold() for a in self.agents}), len(IDS), key)

    def test_responsibilities_and_limits_match_the_decisions(self):
        roles = table("roles.md")
        governance = table("gouvernance.md")
        plan = table("plan-agents.md")
        for a in self.agents:
            key = a["id"]
            with self.subTest(agent=key):
                label = f"{key} {a['name']} — {a['role']}"
                for guide in (roles, governance, plan):
                    self.assertEqual(guide[key][0], label)
                self.assertEqual(roles[key][1:3], [a["profile"], a["responsibility"]])
                self.assertEqual(governance[key][2], a["limits"])
                self.assertIn(f"`{a['profile']}.toml`", plan[key][1])
                linked = re.findall(r"[+=] `([a-z0-9-]+)`", plan[key][2])
                self.assertEqual(a["skills"], ["localeo-" + skill for skill in linked])
                self.assertTrue(a["example"].strip())
                self.assertTrue(a["expected"].strip())

    def test_profiles_are_individual_and_read_only(self):
        for a in self.agents:
            with self.subTest(agent=a["id"]):
                name = a["profile"]
                self.assertRegex(name, r"^localeo-[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertNotEqual(name, "localeo-software-developer")
                path = ROOT / ".codex/agents" / f"{name}.toml"
                self.assertEqual(path.resolve(strict=True), path)
                profile = tomllib.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(profile["name"], name)
                self.assertEqual(profile["sandbox_mode"], "read-only")
                self.assertTrue(profile["description"].strip())
                self.assertTrue(profile["developer_instructions"].strip())

    def test_all_assigned_skills_resolve_to_their_own_files(self):
        referenced = set()
        for a in self.agents:
            with self.subTest(agent=a["id"]):
                self.assertTrue(a["skills"])
                self.assertEqual(len(set(a["skills"])), len(a["skills"]))
                for name in a["skills"]:
                    self.assertRegex(name, r"^localeo-[a-z0-9]+(?:-[a-z0-9]+)*$")
                    self.assertNotEqual(name, "localeo-deployer")
                    path = ROOT / ".agents/skills" / name / "SKILL.md"
                    self.assertEqual(path.resolve(strict=True), path)
                    start, yaml, content = path.read_text(encoding="utf-8").split("---", 2)
                    self.assertEqual(start, "")
                    fields = discovery_fields(yaml)
                    self.assertEqual(fields["name"], name)
                    self.assertTrue(fields["description"].strip())
                    self.assertTrue(content.strip())
                    referenced.add(name)
        self.assertEqual(len(referenced), 52)

    def test_source_scope(self):
        for a in self.agents:
            with self.subTest(agent=a["id"]):
                self.assertIn(len(a["sources"]), (1, 2, 3))
                self.assertEqual(len(set(a["sources"])), len(a["sources"]))
                for name in a["sources"]:
                    self.assertRegex(name, r"^docs/[a-zA-Z0-9_/-]+\.md$")
                    path = ROOT / name
                    self.assertEqual(path.resolve(strict=True), path)
                    self.assertTrue(path.is_file())
                    self.assertTrue(path.read_text(encoding="utf-8").strip())

    def test_initial_approval(self):
        text = (GUIDES / "validation-equipe-initiale.md").read_text(encoding="utf-8")
        blocks = re.findall(r"Fichier cible `([^`]+)`\n\n```(toml|markdown)\n(.*?)```", text, re.S)
        self.assertEqual(Counter(kind for _, kind, _ in blocks), {"toml": 7, "markdown": 8})
        self.assertEqual(len({target for target, _, _ in blocks}), 15)
        for target, _, body in blocks:
            with self.subTest(target=target):
                self.assertRegex(target, r"^\.(codex/agents/localeo-[a-z0-9-]+\.toml|agents/skills/localeo-[a-z0-9-]+/SKILL.md)$")
                path = ROOT / target
                self.assertEqual(path.resolve(strict=True), path)
                self.assertEqual(path.read_text(encoding="utf-8"), body)


if __name__ == "__main__":
    unittest.main()
