#!/usr/bin/env python3
"""
linkcheck.py — Extract URLs from LLM output and check that they resolve.

Supports Markdown (.md, .txt) and Word (.docx) files. Pulls out both bare URLs
and links hidden behind hyperlinked text, then reports which ones return HTTP 200.

Usage:
    python linkcheck.py <file>

Output: a console list of every link with a green check (resolves) or a red X
(plus the HTTP status code or error) for ones that don't.
"""

import re
import sys
import zipfile
from xml.etree import ElementTree as ET

import requests

# --- Console colours -------------------------------------------------------
GREEN = "\033[92m"
RED = "\033[91m"
DIM = "\033[2m"
RESET = "\033[0m"
CHECK = f"{GREEN}\u2713{RESET}"   # ✓
CROSS = f"{RED}\u2717{RESET}"     # ✗

# A reasonably tight URL pattern for bare links in plain text / markdown.
URL_RE = re.compile(r"https?://[^\s\)\]\}<>\"']+")

# Markdown inline link: [display text](http://url)
MD_LINK_RE = re.compile(r"\[[^\]]*\]\((https?://[^\s\)]+)\)")

# WordprocessingML namespaces
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"


def clean(url: str) -> str:
    """Strip trailing punctuation that commonly clings to URLs in prose."""
    return url.rstrip(".,;:!?)\u201d\u2019\"'")


def extract_from_markdown(text: str) -> list[str]:
    """Pull links from markdown / plain text: inline links + bare URLs."""
    found = []
    # Inline markdown links first (so we capture the URL, not the display text).
    for m in MD_LINK_RE.finditer(text):
        found.append(m.group(1))
    # Then any bare URLs anywhere in the text.
    for m in URL_RE.finditer(text):
        found.append(m.group(0))
    return [clean(u) for u in found]


def extract_from_docx(path: str) -> list[str]:
    """Pull links from a .docx.

    Two sources matter:
      1. Hyperlinked text — the display text sits in document.xml, but the real
         URL lives in word/_rels/document.xml.rels, keyed by an r:id. These are
         the ones a naive text dump would miss entirely.
      2. Bare URLs typed directly into the body text.
    """
    found = []
    with zipfile.ZipFile(path) as z:
        # 1. Hyperlink relationships (external targets only).
        try:
            rels_xml = z.read("word/_rels/document.xml.rels")
            rels = ET.fromstring(rels_xml)
            for rel in rels.findall(f"{{{REL_NS}}}Relationship"):
                if rel.get("Type", "").endswith("/hyperlink"):
                    target = rel.get("Target", "")
                    if target.startswith("http"):
                        found.append(target)
        except KeyError:
            pass  # No rels file; fine, just means no hyperlinks.

        # 2. Bare URLs sitting in the visible text.
        doc_xml = z.read("word/document.xml")
        root = ET.fromstring(doc_xml)
        text = "".join(node.text or "" for node in root.iter(f"{{{W_NS}}}t"))
        for m in URL_RE.finditer(text):
            found.append(m.group(0))

    return [clean(u) for u in found]


def extract_links(path: str) -> list[str]:
    lower = path.lower()
    if lower.endswith(".docx"):
        links = extract_from_docx(path)
    elif lower.endswith((".md", ".txt", ".markdown")):
        with open(path, encoding="utf-8") as f:
            links = extract_from_markdown(f.read())
    else:
        sys.exit(f"Unsupported file type: {path}\nSupported: .md, .txt, .docx")

    # De-dupe while preserving order of first appearance.
    seen = set()
    unique = []
    for u in links:
        if u not in seen:
            seen.add(u)
            unique.append(u)
    return unique


def check(url: str) -> tuple[bool, str]:
    """Return (resolved, detail). MVP = does it return HTTP 200?"""
    try:
        # HEAD first (cheap); fall back to GET since some servers reject HEAD.
        resp = requests.head(url, allow_redirects=True, timeout=10,
                             headers={"User-Agent": "linkcheck/1.0"})
        if resp.status_code == 405 or resp.status_code >= 400:
            resp = requests.get(url, allow_redirects=True, timeout=10,
                               headers={"User-Agent": "linkcheck/1.0"})
        ok = resp.status_code == 200
        return ok, str(resp.status_code)
    except requests.RequestException as e:
        return False, type(e).__name__


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python linkcheck.py <file.md|file.docx|file.txt>")

    path = sys.argv[1]
    links = extract_links(path)

    if not links:
        print("No links found.")
        return

    print(f"\nChecking {len(links)} link(s) from {path}:\n")
    failures = 0
    for url in links:
        ok, detail = check(url)
        if ok:
            print(f"  {CHECK} {url}")
        else:
            failures += 1
            print(f"  {CROSS} {url}  {DIM}[{detail}]{RESET}")

    print(f"\n{len(links) - failures} OK, {failures} failed.\n")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
