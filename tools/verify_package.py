"""Self-check for this package: relative links, secret patterns, size outliers.

Usage:  python tools/verify_package.py [repo-root]

Checks:
  1. every relative href/src in the deck pages, the gallery and the README image
     resolves to a file inside the repo (external URLs and `about:blank` skipped);
  2. no API-key / token / private-key patterns in text files;
  3. no single file above 50 MB (GitHub warns from there);
  4. prints per-directory file counts and sizes for the manifest.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]).resolve()
MAX_FILE_MB = 50

LINK_TARGETS = [
    "sites/defense-slides/index.html",
    "sites/defense-slides/export-deck.html",
    "sites/defense-slides/design-demos/gallery.html",
    "README.md",
]
SKIP_PREFIX = ("http", "#", "data:", "javascript:", "mailto:", "about:")

SECRET_PATTERNS = {
    "openai-style key": re.compile(r"sk-[A-Za-z0-9_\-]{20,}"),
    "github token": re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    "github pat": re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    "aws key id": re.compile(r"AKIA[0-9A-Z]{16}"),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----"),
}
TEXT_SUFFIX = {".md", ".html", ".py", ".js", ".mjs", ".css", ".json", ".txt", ".yml", ".yaml", ".example", ".css"}

# Markdown files whose relative links must resolve (research docs may legitimately point at the upstream repo)
MD_TARGETS = [
    "README.md",
    "MANIFEST.md",
    "sites/defense-slides/revisions/2026-12-08/README.md",
    "research/DACHUANG_PRE_DEFENSE_20261214.zh-CN.md",
]


def norm_join(base: str, ref: str) -> str:
    parts: list[str] = []
    for part in f"{base}/{ref}".split("/"):
        if part == "..":
            parts.pop()
        elif part and part != ".":
            parts.append(part)
    return "/".join(parts)


def main() -> int:
    files = [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]
    names = {p.relative_to(ROOT).as_posix() for p in files}
    total = sum(p.stat().st_size for p in files)
    print(f"files: {len(files)}   size: {total / 1024 / 1024:.2f} MB")

    targets = list(LINK_TARGETS) + sorted(
        n for n in names if n.startswith("sites/defense-slides/slides/") and n.endswith(".html")
    )
    broken = []
    for name in targets:
        text = (ROOT / name).read_text(encoding="utf-8", errors="ignore")
        base = str(Path(name).parent.as_posix())
        refs = re.findall(r'(?:href|src)="([^"]+)"', text)
        if name == "sites/defense-slides/index.html":
            # The viewer loads these paths from its slide manifest at runtime.
            refs += re.findall(r'\b(?:file|thumb):\s*"([^"]+)"', text)
        if name == "README.md":
            refs += re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text)
        for ref in refs:
            if ref.startswith(SKIP_PREFIX):
                continue
            ref = ref.split("#")[0].split("?")[0]
            if not ref:
                continue
            target = norm_join(base, ref)
            if target not in names:
                broken.append((name, ref))

    for name in MD_TARGETS:
        text = (ROOT / name).read_text(encoding="utf-8", errors="ignore")
        base = str(Path(name).parent.as_posix())
        for ref in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", text):
            if ref.startswith(SKIP_PREFIX):
                continue
            ref = ref.split("#")[0].split("?")[0]
            if not ref:
                continue
            target = norm_join(base, ref)
            if target not in names:
                broken.append((name, ref))
    print(f"relative links: {len(targets) + len(MD_TARGETS)} files checked, {len(broken)} broken")
    for item in broken:
        print("  BROKEN", item)

    hits = []
    for path in files:
        if path.suffix.lower() not in TEXT_SUFFIX:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for label, pattern in SECRET_PATTERNS.items():
            for match in pattern.finditer(text):
                hits.append((path.relative_to(ROOT).as_posix(), label, match.group(0)[:12] + "..."))
    print(f"secret scan: {len(hits)} hit(s)")
    for item in hits:
        print("  HIT", item)

    big = [(p.relative_to(ROOT).as_posix(), p.stat().st_size / 1024 / 1024) for p in files
           if p.stat().st_size > MAX_FILE_MB * 1024 * 1024]
    print(f"files over {MAX_FILE_MB} MB: {len(big)}")
    for name, size in big:
        print(f"  {size:.1f} MB {name}")

    ok = not broken and not hits and not big
    print("RESULT:", "OK" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
