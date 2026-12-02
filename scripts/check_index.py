#!/usr/bin/env python3
"""Check that the front matter of books, problem pages and playbooks points at each other consistently.

- Every page with front matter has a unique id per language, and the English and Chinese
  versions of a page carry the same id and the same references.
- A problem page names one playbook and a list of books; the playbook names that problem page
  and the same books; each of those books lists the problem page under `scenarios`.
- Problem pages have a "Sources and status" table; playbooks have the six standard sections.

Run from the repository root: python3 scripts/check_index.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAYBOOK_SECTIONS_EN = ["When to use it", "When not to use it", "Template", "Example", "Where it comes from", "How to tell it is working"]
PLAYBOOK_SECTIONS_ZH = ["什么时候用", "什么时候不用", "模板", "例子", "出自哪里", "怎么知道它有没有用"]


def front_matter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    data = {}
    for line in text[3:end].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip()
    return data


def ids(value: str) -> list[str]:
    return [v.strip() for v in value.strip("[]").split(",") if v.strip()]


def main() -> int:
    problems: list[str] = []
    pages = {}
    for folder in ("books", "scenarios", "playbooks"):
        for p in sorted((ROOT / folder).glob("*.md")):
            if p.name.startswith("INDEX"):
                continue
            fm = front_matter(p)
            if not fm.get("id"):
                problems.append(f"{p.relative_to(ROOT)}: no id in front matter")
                continue
            lang = "zh" if p.name.endswith(".zh-CN.md") else "en"
            if (fm["id"], lang) in pages:
                problems.append(f"{p.relative_to(ROOT)}: duplicate id {fm['id']}")
            pages[(fm["id"], lang)] = (p, fm)

    for (pid, lang), (p, fm) in pages.items():
        rel = p.relative_to(ROOT)
        other = pages.get((pid, "zh" if lang == "en" else "en"))
        if not other:
            problems.append(f"{rel}: id {pid} has no page in the other language")
        elif lang == "en":
            for key in ("playbook", "scenario", "books", "scenarios", "guest_mentions", "transcript_guests", "body_status"):
                if fm.get(key) != other[1].get(key):
                    problems.append(f"{rel}: '{key}' differs between the English and Chinese pages")
        text = p.read_text(encoding="utf-8")
        kind = fm.get("kind")
        if kind == "scenario":
            pb = pages.get((fm.get("playbook", ""), lang))
            if not pb:
                problems.append(f"{rel}: playbook {fm.get('playbook')} not found")
            else:
                if pb[1].get("scenario") != pid:
                    problems.append(f"{rel}: playbook {fm['playbook']} does not point back to {pid}")
                if ids(pb[1].get("books", "")) != ids(fm.get("books", "")):
                    problems.append(f"{rel}: book list differs from playbook {fm['playbook']}")
            for b in ids(fm.get("books", "")):
                book = pages.get((b, lang))
                if not book:
                    problems.append(f"{rel}: book {b} not found")
                elif pid not in ids(book[1].get("scenarios", "")):
                    problems.append(f"{rel}: book {b} does not list {pid} under scenarios")
            marker = "## 出处和核对状态" if lang == "zh" else "## Sources and status"
            if marker not in text:
                problems.append(f"{rel}: no sources-and-status table")
        elif kind == "playbook":
            if not pages.get((fm.get("scenario", ""), lang)):
                problems.append(f"{rel}: scenario {fm.get('scenario')} not found")
            for h in PLAYBOOK_SECTIONS_ZH if lang == "zh" else PLAYBOOK_SECTIONS_EN:
                if f"\n## {h}\n" not in text:
                    problems.append(f"{rel}: missing section '{h}'")
        elif kind == "book":
            for s in ids(fm.get("scenarios", "")):
                sc = pages.get((s, lang))
                if not sc or pid not in ids(sc[1].get("books", "")):
                    problems.append(f"{rel}: lists {s}, which does not list this book")
            sections = re.findall(r"(?m)^## (\d)\. ", text)
            if sections != list("12345678"):
                problems.append(f"{rel}: expected sections 1 to 8, found {''.join(sections)}")

    kinds = {}
    for (pid, lang), (_, fm) in pages.items():
        if lang == "en":
            kinds[fm.get("kind")] = kinds.get(fm.get("kind"), 0) + 1
    print("pages by kind:", ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))
    print(f"problems: {len(problems)}")
    for line in problems:
        print(f"  {line}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
