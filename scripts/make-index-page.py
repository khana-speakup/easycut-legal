#!/usr/bin/env python3
"""Builds index.html (the promo page). Run: python3 scripts/make-index-page.py"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import FOOT, head

T = lambda th, en: f'<span lang="th">{th}</span><span lang="en">{en}</span>'

# (screen file, Thai title, English title, Thai text, English text)
TOOLS = [
    ("captions", "คำบรรยายอัตโนมัติ", "Automatic captions", "ถอดเสียงพูดเป็นคำบรรยายใน iPhone ของคุณ ไม่ต้องอัปโหลดวิดีโอ", "Speech becomes captions right on your iPhone. Nothing is uploaded."),
    ("overlay", "ซ้อนภาพ", "Overlays", "วางวิดีโออีกคลิปทับบนคลิปหลัก แล้วขยับตามใจ", "Place a second clip on top of the first and move it around."),
    ("speed", "ปรับความเร็ว", "Speed", "ช้าถึง 0.25 เท่า เร็วถึง 4 เท่า โดยเสียงพูดไม่เพี้ยน", "From 0.25x slow motion to 4x, with voices kept at their own pitch."),
    ("filters", "ฟิลเตอร์", "Filters", "เปลี่ยนโทนสีของคลิปได้ในแตะเดียว", "Change the look of a clip with one tap."),
    ("sound", "เสียง", "Sound", "ปรับความดัง ลดเสียงรบกวน และทำให้เสียงพูดดังเท่ากัน", "Set the volume, reduce noise and even out voices."),
    ("templates", "เทมเพลต", "Templates", "เลือกสไตล์สำเร็จรูป แล้วแก้ต่อได้ทุกส่วน", "Start from a ready-made style and change anything after."),
]
MORE = [
    ("ตัดและแบ่งคลิป", "Trim and split"), ("รวมคลิป", "Merge clips"), ("ใส่ข้อความ", "Text"), ("ใส่เพลง", "Music"),
    ("เสียงพากย์", "Voiceover"), ("เล่นย้อน", "Reverse"), ("ภาพหยุด", "Freeze frame"), ("เปลี่ยนพื้นหลัง", "Background change"),
    ("ลดเสียงรบกวน", "Noise reduction"), ("Export ไม่มีลายน้ำ", "No watermark"),
]

img = lambda src, w, h, alt="", extra="": f'<img src="assets/{src}.webp" width="{w}" height="{h}" alt="{alt}"{extra}>'
screen = lambda name, extra="": img(f"screens/{name}", 640, 1387, "", extra)
clip = lambda name, extra="": img(f"clips/{name}", 523, 926, "", extra)

tool_rows = "".join(
    f'''<li class="tool{" on" if i == 0 else ""}"><button type="button" aria-expanded="{"true" if i == 0 else "false"}" aria-controls="tool-{key}">{T(a, b)}</button>
<div class="tool-text" id="tool-{key}"><p>{T(c, d)}</p></div><i class="tool-time" aria-hidden="true"></i></li>'''
    for i, (key, a, b, c, d) in enumerate(TOOLS))
tool_screens = "".join(screen(key, f' class="{"on" if i == 0 else ""}" loading="lazy"') for i, (key, *_) in enumerate(TOOLS))
more = "".join(f"<li>{T(a, b)}</li>" for a, b in MORE)

# Sound bars of the auto cut demo: heights in percent, "s" marks a silent stretch that gets cut out.
WAVE = [("", [38, 70, 92, 60, 84, 46]), ("s", [6, 5, 7, 5, 6]), ("", [52, 88, 66, 96, 58, 74, 40]), ("s", [5, 7, 5, 6]), ("", [44, 78, 90, 62, 50])]
wave = "".join(f'<span class="{kind}">' + "".join(f'<i style="height:{h}%"></i>' for h in hs) + "</span>" for kind, hs in WAVE)

body = f'''<main>
<div class="hero-band"><div class="wrap hero">
<div class="hero-copy">
<h1>{T("ตัดต่อวิดีโอบน iPhone ให้<em>ง่าย เร็ว และเป็นส่วนตัว</em>", "Video editing on iPhone that is <em>simple, fast and private</em>")}</h1>
<p class="lead">{T("EasyCutting ทำงานในเครื่องทั้งหมด ไม่มีบัญชี ไม่มีโฆษณา ไม่มีลายน้ำ และไม่ส่งวิดีโอของคุณออกไปไหน", "EasyCutting works entirely on your device. No account, no ads, no watermark, and your videos are never sent anywhere.")}</p>
<span class="badge">{T("เร็วๆ นี้บน App Store", "Coming soon to the App Store")}</span>
<p class="note">{T("ยังไม่เปิดให้ดาวน์โหลด", "Not available to download yet.")}</p>
</div>
<div class="stage" role="img" aria-label="EasyCutting">
<div class="fly f1"><div>{clip("coffee")}</div></div>
<div class="fly f2"><div>{clip("mountain")}</div></div>
<div class="phone">{screen("editor")}</div>
</div>
</div></div>

<div class="more"><div class="more-track"><ul>{more}</ul><ul aria-hidden="true">{more}</ul></div></div>
<div class="wrap"><button type="button" class="motion" aria-pressed="false"><span class="when-on">{T("หยุดภาพเคลื่อนไหว", "Pause motion")}</span><span class="when-off">{T("เล่นภาพเคลื่อนไหว", "Play motion")}</span></button></div>

<section id="features"><div class="wrap">
<h2 class="rv">{T("เครื่องมือครบ ในหน้าจอเดียว", "Every tool on one screen")}</h2>
<div class="tools">
<ol class="tool-list rv">{tool_rows}</ol>
<div class="phone tool-phone rv" aria-hidden="true">{tool_screens}</div>
</div>
</div></section>

<section id="auto"><div class="wrap">
<h2 class="rv">{T("ให้แอพช่วยตัดให้", "Let the app do the cutting")}</h2>
<div class="demos">
<div class="demo demo-wide rv"><div class="demo-art wave" aria-hidden="true">{wave}</div>
<h3>{T("ตัดอัตโนมัติ", "Auto cut")}</h3><p>{T("ตัดช่วงเงียบทิ้ง หรือตัดให้ลงจังหวะเพลง", "Removes the silences, or cuts to the beat of your music.")}</p></div>
<div class="demo rv"><div class="demo-art mix" aria-hidden="true">{clip("sunset", ' loading="lazy"')}{clip("coffee", ' loading="lazy"')}{clip("mountain", ' loading="lazy"')}</div>
<h3>{T("ผสมและตัดต่ออัตโนมัติ", "Auto mix & cut")} <span class="pro">PRO</span></h3><p>{T("เลือกคลิป แล้วแอพจัดเป็นวิดีโอสั้นให้", "Pick your clips and get a finished short video.")}</p></div>
<div class="demo rv"><div class="demo-art burns" aria-hidden="true">{clip("sunset", ' loading="lazy"')}</div>
<h3>{T("รูปนิ่งเป็นวิดีโอ", "Photos to video")} <span class="pro">PRO</span></h3><p>{T("รูปค่อยๆ ซูมและเลื่อนเหมือนวิดีโอ", "Photos zoom and pan slowly, like video.")}</p></div>
</div>
</div></section>

<section id="privacy-promise"><div class="wrap">
<h2 class="rv">{T("ข้อมูลของคุณอยู่ที่คุณ", "Your data stays with you")}</h2>
<div class="card rv"><p>{T("วิดีโอ รูป เสียง และโปรเจกต์อยู่ใน iPhone ของคุณเท่านั้น แอพไม่มีเซิร์ฟเวอร์ของเรา ไม่มีเครื่องมือติดตาม และไม่มีโฆษณาของบุคคลที่สาม", "Your videos, photos, audio and projects stay on your iPhone. The app has no server of ours, no tracking and no third-party ads.")} <a href="privacy.html">{T("อ่านนโยบายความเป็นส่วนตัว", "Read the Privacy Policy")}</a></p></div>
</div></section>

<section id="pricing"><div class="wrap">
<h2 class="rv">{T("ใช้ฟรี อัปเกรดเมื่อต้องการ", "Free to use, upgrade when you want")}</h2>
<div class="plans">
<div class="card plan rv"><h3>{T("ฟรี", "Free")}</h3><div class="price">0 ฿</div>
<ul><li>{T("ตัดต่อพื้นฐานและเครื่องมือส่วนใหญ่", "Core editing and most tools")}</li><li>{T("คำบรรยายและตัดอัตโนมัติ", "Captions and auto cut")}</li><li>{T("Export ไม่มีลายน้ำ", "Export with no watermark")}</li></ul></div>
<div class="card plan rv"><h3>Pro {T("รายเดือน", "monthly")}</h3><div class="price">49 ฿ <small>/ {T("เดือน", "month")}</small></div>
<ul><li>{T("ผสมและตัดต่ออัตโนมัติ", "Auto mix & cut")}</li><li>{T("รูปนิ่งเป็นวิดีโอ", "Photos to video")}</li><li>{T("ต่ออายุอัตโนมัติ ยกเลิกได้ทุกเมื่อ", "Renews automatically, cancel anytime")}</li></ul></div>
<div class="card plan rv"><h3>Pro {T("ซื้อขาด", "lifetime")}</h3><div class="price">199 ฿ <small>{T("ครั้งเดียว", "one time")}</small></div>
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
).replace("</head>", '<link rel="stylesheet" href="assets/home.css">\n<script>document.documentElement.classList.add("js")</script>\n</head>') + body + FOOT.replace("</body>", '<script src="assets/home.js"></script>\n</body>')
pathlib.Path(__file__).resolve().parent.parent.joinpath("index.html").write_text(page, encoding="utf-8")
