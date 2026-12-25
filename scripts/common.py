"""Shared page pieces for the site (header, footer, head)."""
import html

SITE = "EasyCutting"


def head(title_th, title_en, desc_th, desc_en, path):
    return f'''<!DOCTYPE html>
<html lang="th" data-lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title_th)} | {html.escape(title_en)}</title>
<meta name="description" content="{html.escape(desc_th)} {html.escape(desc_en)}">
<meta property="og:title" content="{html.escape(title_en)}">
<meta property="og:description" content="{html.escape(desc_en)}">
<meta property="og:image" content="assets/icon.png">
<link rel="icon" href="assets/favicon.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="assets/style.css">
</head><body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html"><img src="assets/favicon.png" alt="" width="32" height="32">{SITE}</a>
<nav class="links"><a href="index.html#features"><span lang="th">ฟีเจอร์</span><span lang="en">Features</span></a><a href="index.html#pricing"><span lang="th">ราคา</span><span lang="en">Pricing</span></a><a href="privacy.html"><span lang="th">ความเป็นส่วนตัว</span><span lang="en">Privacy</span></a></nav>
<div class="lang" role="group" aria-label="Language"><button data-l="th" aria-pressed="true">ไทย</button><button data-l="en" aria-pressed="false">EN</button></div>
</div></header>
'''


FOOT = '''<footer><div class="wrap">
<p><a href="privacy.html"><span lang="th">นโยบายความเป็นส่วนตัว</span><span lang="en">Privacy Policy</span></a>
<a href="terms.html"><span lang="th">ข้อกำหนดการใช้งาน</span><span lang="en">Terms of Use</span></a>
<a href="mailto:luckysnap.support@gmail.com"><span lang="th">ติดต่อ</span><span lang="en">Contact</span></a></p>
<p>© 2026 EasyCutting. <span lang="th">Apple และ App Store เป็นเครื่องหมายการค้าของ Apple Inc.</span><span lang="en">Apple and App Store are trademarks of Apple Inc.</span></p>
</div></footer>
<script src="assets/lang.js"></script>
</body></html>
'''
