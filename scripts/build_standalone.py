#!/usr/bin/env python3
"""Generate a single-file SKILL.md from the canonical Agent Skill bundle."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1] / "skills" / "seo-ai-search-intelligence"
core = (ROOT / "SKILL.md").read_text(encoding="utf-8")
paths = list(dict.fromkeys(re.findall(r"\]\((references/[^)]+\.md)\)", core)))
# Convert local reference hyperlinks to human-readable titles; append the referenced text.
core = re.sub(r"\[([^\]]+)\]\(references/[^)]+\.md\)", r"\1 (see appended reference)", core)
sys.stdout.write(core.rstrip() + "\n\n---\n\n# Appended reference guides\n\n")
for path in paths:
    sys.stdout.write((ROOT / path).read_text(encoding="utf-8").rstrip() + "\n\n---\n\n")
