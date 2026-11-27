# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

src_path = "C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795520276491_3f128398.png"
dst_path = "UI Defects/screenshots/annotated/annotated_grace_period_unlocalized_arabic.png"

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
draw.text((20, 12), "UI-DEFECT-94: Grace Period Table Headers, Columns, Units & Toasts Unlocalized in Arabic Mode", fill=(255, 255, 255), font=font_title)
draw.text((20, 38), "Live Portal sp.dev.zoolwork.com (Arabic Mode) vs Approved Figma V2 Design Specifications (Node 500-53768)", fill=(254, 228, 226), font=font_reg)

# Visual Callouts on the image
# 1. Table Card Header: 'Grace period Policy list' located at x: 800-990, y: 260-290 (with banner_h offset)
draw.rectangle([(810, 260 + banner_h), (990, 295 + banner_h)], outline=(220, 38, 38), width=3)
draw.rectangle([(640, 215 + banner_h), (990, 255 + banner_h)], fill=(254, 243, 242), outline=(217, 45, 32), width=1)
draw.text((650, 220 + banner_h), "DEFECT: Card Header Unlocalized", fill=(180, 35, 24), font=font_bold)
draw.text((650, 237 + banner_h), "Displays English 'Grace period Policy list'", fill=(52, 64, 84), font=font_reg)

# 2. Table Column Headers: x: 120-900, y: 330-365
draw.rectangle([(120, 330 + banner_h), (900, 365 + banner_h)], outline=(220, 38, 38), width=3)
draw.rectangle([(250, 375 + banner_h), (750, 415 + banner_h)], fill=(254, 243, 242), outline=(217, 45, 32), width=1)
draw.text((260, 380 + banner_h), "DEFECT: 4 Out of 5 Column Headers Unlocalized", fill=(180, 35, 24), font=font_bold)
draw.text((260, 397 + banner_h), "English: 'Late Check-in allowed', 'Early Check-out allowed', 'Deviations...', etc.", fill=(52, 64, 84), font=font_reg)

# 3. Units & Data formatting: x: 250-860, y: 390-480
draw.rectangle([(250, 425 + banner_h), (350, 480 + banner_h)], outline=(220, 38, 38), width=2)
draw.rectangle([(630, 425 + banner_h), (860, 480 + banner_h)], outline=(220, 38, 38), width=2)

# Footer Summary Box
y_ftr = h + banner_h + 10
draw.rectangle([(15, y_ftr), (w - 15, y_ftr + footer_h - 20)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
draw.text((30, y_ftr + 10), "Audit Findings & Localization Failures in Arabic Mode:", fill=(180, 35, 24), font=font_bold)
draw.text((35, y_ftr + 32), "1. Table Card Header: 'Grace period Policy list' renders in raw English instead of Arabic ('قائمة سياسة فترة السماح').", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 52), "2. Table Column Headers: 4 column headers remain in raw English ('Late Check-in allowed', 'Early Check-out allowed', 'Deviations applicable', 'Deduct days - leave balance from'). Only 'الاسم' is localized.", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 72), "3. Units & RTL Syntax: Badges display raw English 'mins 30' and 'days 0' with flipped RTL word order instead of localized Arabic ('30 دقيقة', '0 يوم').", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 92), "4. Toaster Feedback Messages: All action toasts (Create, Edit, Delete) trigger in English ('Success', 'Grace period policy created') with zero Arabic translation ('تم إنشاء سياسة فترة السماح بنجاح', etc.).", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 112), "5. Delete Modal: The confirmation popup and destructive CTA trigger with unlocalized English copy in Arabic RTL mode.", fill=(180, 35, 24), font=font_reg)

canvas.save(dst_path, quality=95)
print(f"[CREATED] {dst_path} ({w}x{h+banner_h+footer_h})")
