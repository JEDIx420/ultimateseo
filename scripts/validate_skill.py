#!/usr/bin/env python3
"""Dependency-free structural checks for this Agent Skills bundle."""
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "seo-ai-search-intelligence"
BODY = (SKILL / "SKILL.md").read_text(encoding="utf-8")

class SkillChecks(unittest.TestCase):
    def test_frontmatter(self):
        m = re.match(r"\A---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: ([^\n]+)\n---\n", BODY)
        self.assertIsNotNone(m, "Expected YAML name and single-line description")
        name, desc = m.groups()
        self.assertEqual(name, SKILL.name)
        self.assertLessEqual(len(name), 64)
        self.assertTrue(0 < len(desc) <= 1024)
    def test_compact_core(self):
        self.assertLess(len(BODY.splitlines()), 500)
        self.assertLess(len(BODY.split()), 2000)
    def test_reference_links(self):
        links = set(re.findall(r"\]\((references/[^)]+\.md)\)", BODY))
        self.assertEqual(links, {f"references/{p.name}" for p in (SKILL / "references").glob("*.md")})
        for link in links:
            self.assertTrue((SKILL / link).is_file(), link)
    def test_curriculum(self):
        content = "\n".join(p.read_text(encoding="utf-8") for p in (SKILL/"references").glob("*.md"))
        for n in range(3,18):
            self.assertRegex(content, rf"(?m)^## {n}\. ", f"Missing source section {n}")
        for token in ("xsVTqzratPs","uza9GX0E2mw","cgZMr-z80R4","16984139","OAI-SearchBot"):
            self.assertIn(token, content)
    def test_standalone_export(self):
        out = subprocess.check_output([sys.executable, str(ROOT / "scripts" / "build_standalone.py")], text=True)
        self.assertTrue(out.startswith("---\nname: "+SKILL.name))
        for f in (SKILL / "references").glob("*.md"):
            self.assertIn(f.read_text(encoding="utf-8").rstrip(), out)
        self.assertNotRegex(out, r"\]\(references/[^)]+\.md\)")
if __name__ == "__main__":
    unittest.main(verbosity=2)
