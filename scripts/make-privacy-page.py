#!/usr/bin/env python3
"""Builds privacy.html (Thai + English) from source/LegalText.swift, a copy of the app's own text.

Update source/LegalText.swift from the easycut repo
(Packages/EasyCutKit/Sources/EasyCutKit/LegalText.swift), then run: python3 scripts/make-privacy-page.py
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

updated = pairs(block("static var updated", "\n"))[0]
title = pairs(block("public var title: String {\n        switch self", "public var summary"))[0]
summary = pairs(block("public var summary", "public var sections"))[0]
contact = block("private static var contactSection", "\n    }\n")
body_src = block("static var privacySections: [LegalSection] {", "contactSection\n")


def sections():
    out = []
    for part in (body_src + "LegalSection(" + contact.split("LegalSection(", 1)[1]).split("LegalSection(")[1:]:
        h, _, pts = part.partition("points: [")
        heading, *body = pairs(h)
        out.append((heading, body, pairs(pts)))
    return out


e = lambda p, i: html.escape(p[i])
parts = []
for i, code in enumerate(("th", "en")):
    parts.append(f'<article lang="{code}"><h1>{e(title, i)}</h1><p class="date">EasyCutting · {e(updated, i)}</p><p class="sum">{e(summary, i)}</p>')
    for heading, body, pts in sections():
        parts.append(f"<h2>{e(heading, i)}</h2>")
        parts += [f"<p>{e(b, i)}</p>" for b in body]
        if pts:
            parts.append("<ul>" + "".join(f"<li>{e(p, i)}</li>" for p in pts) + "</ul>")
    parts.append("</article>")

page = (
    head("นโยบายความเป็นส่วนตัว EasyCutting", "EasyCutting Privacy Policy",
         "EasyCutting ไม่เก็บข้อมูลของคุณ ทุกอย่างอยู่ใน iPhone", "EasyCutting collects no data. Everything stays on your iPhone.", "privacy.html")
    + '<main class="wrap">' + "\n".join(parts) + "</main>\n" + FOOT
)
expected = pairs(body_src) + pairs(contact) + [title, summary, updated]
missing = [t for pr in expected for t in pr if html.escape(t) not in page]
if missing:
    sys.exit("Not on the page: " + "; ".join(missing))
(root / "privacy.html").write_text(page, encoding="utf-8")
