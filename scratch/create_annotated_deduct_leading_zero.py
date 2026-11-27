# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

im1 = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795519539825_c95d104c.png")
im2 = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795519550637_ed9d1719.png")
img_exp = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795519419142_1f42bbcf.png")

# Crop the Deduct field row in im1 (shows '03.5')
crop1 = im1.crop((20, 610, 650, 700))

# Crop the Deduct field row in im2 (shows '0')
crop2 = im2.crop((20, 610, 650, 700))

# Crop the Deduct field row in Figma (shows clean blank input)
crop_exp = img_exp.crop((10, 360, 470, 430))

target_w = 460
h1 = int(crop1.height * (target_w / crop1.width))
crop1 = crop1.resize((target_w, h1), Image.Resampling.LANCZOS)

h2 = int(crop2.height * (target_w / crop2.width))
crop2 = crop2.resize((target_w, h2), Image.Resampling.LANCZOS)

h_exp = int(crop_exp.height * (target_w / crop_exp.width))
crop_exp = crop_exp.resize((target_w, h_exp), Image.Resampling.LANCZOS)

pad = 20
hdr_h = 75
canvas_w = target_w * 2 + pad * 3
panel_h = h1 + h2 + 25
canvas_h = pad + hdr_h + max(panel_h, h_exp) + 180 + pad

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
draw.text((pad + 15, pad + 10), "UI-DEFECT-91: Grace Period 'Deduct' Input Pre-populated '0' Fails to Clear on Input ('03.5')", fill=(16, 24, 40), font=font_title)
draw.text((pad + 15, pad + 38), "Live Portal sp.dev.zoolwork.com vs Approved Figma V2 Specification (V2_Scheduler & Policy - Node 500-53768)", fill=(71, 84, 103), font=font_sub)

y_cursor = pad + hdr_h

# Left: Actual Portal Panel (showing '0' initial and '03.5' after typing)
draw.rectangle([(pad, y_cursor), (pad + target_w, y_cursor + 24)], fill=(254, 243, 242))
draw.text((pad + 10, y_cursor + 4), "[ACTUAL PORTAL] Hardcoded '0' Appends Input -> '03.5'", fill=(180, 35, 24), font=font_sec)

canvas.paste(crop2, (pad, y_cursor + 28))
draw.rectangle([(pad + 65, y_cursor + 40), (pad + 175, y_cursor + 85)], outline=(220, 38, 38), width=2)
draw.text((pad + 185, y_cursor + 50), "Step 1: Opens with hardcoded value '0'", fill=(180, 35, 24), font=font_callout)

y_mid = y_cursor + 28 + h2 + 10
canvas.paste(crop1, (pad, y_mid))
draw.rectangle([(pad + 65, y_mid + 12), (pad + 175, y_mid + 57)], outline=(220, 38, 38), width=3)
draw.text((pad + 185, y_mid + 20), "Step 2: User types '3.5' -> Results in '03.5'!", fill=(180, 35, 24), font=font_callout)

# Right: Expected Figma Panel (showing clean blank input)
x_exp = pad * 2 + target_w
draw.rectangle([(x_exp, y_cursor), (x_exp + target_w, y_cursor + 24)], fill=(236, 253, 243))
draw.text((x_exp + 10, y_cursor + 4), "[EXPECTED FIGMA V2 SPEC] Clean Blank Input Field", fill=(2, 122, 72), font=font_sec)
canvas.paste(crop_exp, (x_exp, y_cursor + 28))
draw.rectangle([(x_exp + 65, y_cursor + 45), (x_exp + 180, y_cursor + 95)], outline=(2, 122, 72), width=3)
draw.text((x_exp + 190, y_cursor + 55), "Figma Spec: Field opens empty\nNo pre-populated zero!", fill=(2, 122, 72), font=font_callout)

# Summary Card
y_box = y_cursor + max(panel_h, h_exp) + 20
draw.rectangle([(pad, y_box), (canvas_w - pad, canvas_h - pad)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
draw.text((pad + 15, y_box + 10), "Defect Analysis & Form Input Usability Failure:", fill=(180, 35, 24), font=font_sec)

items = [
    "1. Value vs Placeholder Flaw: '0' is implemented as an active controlled input value (value={0}) instead of an empty input with an optional placeholder.",
    "2. Missing Focus Handler: Clicking or tabbing into the field does not select all text or clear the '0', placing the cursor after the zero.",
    "3. String Corruption ('03.5'): When entering numbers (e.g. '3.5' or '1'), the text appends after the zero, generating invalid leading-zero strings.",
    "4. API & Payroll Repercussions: Submitting '03.5' risks numerical parser crashes, regex rejections, and miscalculated leave deduction balances.",
    "5. Required Fix: Initialize field as empty string ('') per Figma V2, and add onFocus selection / leading-zero stripping sanitization."
]

y_txt = y_box + 35
for item in items:
    draw.text((pad + 20, y_txt), item, fill=(180, 35, 24), font=font_box)
    y_txt += 22

out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_grace_period_deduct_leading_zero.png"
canvas.save(out_path, quality=95)
print("Successfully generated annotated evidence at:", out_path)
