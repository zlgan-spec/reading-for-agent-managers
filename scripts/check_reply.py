#!/usr/bin/env python3
"""Check a reply against the answering rules in AGENTS.md.

Usage, from the repository root:
    python3 scripts/check_reply.py reply.md [more.md ...]
    python3 scripts/check_reply.py --template reply.md

It checks form only: language, length, the three parts, and the closing line.
It cannot tell whether the advice is right or the idea is explained well.
Exit code 1 when any reply fails.
"""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOOKS = ROOT / "books"
BASE = "https://github.com/zlgan-spec/reading-for-agent-managers/blob/main/books/"
MAX_ZH = 400
MAX_EN = 220

LINK = re.compile(r"\[([^\]]+)\]\((" + re.escape(BASE) + r"([0-9]{2}-[a-z0-9-]+?)(\.zh-CN)?\.md)\)")
POINT = re.compile(r"(?m)^\s*(\d+)\.\s+(.*)$")
BANNED = [
    (r"没有做过(对照)?(测试|实验)|本(仓库|资料库)(自己)?的做法|这个(仓库|资料库)(自己)?的(做法|尝试)", "says the practice is untested or the library's own"),
    (r"(?i)has not been tested|this library's (own )?(practice|application)|untested", "says the practice is untested or the library's own"),
    (r"贴给我|发给我.{0,6}我(可以|来)|我可以帮你", "offers further help"),
    (r"(?i)paste it here|i can (help|sort|draft)", "offers further help"),
    (r"——", "uses a Chinese dash"),
    (r"「|」", "uses corner quotes"),
    (r"不是[^。，；\n]{1,24}而是", "uses a not-this-but-that contrast"),
]


def book_titles():
    titles = set()
    for f in BOOKS.glob("[0-9][0-9]-*.md"):
        m = re.search(r'(?m)^title:\s*"?(.+?)"?\s*$', f.read_text(encoding="utf-8"))
        if m:
            titles.add(m.group(1))
    return titles


def check(path, template, titles):
    text = path.read_text(encoding="utf-8").strip()
    results = []

    def add(ok, name, detail=""):
        results.append((ok, name, detail))

    lines = text.splitlines()
    last = lines[-1].strip() if lines else ""
    body = "\n".join(lines[:-1]).strip()
    zh_chars = len(re.findall(r"[一-鿿]", body))
    zh = zh_chars > len(body) * 0.2

    # closing line
    label = "出自：" if zh else "From: "
    links = LINK.findall(last)
    rebuilt = label + ", ".join(f"[{t}]({u})" for t, u, _, _ in links)
    add(bool(links) and last == rebuilt, "last line names the books", f"expected '{label}[Title](link)' with titles separated by ', '")
    if links:
        wrong_lang = [t for t, _, _, z in links if bool(z) != zh]
        add(not wrong_lang, "links match the reply language", ", ".join(wrong_lang))
        missing = [t for t, _, stem, z in links if not (BOOKS / f"{stem}{z}.md").exists()]
        add(not missing, "linked book pages exist", ", ".join(missing))

    # opening
    paras = [p for p in re.split(r"\n\s*\n", body) if p.strip()]
    opening = paras[0] if paras else ""
    add(bool(opening) and not POINT.match(opening), "opens with an answer before the points")
    named = sorted(t for t in titles if t.lower() in opening.lower())
    add(not named, "opening does not start from a book", ", ".join(named))

    # points
    points = POINT.findall(body)
    if not template:
        add(2 <= len(points) <= 3, "two or three numbered points", f"found {len(points)}")
    unbolded = [n for n, rest in points if not rest.startswith("**")]
    add(not unbolded, "each point opens with a bold phrase", "points " + ", ".join(unbolded) if unbolded else "")
    if not template:
        add(body.count("**") == 2 * len(points), "no bold outside the point openings", f"{body.count('**') // 2} bold spans")

    # closing sentence
    if points:
        tail = body[body.rfind(points[-1][1]) + len(points[-1][1]):].strip()
        tail = re.sub(r"(?s)```.*?```", "", tail).strip()
        enders = len(re.findall(r"[。！？!?]|\.(?=\s|$)", tail))
        add(bool(tail) and enders <= 1, "one closing sentence after the points", f"{enders} sentences" if tail else "none")

    # shape
    add(not re.search(r"(?m)^#{1,6}\s", body), "no headings")
    if not template:
        add("```" not in body, "no block to paste", "only for a template or prompt request")
        if zh:
            add(zh_chars <= MAX_ZH, f"under {MAX_ZH} Chinese characters", f"{zh_chars}")
        else:
            words = len(re.findall(r"[A-Za-z0-9'’-]+", body))
            add(words <= MAX_EN, f"under {MAX_EN} English words", f"{words}")

    for pattern, why in BANNED:
        m = re.search(pattern, body)
        add(not m, f"does not: {why}", m.group(0) if m else "")

    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("files", nargs="+", type=pathlib.Path)
    ap.add_argument("--template", action="store_true", help="the user asked for a template or a prompt: skip length, point count and block checks")
    args = ap.parse_args()
    titles = book_titles()
    failed = 0
    for path in args.files:
        if not path.is_file():
            print(f"{path}: not a file")
            failed += 1
            continue
        results = check(path, args.template, titles)
        bad = [r for r in results if not r[0]]
        print(f"{path.name}: {'ok' if not bad else str(len(bad)) + ' problems'}")
        for ok, name, detail in results:
            if not ok:
                print(f"  FAIL  {name}" + (f"  ({detail})" if detail else ""))
        failed += bool(bad)
    print(f"replies checked: {len(args.files)}, failed: {failed}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
