# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

img = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795518029344_01b18e52.png")

# In this screenshot (1024, 665):
# Crop from y: 150 to y: 500, x: 15 to 1000
crop_main = img.crop((15, 150, 1005, 500))

pad = 20
hdr_h = 75
target_w = 990
h_main = int(crop_main.height * (target_w / crop_main.width))
crop_main = crop_main.resize((target_w, h_main), Image.Resampling.LANCZOS)

canvas_w = target_w + 2 * pad
canvas_h = pad + hdr_h + h_main + 170 + pad

canvas = Image.new("RGB", (canvas_w, canvas_h), (255, 255, 255))
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_sub = ImageFont.truetype("arial.ttf", 13)
    font_sec = ImageFont.truetype("arialbd.ttf", 15)
    font_callout = ImageFont.truetype("arialbd.ttf", 12)
    font_box = ImageFont.truetype("arialbd.ttf", 11)
except:
    font_title = font_sub = font_sec = font_callout = font_box = ImageFont.load_default()

# Header banner
draw.rectangle([(pad, pad), (canvas_w - pad, pad + hdr_h - 10)], fill=(245, 247, 250), outline=(208, 213, 221), width=1)
draw.text((pad + 15, pad + 10), "UI-DEFECT-83: Break Policy Landing Page Unlocalized in Arabic Mode", fill=(16, 24, 40), font=font_title)
draw.text((pad + 15, pad + 38), "Live Portal sp.dev.zoolwork.com/attendance/Configuration/policy (Break tab in Arabic RTL)", fill=(71, 84, 103), font=font_sub)

y_cursor = pad + hdr_h
canvas.paste(crop_main, (pad, y_cursor))

# Coordinates in crop_main:
# 1. 'Create Policy' button: x: 30 to 130, y: 75 to 115 in crop
btn_x1, btn_y1, btn_x2, btn_y2 = pad + 15, y_cursor + 70, pad + 120, y_cursor + 115
draw.rectangle([(btn_x1, btn_y1), (btn_x2, btn_y2)], outline=(220, 38, 38), width=3)

# 2. 'Break Policy List' title: x: 860 to 980, y: 75 to 110
title_x1, title_y1, title_x2, title_y2 = pad + 855, y_cursor + 70, pad + 980, y_cursor + 110
draw.rectangle([(title_x1, title_y1), (title_x2, title_y2)], outline=(220, 38, 38), width=3)

# 3. 'Total Durations' column header: x: 170 to 260, y: 130 to 155
hdr_td_x1, hdr_td_y1, hdr_td_x2, hdr_td_y2 = pad + 165, y_cursor + 128, pad + 265, y_cursor + 155
draw.rectangle([(hdr_td_x1, hdr_td_y1), (hdr_td_x2, hdr_td_y2)], outline=(220, 38, 38), width=3)

# 4. 'Break Rules' column header: x: 745 to 830, y: 130 to 155
hdr_br_x1, hdr_br_y1, hdr_br_x2, hdr_br_y2 = pad + 740, y_cursor + 128, pad + 830, y_cursor + 155
draw.rectangle([(hdr_br_x1, hdr_br_y1), (hdr_br_x2, hdr_br_y2)], outline=(220, 38, 38), width=3)

# 5. Cell values 'Mins 45' & 'Mins 60': x: 205 to 265, y: 165 to 250
cell_m_x1, cell_m_y1, cell_m_x2, cell_m_y2 = pad + 205, y_cursor + 165, pad + 265, y_cursor + 250
draw.rectangle([(cell_m_x1, cell_m_y1), (cell_m_x2, cell_m_y2)], outline=(220, 38, 38), width=3)

# 6. Badge durations '15 Mins': x: 470 to 820, y: 165 to 200
badge_x1, badge_y1, badge_x2, badge_y2 = pad + 470, y_cursor + 165, pad + 825, y_cursor + 200
draw.rectangle([(badge_x1, badge_y1), (badge_x2, badge_y2)], outline=(220, 38, 38), width=3)

# Legend / Breakdown section below
y_sec = y_cursor + h_main + 15
draw.rectangle([(pad, y_sec), (canvas_w - pad, canvas_h - pad)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
draw.text((pad + 15, y_sec + 10), "Arabic Localization Audit Failures Identified on Break Policy Landing Page:", fill=(180, 35, 24), font=font_sec)

items = [
    '1. Primary Action CTA Button: Displays English "Create Policy" instead of Arabic "Insha\'a Syasah" (Create Policy)',
    '2. Table Card Header Title: Displays English "Break Policy List" instead of Arabic "Qa\'imat Syasat Al-Istirahah"',
    '3. Table Column Headers: "Break Rules" and "Total Durations" remain hardcoded in English instead of Arabic translations',
    '4. Duration Cells Formatting: Shows English string "Mins 45" / "Mins 60" with inverted RTL ordering instead of Arabic "45 Daqiqah"',
    '5. Break Rules Badge Units: Pills retain English word "Mins" inside Arabic badge (e.g. "(madfou\'ah) policy: 15 Mins") instead of Arabic units'
]

y_txt = y_sec + 35
for item in items:
    draw.text((pad + 20, y_txt), "- " + item, fill=(180, 35, 24), font=font_box)
    y_txt += 22

out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_break_landing_page_unlocalized_arabic.png"
canvas.save(out_path, quality=95)
print("Successfully generated annotated evidence at:", out_path)
