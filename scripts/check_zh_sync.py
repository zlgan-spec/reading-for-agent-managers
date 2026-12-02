#!/usr/bin/env python3
"""Flag Chinese companion pages whose source_sha256 no longer matches the English file.

The English file named in each books/*.zh-CN.md frontmatter `source` field is
hashed and compared with `source_sha256`. Run it from the repository root
after editing any English book page.
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

BOOKS = Path(__file__).resolve().parent.parent / "books"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    data: dict[str, str] = {}
    for line in text[3:end].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()
    return data


def main() -> int:
    zh_files = sorted(BOOKS.glob("[0-9][0-9]-*.zh-CN.md"))
    en_names = {p.name for p in BOOKS.glob("[0-9][0-9]-*.md") if not p.name.endswith(".zh-CN.md")}

    ok: list[str] = []
    stale: list[str] = []
    missing: list[str] = []

    seen_sources: set[str] = set()

    for zh in zh_files:
        fm = parse_frontmatter(zh.read_text(encoding="utf-8"))
        source = fm.get("source", "").strip()
        recorded = fm.get("source_sha256", "").strip()
        if not source:
            missing.append(f"{zh.name}: no source field")
            continue
        seen_sources.add(source)
        en = BOOKS / source
        if not en.is_file():
            missing.append(f"{zh.name}: English file not found: {source}")
            continue
        actual = sha256_file(en)
        if not recorded:
            missing.append(f"{zh.name}: no source_sha256 field")
            continue
        if recorded != actual:
            stale.append(f"{zh.name}: source_sha256 stale (recorded {recorded}, actual {actual})")
        else:
            ok.append(zh.name)

    for name in sorted(en_names):
        if name not in seen_sources:
            missing.append(f"{name}: no Chinese companion naming it as source")

    print(f"ok: {len(ok)}")
    for line in ok:
        print(f"  ok      {line}")
    print(f"stale: {len(stale)}")
    for line in stale:
        print(f"  stale   {line}")
    print(f"missing: {len(missing)}")
    for line in missing:
        print(f"  missing {line}")

    if stale or missing:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
