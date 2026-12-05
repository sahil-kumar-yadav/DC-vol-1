#!/usr/bin/env python3
"""Create a new chapter file from the template.

Usage:
    python3 tools/new_chapter.py VOLUME CHAPTER [--title "Custom title"]

Example:
    python3 tools/new_chapter.py 1 4

What it does:
  * reads the chapter title from volumes/volVV/outline.md (or --title);
  * creates volumes/volVV/chapters/chCC.tex from templates/chapter_template.tex;
  * activates the chapter's \\input line in volumes/volVV/chapters/chapters.tex;
  * marks the chapter as "Draft" in outline.md.
It never overwrites an existing chapter file.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("volume", type=int, help="volume number, 1-10")
    ap.add_argument("chapter", type=int, help="chapter number within the volume")
    ap.add_argument("--title", help="override the title from outline.md")
    args = ap.parse_args()

    vol = f"vol{args.volume:02d}"
    vdir = ROOT / "volumes" / vol
    if not vdir.is_dir():
        sys.exit(f"error: {vdir} does not exist")

    outline = vdir / "outline.md"
    row = re.compile(rf"^\|\s*{args.chapter}\s*\|\s*(.+?)\s*\|\s*(\w+)\s*\|\s*$")
    title = args.title
    lines = outline.read_text(encoding="utf-8").splitlines()
    if title is None:
        for line in lines:
            m = row.match(line)
            if m:
                title = m.group(1)
                break
    if title is None:
        sys.exit(f"error: chapter {args.chapter} not found in {outline}; use --title")

    target = vdir / "chapters" / f"ch{args.chapter:02d}.tex"
    if target.exists():
        sys.exit(f"error: {target} already exists; not overwriting")

    template = (ROOT / "templates" / "chapter_template.tex").read_text(encoding="utf-8")
    body = template.replace("@TITLE@", title.replace("&", r"\&")).replace(
        "@LABEL@", f"ch:v{args.volume}-{slug(title)}"
    )
    target.write_text(body, encoding="utf-8")

    # activate the \input line
    chapters_tex = vdir / "chapters" / "chapters.tex"
    pattern = re.compile(
        rf"^%\s*(\\input\{{\\dcvolpath/chapters/ch{args.chapter:02d}\}})\s*%.*$",
        re.MULTILINE,
    )
    text = chapters_tex.read_text(encoding="utf-8")
    new_text, n = pattern.subn(r"\1", text)
    if n == 0:
        new_text = text.rstrip("\n") + (
            f"\n\\input{{\\dcvolpath/chapters/ch{args.chapter:02d}}}\n"
        )
    chapters_tex.write_text(new_text, encoding="utf-8")

    # update status in the outline
    out_lines = []
    for line in lines:
        m = row.match(line)
        if m:
            line = f"| {args.chapter} | {m.group(1)} | Draft |"
        out_lines.append(line)
    outline.write_text("\n".join(out_lines) + "\n", encoding="utf-8")

    print(f"Created {target.relative_to(ROOT)} ({title})")
    print(f"Activated it in {chapters_tex.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
