"""One-off migration from the legacy VuePress blog into this repository.

Usage:  python tools/migrate.py

What it copies
--------------
1. ``model-blog/docs/.vuepress/public/**``  ->  ``assets/**``   (images, logo)
2. ``model-blog/docs/<category>/*.md``      ->  ``content/posts/<category>/*.md``

Every copied Markdown file is rewritten so that the old VuePress asset prefix
(``/hmblog/images/...``) points at the new location (``/assets/images/...``).
Nothing in ``model-blog`` is modified.
"""

from __future__ import annotations

import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LEGACY = ROOT.parent / "model-blog" / "docs"
LEGACY_PUBLIC = LEGACY / ".vuepress" / "public"
POSTS = ROOT / "content" / "posts"

SKIP_NAMES = {"README.md", "guide.md"}

# /hmblog//images/x.png, /hmblog/images/x.png, /images/x.png, ./images/x.png
IMAGE_PREFIX = re.compile(r"""(?<![\w./-])(?:/hmblog)+/+images/""")
BARE_IMAGES = re.compile(r"""(?<![\w./-])/+images/""")
REL_IMAGES = re.compile(r"""\.\./+images/""")
# VuePress container syntax ::: tip / ::: warning / ::: danger -> Markdown alert
CONTAINER = re.compile(r"^(\s*):::\s*(tip|warning|danger|info)\s*(?:\n|$)", re.IGNORECASE)
CONTAINER_CLOSE = re.compile(r"^(\s*):::\s*$")

CATEGORY_ORDER = [
    "modelstudy",
    "agent",
    "mcpstudy",
    "pystudy",
    "algorithm",
    "other",
    "react",
    "reactnative",
    "vue",
]


def sanitize_name(name: str) -> str:
    """Keep file names URL safe; legacy copies are named like `sort copy.md`."""
    return re.sub(r"\s+", "-", name)


def rewrite_markdown(text: str) -> tuple[str, int]:
    """Return rewritten markdown plus the number of asset-path fixes."""
    fixes = 0

    def sub(pattern: re.Pattern, repl: str, value: str) -> str:
        nonlocal fixes
        value, count = pattern.subn(repl, value)
        fixes += count
        return value

    text = sub(IMAGE_PREFIX, "/assets/images/", text)
    text = sub(REL_IMAGES, "/assets/images/", text)
    text = sub(BARE_IMAGES, "/assets/images/", text)

    # Collapse the doubled slash left by paths written as /hmblog//images/.
    text = text.replace("/assets//images/", "/assets/images/")

    lines: list[str] = []
    for line in text.splitlines():
        match = CONTAINER.match(line)
        if match:
            kind = match.group(2).lower()
            token = {"tip": "[!TIP]", "warning": "[!WARNING]", "danger": "[!WARNING]", "info": "[!NOTE]"}[kind]
            lines.append(f"{match.group(1)}> {token}")
            continue
        if CONTAINER_CLOSE.match(line):
            continue
        lines.append(line)

    return "\n".join(lines) + ("\n" if text.endswith("\n") else ""), fixes


def copy_public_assets() -> int:
    if not LEGACY_PUBLIC.exists():
        print(f"missing legacy public dir: {LEGACY_PUBLIC}")
        return 0
    count = 0
    for source in sorted(LEGACY_PUBLIC.rglob("*")):
        relative = source.relative_to(LEGACY_PUBLIC)
        target = ROOT / "assets" / relative
        if source.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        count += 1
    return count


def copy_posts() -> int:
    if not LEGACY.exists():
        print(f"missing legacy docs dir: {LEGACY}")
        return 0

    sources = [p for p in LEGACY.rglob("*.md") if p.name not in SKIP_NAMES and ".vuepress" not in p.parts]
    total_fixes = 0
    for source in sorted(sources):
        category = source.relative_to(LEGACY).parts[0]
        target = POSTS / category / sanitize_name(source.name)
        target.parent.mkdir(parents=True, exist_ok=True)
        text = source.read_text(encoding="utf-8", errors="replace")
        rewritten, fixes = rewrite_markdown(text)
        target.write_text(rewritten, encoding="utf-8", newline="\n")
        total_fixes += fixes

    print(f"posts copied: {len(sources)}  asset-path fixes: {total_fixes}")
    for category in CATEGORY_ORDER:
        folder = POSTS / category
        if folder.exists():
            print(f"  {category:12s} {len(list(folder.glob('*.md')))}")
    return len(sources)


def main() -> int:
    if not LEGACY.exists():
        print(f"legacy blog not found at {LEGACY}", file=sys.stderr)
        return 1

    asset_count = copy_public_assets()
    print(f"public assets copied: {asset_count}")
    copy_posts()
    print("done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())