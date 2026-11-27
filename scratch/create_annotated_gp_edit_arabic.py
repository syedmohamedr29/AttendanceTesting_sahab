# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

src_path = "C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795520510393_a23a6fea.jpg"
dst_path = "UI Defects/screenshots/annotated/annotated_grace_period_edit_arabic_not_prepopulated.png"

img = Image.open(src_path).convert("RGB")
w, h = img.size

banner_h = 65
footer_h = 160
canvas = Image.new("RGB", (w, h + banner_h + footer_h), (255, 255, 255))
canvas.paste(img, (0, banner_h))

draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 19)
    font_bold = ImageFont.truetype("arialbd.ttf", 13)
    font_reg = ImageFont.truetype("arial.ttf", 12)
except Exception:
    font_title = font_bold = font_reg = ImageFont.load_default()

# Top Banner
draw.rectangle([(0, 0), (w, banner_h)], fill=(217, 45, 32))
draw.text((20, 12), "UI-DEFECT-95: Grace Period Edit Flow Fails to Pre-populate Arabic Name ('name.ar')", fill=(255, 255, 255), font=font_title)
draw.text((20, 38), "Live Portal sp.dev.zoolwork.com (Edit Grace Period Policy Modal) vs Active Network Payload State", fill=(254, 228, 226), font=font_reg)

# Visual Callouts
# 1. Arabic Input Field in modal: located at x: 235-355, y: 170-200 (with banner_h offset)
draw.rectangle([(235, 170 + banner_h), (355, 200 + banner_h)], outline=(220, 38, 38), width=3)
draw.rectangle([(40, 115 + banner_h), (370, 160 + banner_h)], fill=(254, 243, 242), outline=(217, 45, 32), width=1)
draw.text((50, 120 + banner_h), "DEFECT: Arabic Field Completely Blank", fill=(180, 35, 24), font=font_bold)
draw.text((50, 138 + banner_h), "Fails to pre-populate 'name.ar' from loaded policy", fill=(52, 64, 84), font=font_reg)
draw.line([(280, 160 + banner_h), (280, 170 + banner_h)], fill=(217, 45, 32), width=2)

# 2. Network Payload on the right: x: 670-990, y: 245-285
draw.rectangle([(670, 245 + banner_h), (990, 290 + banner_h)], outline=(18, 183, 106), width=3)
draw.rectangle([(670, 195 + banner_h), (990, 240 + banner_h)], fill=(236, 253, 243), outline=(18, 183, 106), width=1)
draw.text((680, 200 + banner_h), "PAYLOAD DATA: 'name.ar' IS PRESENT", fill=(2, 122, 72), font=font_bold)
draw.text((680, 218 + banner_h), 'API State: "ar": "إنشاء سياسة فترة السماح"', fill=(52, 64, 84), font=font_reg)

# Connecting arrow from payload to empty input
draw.line([(670, 265 + banner_h), (360, 185 + banner_h)], fill=(217, 45, 32), width=2)

# Footer Summary Box
y_ftr = h + banner_h + 10
draw.rectangle([(15, y_ftr), (w - 15, y_ftr + footer_h - 20)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
draw.text((30, y_ftr + 10), "Audit Findings & Critical Data Loss Risk:", fill=(180, 35, 24), font=font_bold)
draw.text((35, y_ftr + 32), "1. Form Binding Failure: When opening the 'Edit Grace Period Policy' modal, the frontend form initialization only binds 'name.en' to the English input field, completely failing to bind 'name.ar' to the Arabic input.", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 52), "2. Database Disconnect: DevTools Network inspection proves that 'name.ar' ('إنشاء سياسة فترة السماح') is successfully retrieved from the backend API, confirming this is an isolated frontend form-binding defect.", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 72), "3. Silent Data Loss Hazard: If an administrator edits any other policy parameter (e.g. deviation minutes or deduction days) and clicks 'Save Changes', the empty Arabic field submits an empty/null string, silently destroying the stored Arabic name in MongoDB.", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 92), "4. Remediation: Initialize the Arabic input state with 'policy.name?.ar || \"\"' and ensure full two-way data binding during modal lifecycle mount.", fill=(180, 35, 24), font=font_reg)

canvas.save(dst_path, quality=95)
print(f"[CREATED] {dst_path} ({w}x{h+banner_h+footer_h})")
