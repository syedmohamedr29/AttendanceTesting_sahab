# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

img_act = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795518103147_8a6a8803.jpg")
img_exp = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795518119162_dcb1d3cd.png")

# In img_act (1024, 640): crop top section with toast (y: 30 to 220, x: 15 to 1010)
crop_act = img_act.crop((15, 30, 1010, 220))

# In img_exp (1024, 623): crop top section with toast (y: 20 to 210, x: 0 to 995)
crop_exp = img_exp.crop((0, 20, 995, 210))

target_w = 980
h_act = int(crop_act.height * (target_w / crop_act.width))
crop_act = crop_act.resize((target_w, h_act), Image.Resampling.LANCZOS)

h_exp = int(crop_exp.height * (target_w / crop_exp.width))
crop_exp = crop_exp.resize((target_w, h_exp), Image.Resampling.LANCZOS)

pad = 20
hdr_h = 70
canvas_w = target_w + 2 * pad
canvas_h = pad + hdr_h + h_act + 40 + h_exp + pad

canvas = Image.new("RGB", (canvas_w, canvas_h), (255, 255, 255))
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_sub = ImageFont.truetype("arial.ttf", 13)
    font_sec = ImageFont.truetype("arialbd.ttf", 15)
    font_callout = ImageFont.truetype("arialbd.ttf", 12)
except:
    font_title = font_sub = font_sec = font_callout = ImageFont.load_default()

# Header banner
draw.rectangle([(pad, pad), (canvas_w - pad, pad + hdr_h - 10)], fill=(245, 247, 250), outline=(208, 213, 221), width=1)
draw.text((pad + 15, pad + 10), "UI-DEFECT-84: Attendance Policy Edit Flow - Toast Copy & Lifecycle Action Discrepancy", fill=(16, 24, 40), font=font_title)
draw.text((pad + 15, pad + 38), "Live Portal sp.dev.zoolwork.com vs Approved Figma V2 Specification (V2_Scheduler & Policy - Node 500-53768)", fill=(71, 84, 103), font=font_sub)

y_cursor = pad + hdr_h

# 1. Actual section
draw.rectangle([(pad, y_cursor), (canvas_w - pad, y_cursor + 26)], fill=(254, 243, 242))
draw.text((pad + 10, y_cursor + 5), '[ACTUAL LIVE UI ON EDIT] Incorrect Action Copy "Break policy created" | Generic Title "Success" | Exclamation Icon (!)', fill=(180, 35, 24), font=font_sec)
y_cursor += 30

canvas.paste(crop_act, (pad, y_cursor))

# Highlight actual toast in crop_act (top right area: x: 710 to 970, y: 50 to 140)
draw.rectangle([(pad + 705, y_cursor + 50), (pad + 975, y_cursor + 140)], outline=(220, 38, 38), width=3)
draw.rectangle([(pad + 380, y_cursor + 55), (pad + 695, y_cursor + 135)], fill=(255, 235, 235), outline=(220, 38, 38), width=1)
draw.text((pad + 385, y_cursor + 60), 'DEFECTS ON POLICY EDIT:\n1. Body says "Break policy created" (Wrong action!)\n2. Title is generic "Success"\n3. Icon is alert exclamation mark (!)', fill=(180, 35, 24), font=font_callout)

y_cursor += h_act + 15

# 2. Expected section
draw.rectangle([(pad, y_cursor), (canvas_w - pad, y_cursor + 26)], fill=(236, 253, 243))
draw.text((pad + 10, y_cursor + 5), '[EXPECTED FIGMA V2 SPEC ON EDIT] Title "Break Edited Successfully" | Dynamic "{policy_name} edited successfully" | (v)', fill=(2, 122, 72), font=font_sec)
y_cursor += 30

canvas.paste(crop_exp, (pad, y_cursor))

# Highlight expected toast in crop_exp (top right area: x: 670 to 935, y: 30 to 120)
draw.rectangle([(pad + 665, y_cursor + 30), (pad + 935, y_cursor + 120)], outline=(2, 122, 72), width=3)
draw.rectangle([(pad + 320, y_cursor + 35), (pad + 655, y_cursor + 115)], fill=(236, 253, 243), outline=(2, 122, 72), width=1)
draw.text((pad + 325, y_cursor + 40), 'APPROVED FIGMA V2 SPECIFICATION:\n1. Title: "Break Edited Successfully"\n2. Body: "Production break edited successfully"\n3. Leading Icon: Circular green checkmark', fill=(2, 122, 72), font=font_callout)

out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_policy_edit_toast.png"
canvas.save(out_path, quality=95)
print("Successfully generated annotated evidence at:", out_path)
