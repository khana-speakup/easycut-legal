#!/usr/bin/env python3
"""Builds privacy.html and terms.html (Thai + English) from source/LegalText.swift, a copy of the app's own text.

Update source/LegalText.swift from the easycut repo
(Packages/EasyCutKit/Sources/EasyCutKit/LegalText.swift), then run: python3 scripts/make-legal-pages.py
"""
import html
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import FOOT, head

root = pathlib.Path(__file__).resolve().parent.parent
swift = (root / "source/LegalText.swift").read_text(encoding="utf-8")
PAIR = r'tr\("([^"]*)", "([^"]*)"\)'
pairs = lambda t: re.findall(PAIR, t)
block = lambda a, b: swift.split(a, 1)[1].split(b, 1)[0]
e = lambda p, i: html.escape(p[i])

updated = pairs(block("static var updated", "\n"))[0]
titles = pairs(block("public var title: String {\n        switch self", "public var summary"))
summaries = pairs(block("public var summary", "public var sections"))
contact = block("private static var contactSection", "\n    }\n")
apple_url = re.search(r'appleLicenseURL = URL\(string: "([^"]+)"', swift).group(1)

PAGES = {
    "privacy": (0, "static var privacySections: [LegalSection] {", "privacy.html",
                ("นโยบายความเป็นส่วนตัว EasyCutting", "EasyCutting Privacy Policy"),
                ("EasyCutting ไม่เก็บข้อมูลของคุณ ทุกอย่างอยู่ใน iPhone", "EasyCutting collects no data. Everything stays on your iPhone.")),
    "terms": (1, "static var termsSections: [LegalSection] {", "terms.html",
              ("ข้อกำหนดการใช้งาน EasyCutting", "EasyCutting Terms of Use"),
              ("ข้อกำหนดการใช้งานแอพ EasyCutting", "The terms of use of the EasyCutting app.")),
}

for key, (n, start, out, ptitle, pdesc) in PAGES.items():
    body_src = block(start, "contactSection\n")
    secs = []
    for part in (body_src + "LegalSection(" + contact.split("LegalSection(", 1)[1]).split("LegalSection(")[1:]:
        h, _, pts = part.partition("points: [")
        heading, *body = pairs(h)
        secs.append((heading, body, pairs(pts)))
    parts = []
    for i, code in enumerate(("th", "en")):
        parts.append(f'<article lang="{code}"><h1>{e(titles[n], i)}</h1><p class="date">EasyCutting · {e(updated, i)}</p><p class="sum">{e(summaries[n], i)}</p>')
        for heading, body, pts in secs:
            parts.append(f"<h2>{e(heading, i)}</h2>")
            parts += [f"<p>{e(b, i)}</p>" for b in body]
            if pts:
                parts.append("<ul>" + "".join(f"<li>{e(p, i)}</li>" for p in pts) + "</ul>")
        if key == "terms":
            label = ("สัญญาอนุญาตมาตรฐานของ Apple (Standard EULA)", "Apple's standard license (Standard EULA)")[i]
            parts.append(f'<p><a href="{apple_url}">{label}</a></p>')
        parts.append("</article>")
    page = head(*ptitle, *pdesc, out) + '<main class="wrap">' + "\n".join(parts) + "</main>\n" + FOOT
    expected = pairs(body_src) + pairs(contact) + [titles[n], summaries[n], updated]
    missing = [t for pr in expected for t in pr if html.escape(t) not in page]
    if missing:
        sys.exit(f"Not on {out}: " + "; ".join(missing))
    (root / out).write_text(page, encoding="utf-8")
