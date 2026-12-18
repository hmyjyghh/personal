"""Repair image references left over from the VuePress site.

Usage:  python tools/fix_image_refs.py

Three kinds of leftovers exist in ``content/posts``:

1. ``/myblog/images/...`` — the prefix used by an even older version of the
   blog. The files were never committed, so the reference cannot be resolved;
   it is rewritten to ``/assets/images/...`` so that dropping the missing
   file into ``assets/images`` is enough to fix it.
2. Wrong extensions on files that do exist (``kv_cache_5.jpg`` vs
   ``kv_cache_5.png``, ``continuous-batching-6.jpg.jpg``).
3. ``::: tip`` containers, already handled by ``migrate.py``.

Only references whose target does not exist are touched, and the script prints
every change it makes.
"""

from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
POSTS = ROOT / "content" / "posts"
ASSETS = ROOT / "assets"

IMAGE_LINK = re.compile(r"(!\[[^\]]*\]\(\s*)([^)\s]+)([^)]*\))")
OLD_PREFIX = re.compile(r"^/myblog/images/")


def resolve(raw: str, base: pathlib.Path) -> pathlib.Path:
    if raw.startswith("/"):
        return ROOT / raw.lstrip("/")
    return (base / raw).resolve()


def extension_fix(raw: str, base: pathlib.Path) -> str | None:
    """Return a corrected path when only the extension is wrong."""
    target = resolve(raw, base)
    if target.exists():
        return None
    stem = target.with_suffix("")
    guesses = [stem.with_suffix(ext) for ext in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg")]
    guesses.append(pathlib.Path(str(target) + ".png"))
    guesses.append(pathlib.Path(str(target) + ".jpg"))
    for guess in guesses:
        if guess.exists():
            return "/" + guess.relative_to(ROOT).as_posix()
    return None


# 旧站还有 /myblog/images/x.png 这类引用，文件其实躺在 images 的某个子目录里，
# 目录层级在几次改版中丢了，只能按文件名回捞。
def find_by_name(raw: str, index: dict[str, list[pathlib.Path]]) -> str | None:
    name = pathlib.PurePosixPath(raw).name
    stem = pathlib.PurePosixPath(name).stem.lower()
    candidates = index.get(stem, [])
    if len(candidates) == 1:
        return "/" + candidates[0].relative_to(ROOT).as_posix()
    exact = [c for c in candidates if c.suffix.lower() == pathlib.PurePosixPath(name).suffix.lower()]
    if len(exact) == 1:
        return "/" + exact[0].relative_to(ROOT).as_posix()
    return None


def build_index() -> dict[str, list[pathlib.Path]]:
    index: dict[str, list[pathlib.Path]] = {}
    for image in (ROOT / "assets").rglob("*"):
        if image.is_file() and image.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}:
            index.setdefault(image.stem.lower(), []).append(image)
    return index


def main() -> int:
    changed = 0
    index = build_index()
    for post in sorted(POSTS.rglob("*.md")):
        text = post.read_text(encoding="utf-8")
        fixes: list[tuple[str, str]] = []

        def repl(match: re.Match) -> str:
            head, raw, tail = match.group(1), match.group(2), match.group(3)
            if raw.startswith(("http://", "https://", "data:")):
                return match.group(0)
            new = raw
            if OLD_PREFIX.match(new):
                new = "/assets/images/" + new[len("/myblog/images/"):]
            if not resolve(new, post.parent).exists():
                corrected = extension_fix(new, post.parent) or find_by_name(new, index)
                if corrected:
                    new = corrected
            if new != raw:
                fixes.append((raw, new))
            return f"{head}{new}{tail}"

        rewritten = IMAGE_LINK.sub(repl, text)
        if fixes:
            post.write_text(rewritten, encoding="utf-8", newline="\n")
            changed += 1
            print(f"{post.relative_to(ROOT).as_posix()}")
            for old, new in fixes:
                print(f"    {old}  ->  {new}")

    print(f"files changed: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())