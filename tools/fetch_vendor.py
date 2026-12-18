"""Download the markdown renderer and code highlighter into assets/vendor/.

Usage:  python tools/fetch_vendor.py

The site reads these local copies, so `python -m http.server 8000` keeps
working without any CDN access.
"""

import pathlib
import urllib.request

VENDOR = pathlib.Path(__file__).resolve().parents[1] / "assets" / "vendor"

FILES = {
    "marked.min.js": "https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js",
    "purify.min.js": "https://cdn.jsdelivr.net/npm/dompurify@3.1.6/dist/purify.min.js",
    "highlight.min.js": "https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.9.0/highlight.min.js",
    "hl-dark.css": "https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.9.0/styles/github-dark.min.css",
    "hl-light.css": "https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.9.0/styles/github.min.css",
}


def main() -> None:
    VENDOR.mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        request = urllib.request.Request(url, headers={"User-Agent": "new-model-blog"})
        with urllib.request.urlopen(request, timeout=60) as response:
            body = response.read()
        (VENDOR / name).write_bytes(body)
        print(f"ok  {name:18s} {len(body):>10,d} bytes")


if __name__ == "__main__":
    main()
