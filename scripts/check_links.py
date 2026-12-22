#!/usr/bin/env python3
"""
ローカルリンクの切れを _site/ 内の HTML から検査するスクリプト。

絶対パス（GitHub Pages の /<repo>/... のようなサイトルート基準リンク）や
フラグメント（#...）・クエリ（?...）を含むリンクにも対応する。
"""
import sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse

SITE_DIR = Path(__file__).resolve().parent.parent / "_site"


class LinkExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag in ("a", "link"):
            href = dict(attrs).get("href", "")
            if href and not href.startswith(
                ("http://", "https://", "mailto:", "data:", "javascript:", "#")
            ):
                self.links.append(href)


def candidates(base_file: Path, href: str):
    """リンク先としてあり得るパス候補を返す。"""
    raw = unquote(urlparse(href).path)
    if not raw:
        return
    p = Path(raw)
    if raw.startswith("/"):
        # サイトルート基準。先頭セグメント（GitHub Pages の
        # /docker-sandboxes-tutorial/ のようなベースパス）を除いたものから試す。
        parts = [seg for seg in p.parts if seg not in ("/", ".", "..")]
        yield SITE_DIR / Path(*parts)
        if len(parts) > 1:
            yield SITE_DIR / Path(*parts[1:])
            yield base_file.parent / Path(*parts[1:])
    else:
        yield base_file.parent / p
        yield SITE_DIR / p


def exists(base_file: Path, href: str) -> bool:
    for c in candidates(base_file, href):
        if c.exists() or (c.is_dir() and (c / "index.html").exists()):
            return True
        if c.suffix == "" and Path(str(c) + ".html").exists():
            return True
    return False


def check():
    if not SITE_DIR.exists():
        print(f"Error: {SITE_DIR} does not exist. Run `quarto render` first.")
        sys.exit(1)

    errors = 0
    for html_file in SITE_DIR.rglob("*.html"):
        parser = LinkExtractor()
        parser.feed(html_file.read_text(encoding="utf-8"))
        for link in parser.links:
            if not exists(html_file, link):
                rel = html_file.relative_to(SITE_DIR)
                print(f"Broken link: {rel} -> {link}")
                errors += 1

    if errors:
        print(f"\n{errors} broken link(s) found.")
        sys.exit(1)
    else:
        print("All local links are valid.")
        sys.exit(0)


if __name__ == "__main__":
    check()
