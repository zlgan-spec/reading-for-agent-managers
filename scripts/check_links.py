#!/usr/bin/env python3
"""Check internal links, anchors and language consistency across the repository.

Rules:
- Every relative link points at a file that exists, and every #anchor at a heading that exists.
- Every content page has both an English file (name.md) and a Chinese file (name.zh-CN.md),
  and starts with a language switch line.
- English pages link to English pages and Chinese pages to Chinese pages. The switch line is
  the way across. The link from a Chinese contents section to the English contents is allowed.

Run from the repository root: python3 scripts/check_links.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SINGLE_LANGUAGE = {"AGENTS.md", "SKILL.md", "LICENSE-CONTENT.md"}  # agent-facing or legal, English only
SINGLE_LANGUAGE_DIRS = {"evals"}  # test questions and recorded runs, English only
LINK = re.compile(r"\]\(([^)\s]+)\)")


def slug(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- 一-鿿]", "", s)
    return s.replace(" ", "-")


def is_zh(path: Path) -> bool:
    return path.name.endswith(".zh-CN.md")


def is_switch(line: str) -> bool:
    return ("**English**" in line and "[中文](" in line) or ("[English](" in line and "**中文**" in line)


def main() -> int:
    pages = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)
    anchors = {p: {slug(h) for h in re.findall(r"(?m)^#{1,4} (.+)$", p.read_text(encoding="utf-8"))} for p in pages}
    problems: list[str] = []
    links = 0

    for p in pages:
        rel = p.relative_to(ROOT)
        text = p.read_text(encoding="utf-8")
        single = rel.name in SINGLE_LANGUAGE or rel.parts[0] in SINGLE_LANGUAGE_DIRS
        if not single:
            twin = p.with_name(p.name[:-9] + ".md") if is_zh(p) else p.with_name(p.name[:-3] + ".zh-CN.md")
            if not twin.exists():
                problems.append(f"{rel}: no counterpart in the other language ({twin.name})")
            if not any(is_switch(line) for line in text.split("\n")[:25]):
                problems.append(f"{rel}: no language switch line near the top")
        for line in text.split("\n"):
            for m in LINK.finditer(line):
                target = m.group(1)
                if re.match(r"^(https?:|mailto:)", target):
                    continue
                links += 1
                path, _, frag = target.partition("#")
                dest = (p.parent / urllib.parse.unquote(path)).resolve() if path else p
                if not dest.exists():
                    problems.append(f"{rel}: broken link {target}")
                    continue
                if frag and dest.suffix == ".md" and urllib.parse.unquote(frag) not in anchors.get(dest, set()):
                    problems.append(f"{rel}: missing anchor {target}")
                if dest.suffix != ".md" or dest.name in SINGLE_LANGUAGE or single or dest.relative_to(ROOT).parts[0] in SINGLE_LANGUAGE_DIRS:
                    continue
                if is_switch(line):
                    continue
                if is_zh(p) and not is_zh(dest) and frag != "5-contents":
                    problems.append(f"{rel}: Chinese page links to English page {target}")
                if not is_zh(p) and is_zh(dest):
                    problems.append(f"{rel}: English page links to Chinese page {target}")

    print(f"pages: {len(pages)}")
    print(f"internal links: {links}")
    print(f"problems: {len(problems)}")
    for line in problems:
        print(f"  {line}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
