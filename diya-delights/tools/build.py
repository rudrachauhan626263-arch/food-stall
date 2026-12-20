"""
Build the deployable website for Diya Delights.

The readable code lives in  src/index.source.html  with short placeholders
where the photos go. This script puts the photos from  assets/  into the page
(as base64 "data:" images) and writes one self-contained file:

    site/index.html   <- upload this folder to Netlify

Usage (from the repository root):

    python3 tools/build.py

Placeholders it replaces:
    @@TEAM:<name>@@   -> assets/team/<name>.jpg
    @@MENU:<id>@@     -> assets/menu/<id>.jpg
    @@PAYQR@@         -> assets/payment/phonepe-qr.jpg
"""
import base64
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "index.source.html"
OUT = ROOT / "site" / "index.html"


def data_uri(path: pathlib.Path) -> str:
    if not path.exists():
        sys.exit(f"Missing image: {path.relative_to(ROOT)}")
    return "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode()


def main() -> None:
    html = SRC.read_text(encoding="utf-8")
    html = re.sub(r"@@TEAM:(\w+)@@", lambda m: data_uri(ROOT / "assets" / "team" / f"{m.group(1)}.jpg"), html)
    html = re.sub(r"@@MENU:(\w+)@@", lambda m: data_uri(ROOT / "assets" / "menu" / f"{m.group(1)}.jpg"), html)
    html = html.replace("@@PAYQR@@", data_uri(ROOT / "assets" / "payment" / "phonepe-qr.jpg"))
    leftover = re.findall(r"@@[A-Z]+[^@]*@@", html)
    if leftover:
        sys.exit(f"Unreplaced placeholders: {leftover}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"Built {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
