"""Sanity checks for the static site.

Usage:  python tools/check_site.py

Reports the things that silently break a page: Markdown files missing from the
generated index, article ids that no longer map to a file, image references
whose target does not exist, and in-content links pointing at an article or a
file that is not there. Exits non-zero when a hard problem is found so it can be
dropped into CI later.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
POSTS_DIR = ROOT / "content" / "posts"
INDEX = ROOT / "data" / "posts.js"
IMAGE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)")
ASSET = re.compile(r"(?:href|src)=\"([^\"]+)\"")
SKIP_SCHEME = ("http:", "https:", "mailto:", "tel:", "data:", "javascript:")
CATEGORIES = ("modelstudy", "agent", "mcpstudy", "pystudy", "algorithm",
        "other", "react", "reactnative", "vue")


def load_index() -> list[dict]:
    if not INDEX.exists():
        return []
    text = INDEX.read_text(encoding="utf-8")
    return json.loads(text[text.index("=") + 1:].rstrip().rstrip(";"))


def main() -> int:
    files = sorted(POSTS_DIR.rglob("*.md"))
    index = load_index()
    indexed = {item["file"].lstrip("/") for item in index}
    problems = 0

    print(f"markdown files : {len(files)}")
    print(f"indexed posts  : {len(index)}")

    if not index:
        print("!! data/posts.js is missing or empty — run python tools/build_index.py")
        return 1

    unindexed = [f.relative_to(ROOT).as_posix() for f in files if f.relative_to(ROOT).as_posix() not in indexed]
    if unindexed:
        problems += 1
        print(f"!! not in index ({len(unindexed)}):")
        for name in unindexed[:10]:
            print("   -", name)
    missing_files = [item["id"] for item in index if not (ROOT / item["file"].lstrip("/")).exists()]
    if missing_files:
        problems += 1
        print(f"!! index points at a missing file ({len(missing_files)}):")
        for name in missing_files[:10]:
            print("   -", name)

    broken: set[str] = set()
    for post in files:
        for src in IMAGE.findall(post.read_text(encoding="utf-8", errors="replace")):
            if src.startswith(("http", "data:")):
                continue
            target = (ROOT / src.lstrip("/")) if src.startswith("/") else (post.parent / src)
            if not target.exists():
                broken.add(src)
    if broken:
        print(f"-- image references without a file ({len(broken)}):")
        for src in sorted(broken):
            print("   -", src)
        print("   drop them into assets/images/ or leave the placeholder note in the article")

    titles = [item["title"] for item in index]
    dupes = {t for t in titles if titles.count(t) > 1}
    if dupes:
        problems += 1
        print(f"!! duplicate titles: {sorted(dupes)}")

    ids = {item["id"] for item in index}
    broken_links = []
    for post in files:
        pid = post.relative_to(POSTS_DIR).with_suffix("").as_posix()
        for raw in LINK.findall(post.read_text(encoding="utf-8", errors="replace")):
            if raw.lower().startswith(SKIP_SCHEME):
                continue
            # 只判定看起来是路径的写法，避开正文里 "[Q,K,V](q,k,v)" 这类数学/伪链接
            if not raw.startswith(("/", "./", "../")) and not raw.lower().endswith(
                (".md", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf", ".html", ".js")
            ):
                continue
            if raw.endswith(".md"):
                target = raw.lstrip("/")
                target = target[len("content/posts/"):] if target.startswith("content/posts/") else target
                target = target[len("content/"):] if target.startswith("content/") else target
                if not target.startswith(CATEGORIES):
                    target = (post.parent.relative_to(POSTS_DIR) / target).as_posix()
                if target.endswith(".md"):
                    target = target[:-3]
                if target not in ids:
                    broken_links.append((pid, raw))
            else:
                target = (ROOT / raw.lstrip("/")) if raw.startswith("/") else (post.parent / raw)
                if not target.exists():
                    broken_links.append((pid, raw))
    if broken_links:
        print(f"-- in-content links without a target ({len(broken_links)}):")
        for pid, raw in broken_links:
            print(f"   - {pid}: {raw}")

    static_broken = []
    for page in sorted(ROOT.glob("*.html")) + sorted((ROOT / "assets").glob("*.js")):
        text = page.read_text(encoding="utf-8", errors="replace")
        for raw in ASSET.findall(text):
            if raw.lower().startswith(SKIP_SCHEME) or raw.startswith("http") or "${" in raw:
                continue
            path = raw.split("#", 1)[0].split("?", 1)[0]
            if not path:  # 纯锚点
                continue
            # 脚本与样式由根目录的页面加载，因此相对路径按站点根解析
            target = (page.parent / path) if path.startswith(("./", "../")) else (ROOT / path.lstrip("/"))
            if not target.exists():
                static_broken.append((page.name, raw))
    if static_broken:
        problems += 1
        print(f"!! page assets that do not resolve ({len(static_broken)}):")
        for name, raw in static_broken:
            print(f"   - {name}: {raw}")

    print("result:", "OK" if problems == 0 else f"{problems} issue(s) to look at")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())