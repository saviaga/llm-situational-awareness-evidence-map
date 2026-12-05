#!/usr/bin/env python3
"""Check relative Markdown links and heading anchors in this repository.

Usage (from repo root or any directory):
    python3 scripts/check_links.py
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

LINK_RE = re.compile(r"(?<!\!)\[([^\]]*)\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


def gfm_anchor(heading: str) -> str:
    text = heading.strip()
    text = text.lower()
    text = re.sub(r"[^\w\s\-]", "", text, flags=re.UNICODE)
    text = re.sub(r"\s+", "-", text)
    text = re.sub(r"-{2,}", "-", text).strip("-")
    return text


def collect_anchors(md: str) -> dict[str, int]:
    """Return {anchor: count} including GitHub-style de-duplication suffixes."""
    seen: dict[str, int] = defaultdict(int)
    anchors: dict[str, int] = defaultdict(int)
    for line in md.splitlines():
        m = HEADING_RE.match(line)
        if not m:
            continue
        base = gfm_anchor(m.group(2))
        n = seen[base]
        seen[base] += 1
        slug = base if n == 0 else f"{base}-{n}"
        anchors[slug] += 1
    return anchors


def iter_markdown_files() -> list[Path]:
    files = [ROOT / "README.md"]
    docs = ROOT / "docs"
    if docs.is_dir():
        files.extend(sorted(docs.glob("*.md")))
    return [p for p in files if p.is_file()]


def classify_href(href: str) -> str:
    href = href.strip()
    if href.startswith("#"):
        return "anchor"
    if href.startswith("http://") or href.startswith("https://") or href.startswith("mailto:"):
        return "external"
    if href.startswith("data:"):
        return "data-uri"
    return "relative"


def check() -> int:
    files = iter_markdown_files()
    anchors_by_file: dict[Path, dict[str, int]] = {}
    for path in files:
        anchors_by_file[path] = collect_anchors(path.read_text())

    errors: list[str] = []
    warnings: list[str] = []
    checked = 0

    for path in files:
        text = path.read_text()
        for m in LINK_RE.finditer(text):
            label, href = m.group(1), m.group(2).strip()
            # strip optional title in quotes
            if href.startswith("<") and href.endswith(">"):
                href = href[1:-1]
            href = re.sub(r'\s+".*"$', "", href)
            href = re.sub(r"\s+'.*'$", "", href)
            kind = classify_href(href)
            if kind == "external":
                continue
            checked += 1
            if kind == "anchor":
                slug = href[1:]
                if slug not in anchors_by_file[path]:
                    errors.append(f"{path.relative_to(ROOT)}: missing anchor {href} (link text: {label!r})")
                continue
            # relative
            file_part, _, frag = href.partition("#")
            target = (path.parent / file_part).resolve() if file_part else path.resolve()
            try:
                target.relative_to(ROOT)
            except ValueError:
                errors.append(f"{path.relative_to(ROOT)}: link escapes repo: {href}")
                continue
            if file_part and not target.exists():
                errors.append(f"{path.relative_to(ROOT)}: missing file {href} (resolved {target})")
                continue
            if frag:
                # only check anchors in markdown we indexed
                if target not in anchors_by_file:
                    if target.suffix.lower() == ".md":
                        anchors_by_file[target] = collect_anchors(target.read_text())
                    else:
                        warnings.append(f"{path.relative_to(ROOT)}: fragment on non-markdown file {href}")
                        continue
                if frag not in anchors_by_file[target]:
                    errors.append(
                        f"{path.relative_to(ROOT)}: missing anchor #{frag} in {target.relative_to(ROOT)} "
                        f"(link text: {label!r})"
                    )
                    # suggest close matches
                    close = [a for a in anchors_by_file[target] if frag.replace("--", "-") == a or a.endswith(frag[-20:])]
                    if close:
                        errors[-1] += f" (nearby: {close[:3]})"

    print(f"Checked {checked} relative/anchor links in {len(files)} markdown files.")
    if warnings:
        print(f"{len(warnings)} warning(s):")
        for w in warnings:
            print("  WARN", w)
    if errors:
        print(f"{len(errors)} error(s):")
        for e in errors:
            print("  ERROR", e)
        return 1
    print("All relative links and anchors resolved.")
    return 0


if __name__ == "__main__":
    sys.exit(check())
