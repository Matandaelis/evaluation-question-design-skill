#!/usr/bin/env python3
"""Validate SKILL.md files: frontmatter, description limits, body length, local links."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
MAX_DESC = 1024
MAX_BODY_LINES = 500
LOCAL_PATH = re.compile(r"(?:references|templates|examples|scripts)/[\w./-]+\.\w+")
MD_LINK = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")


def check(skill_md: Path) -> list:
    errs = []
    rel = skill_md.relative_to(ROOT)
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        return [f"{rel}: missing YAML frontmatter"]
    fm, body = m.groups()
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name:
        errs.append(f"{rel}: missing name")
    elif name.group(1).strip() != skill_md.parent.name:
        errs.append(f"{rel}: name '{name.group(1).strip()}' does not match folder")
    if not desc or not desc.group(1).strip():
        errs.append(f"{rel}: missing or empty description")
    else:
        d = desc.group(1).strip()
        if len(d) > MAX_DESC:
            errs.append(f"{rel}: description is {len(d)} chars (max {MAX_DESC})")
        if re.search(r"<[^>]+>", d):
            errs.append(f"{rel}: description contains XML-like tags")
    if len(body.splitlines()) > MAX_BODY_LINES:
        errs.append(f"{rel}: body exceeds {MAX_BODY_LINES} lines")
    refs = set(LOCAL_PATH.findall(body))
    for link in MD_LINK.findall(body):
        if not link.startswith(("http://", "https://", "mailto:")):
            refs.add(link)
    for ref in sorted(refs):
        if not (skill_md.parent / ref).exists() and not (ROOT / ref).exists():
            errs.append(f"{rel}: referenced path not found: {ref}")
    for ref in sorted(refs):
        target = skill_md.parent / ref
        if target.suffix == ".md" and target.exists() and target.parent != skill_md.parent:
            nested = [x for x in LOCAL_PATH.findall(target.read_text(encoding="utf-8")) if x != ref]
            if nested:
                errs.append(f"{rel}: {ref} links onward to {nested[0]} (keep references one level deep)")
    return errs


def main() -> int:
    files = sorted(SKILLS.glob("*/SKILL.md"))
    if not files:
        print("no skills found")
        return 1
    errors = [e for f in files for e in check(f)]
    for e in errors:
        print(e)
    print(f"checked {len(files)} skills, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
