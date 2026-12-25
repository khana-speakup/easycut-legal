#!/usr/bin/env python3
"""Builds index.html (the promo page). Run: python3 scripts/make-index-page.py"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import FOOT, head

T = lambda th, en: f'<span lang="th">{th}</span><span lang="en">{en}</span>'

FEATURES = [
    ("ตัดต่อง่ายในไม่กี่ปุ่ม", "Simple editing", "ตัด แบ่ง รวมคลิป เร่งหรือหน่วงความเร็ว ใส่ข้อความและเพลง แล้ว Export", "Trim, split, merge, speed up or slow down, add text and music, then export."),
    ("คำบรรยายอัตโนมัติ ภาษาไทย", "Automatic captions", "สร้างคำบรรยายจากเสียงพูดในเครื่องของคุณ ไม่ต้องอัปโหลดวิดีโอไปที่ไหน", "Captions made from speech right on your iPhone. Your video is never uploaded."),
    ("ตัดอัตโนมัติ", "Auto cut", "ตัดช่วงเงียบทิ้ง หรือตัดให้ลงจังหวะเพลงอัตโนมัติ", "Remove silences, or cut to the beat of your music, automatically."),
    ("ผสมและตัดต่ออัตโนมัติ", "Auto mix & cut", "โยนคลิปเข้าไป แล้วให้แอพจัดเป็นวิดีโอสั้นให้ (Pro)", "Drop in your clips and get a finished short video (Pro)."),
    ("รูปนิ่งเป็นวิดีโอ", "Photos to video", "เปลี่ยนรูปเป็นวิดีโอพร้อมเอฟเฟกต์ซูมและเลื่อน (Pro)", "Turn photos into video with zoom and pan motion (Pro)."),
    ("เครื่องมือเสริมครบ", "More tools", "ซ้อนภาพ เปลี่ยนพื้นหลัง เล่นย้อน ภาพหยุด ลดเสียงรบกวน เสียงพากย์ และเทมเพลต", "Overlays, background change, reverse, freeze frame, noise reduction, voiceover and templates."),
]

features = "".join(f'<div class="card"><h3>{T(a, b)}</h3><p>{T(c, d)}</p></div>' for a, b, c, d in FEATURES)

body = f'''<main>
<div class="wrap hero">
<div>
<h1>{T("ตัดต่อวิดีโอบน iPhone ให้ง่าย เร็ว และเป็นส่วนตัว", "Video editing on iPhone that is simple, fast and private")}</h1>
<p class="lead">{T("EasyCutting ทำงานในเครื่องทั้งหมด ไม่มีบัญชี ไม่มีโฆษณา ไม่มีลายน้ำ และไม่ส่งวิดีโอของคุณออกไปไหน", "EasyCutting works entirely on your device. No account, no ads, no watermark, and your videos are never sent anywhere.")}</p>
<span class="badge">{T("เร็วๆ นี้บน App Store", "Coming soon to the App Store")}</span>
<p class="note">{T("ยังไม่เปิดให้ดาวน์โหลด", "Not available to download yet.")}</p>
</div>
<img class="icon" src="assets/icon.png" alt="EasyCutting" width="260" height="260">
</div>

<section id="features"><div class="wrap">
<h2>{T("ทำอะไรได้บ้าง", "What it does")}</h2>
<div class="grid">{features}</div>
</div></section>

<section id="privacy-promise"><div class="wrap">
<h2>{T("ข้อมูลของคุณอยู่ที่คุณ", "Your data stays with you")}</h2>
<div class="card"><p>{T("วิดีโอ รูป เสียง และโปรเจกต์อยู่ใน iPhone ของคุณเท่านั้น แอพไม่มีเซิร์ฟเวอร์ของเรา ไม่มีเครื่องมือติดตาม และไม่มีโฆษณาของบุคคลที่สาม", "Your videos, photos, audio and projects stay on your iPhone. The app has no server of ours, no tracking and no third-party ads.")} <a href="privacy.html">{T("อ่านนโยบายความเป็นส่วนตัว", "Read the Privacy Policy")}</a></p></div>
</div></section>

<section id="pricing"><div class="wrap">
<h2>{T("ใช้ฟรี อัปเกรดเมื่อต้องการ", "Free to use, upgrade when you want")}</h2>
<div class="plans">
<div class="card plan"><h3>{T("ฟรี", "Free")}</h3><div class="price">0 ฿</div>
<ul><li>{T("ตัดต่อพื้นฐานและเครื่องมือส่วนใหญ่", "Core editing and most tools")}</li><li>{T("คำบรรยายและตัดอัตโนมัติ", "Captions and auto cut")}</li><li>{T("Export ไม่มีลายน้ำ", "Export with no watermark")}</li></ul></div>
<div class="card plan"><h3>Pro {T("รายเดือน", "monthly")}</h3><div class="price">49 ฿ <small>/ {T("เดือน", "month")}</small></div>
<ul><li>{T("ผสมและตัดต่ออัตโนมัติ", "Auto mix & cut")}</li><li>{T("รูปนิ่งเป็นวิดีโอ", "Photos to video")}</li><li>{T("ต่ออายุอัตโนมัติ ยกเลิกได้ทุกเมื่อ", "Renews automatically, cancel anytime")}</li></ul></div>
<div class="card plan"><h3>Pro {T("ซื้อขาด", "lifetime")}</h3><div class="price">199 ฿ <small>{T("ครั้งเดียว", "one time")}</small></div>
<ul><li>{T("ฟีเจอร์ Pro ที่ทำงานในเครื่องทั้งหมด รวมถึงที่เพิ่มภายหลัง", "All on-device Pro features, including ones added later")}</li><li>{T("จ่ายครั้งเดียว ไม่ต้องต่ออายุ", "Pay once, no renewal")}</li></ul></div>
</div>
<p class="note">{T("ราคาอาจเปลี่ยนแปลงได้ ราคาที่ใช้จริงคือราคาที่แสดงใน App Store ก่อนยืนยันการซื้อ", "Prices may change. The price that applies is the one shown in the App Store before you confirm.")}</p>
</div></section>
</main>
'''

page = head(
    "EasyCutting แอพตัดต่อวิดีโอ iPhone", "EasyCutting video editor for iPhone",
    "แอพตัดต่อวิดีโอบน iPhone ที่ง่าย เร็ว และเป็นส่วนตัว ทำงานในเครื่องทั้งหมด",
    "A simple, fast and private video editor for iPhone. Everything runs on your device.", "index.html",
) + body + FOOT
pathlib.Path(__file__).resolve().parent.parent.joinpath("index.html").write_text(page, encoding="utf-8")
