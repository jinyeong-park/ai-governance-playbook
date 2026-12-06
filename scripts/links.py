#!/usr/bin/env python3
"""Check that every internal link in the markdown resolves.

The playbook's artefacts cite each other, and the framework crosswalk links to
the evidence for each control. A broken link there is not cosmetic: it means a
control claims evidence that cannot be found, which is the exact failure the
repo argues against. So this is a build gate, not a lint.

Checks link targets that are repo-relative paths, and the heading anchors they
point at. Skips external URLs and anything inside a fenced code block.

Exit 0 if every link resolves, 1 otherwise.
"""
from __future__ import annotations
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FENCE = re.compile(r"^\s*(```|~~~)")
LINK = re.compile(r"\[(?:[^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)


def strip_fences(text: str) -> list[tuple[int, str]]:
    """Return (1-based line number, line) for lines outside fenced code blocks."""
    out, in_fence = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append((n, line))
    return out


def slug(heading: str) -> str:
    """GitHub's heading-anchor slug, closely enough for our own headings."""
    s = heading.strip().lower()
    s = re.sub(r"`|\*|_|~", "", s)              # inline code / emphasis markers
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)  # links keep their text
    s = re.sub(r"[^\w\s-]", "", s)              # drop punctuation
    return re.sub(r"\s+", "-", s.strip())


def anchors(path: pathlib.Path) -> set[str]:
    found = set()
    for _, line in strip_fences(path.read_text(encoding="utf-8")):
        m = HEADING.match(line)
        if m:
            found.add(slug(m.group(2)))
    return found


def main() -> int:
    files = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)
    anchor_cache: dict[pathlib.Path, set[str]] = {}
    checked = 0
    broken: list[str] = []

    for f in files:
        rel = f.relative_to(ROOT)
        for lineno, line in strip_fences(f.read_text(encoding="utf-8")):
            for target in LINK.findall(line):
                if EXTERNAL.match(target):
                    continue
                checked += 1
                frag = ""
                if "#" in target:
                    target, frag = target.split("#", 1)
                dest = (f.parent / target).resolve() if target else f
                if target:
                    if not dest.exists():
                        broken.append(f"{rel}:{lineno}  missing file: {target}")
                        continue
                    if ROOT not in dest.parents and dest != ROOT:
                        broken.append(f"{rel}:{lineno}  points outside the repo: {target}")
                        continue
                if frag and dest.suffix == ".md":
                    if dest not in anchor_cache:
                        anchor_cache[dest] = anchors(dest)
                    if frag.lower() not in anchor_cache[dest]:
                        where = target or rel.name
                        broken.append(f"{rel}:{lineno}  missing anchor: {where}#{frag}")

    for b in broken:
        print(f"BROKEN {b}")
    print(f"\n{checked} internal link(s) checked across {len(files)} file(s), "
          f"{len(broken)} broken")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
