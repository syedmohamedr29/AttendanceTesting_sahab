# -*- coding: utf-8 -*-
import os
import shutil
from PIL import Image, ImageDraw, ImageFont

src_dir = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded"
out_dir = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated"
os.makedirs(out_dir, exist_ok=True)

user_img_path = os.path.join(src_dir, "media_1795081090303_ce486438.jpg")

try:
    font_title = ImageFont.truetype("arialbd.ttf", 14)
    font_bold = ImageFont.truetype("arialbd.ttf", 11)
    font_small = ImageFont.truetype("arial.ttf", 10)
except Exception:
    font_title = ImageFont.load_default()
    font_bold = ImageFont.load_default()
    font_small = ImageFont.load_default()

# -------------------------------------------------------------------------
# 1. ACTUAL DEFECT: 0.99 mutates to 0.98 & Negative Hours / 1h 60m bug
# -------------------------------------------------------------------------
im_act = Image.open(user_img_path).convert("RGB")
w_act, h_act = im_act.size
draw_act = ImageDraw.Draw(im_act)

# Header banner
draw_act.rectangle([0, 0, w_act, 28], fill="#DC2626")
draw_act.text((12, 6), "ACTUAL DEFECT: Decimal Truncation Loop ('0.99' -> '0.98'), '1h 60m' Overflow & Negative Hours", fill="#FFFFFF", font=font_title)

# Highlight master input box "0.99"
draw_act.rectangle([250, 65, 365, 125], outline="#EF4444", width=3)

# Callout for master vs rows
draw_act.rectangle([385, 65, 870, 125], fill="#FEE2E2", outline="#EF4444", width=2)
draw_act.text((393, 71), "ROUND-TRIP TRUNCATION: Master input is '0.99', but rows mutate to '0.98'!", fill="#B91C1C", font=font_bold)
draw_act.text((393, 89), "Math.floor(0.99 * 60) = 59m -> 59 / 60 = 0.9833 -> mutates user input to 0.98", fill="#7F1D1D", font=font_small)
draw_act.text((393, 105), "Also permits negative inputs ('-1.00' -> '-1h 00m') and displays '1h 60m' on 1.999", fill="#7F1D1D", font=font_small)

# Highlight cascaded rows with 0.98 and 0h 59m
draw_act.rectangle([325, 275, 450, 580], outline="#EF4444", width=2)
draw_act.rectangle([840, 275, 940, 580], outline="#EF4444", width=2)

out_act_path = os.path.join(out_dir, "annotated_actual_flexible_decimal_truncation_loop.png")
im_act.save(out_act_path)
print(f"[SUCCESS] Saved actual annotated image: {out_act_path}")

# -------------------------------------------------------------------------
# 2. EXPECTED MOCKUP: Accurate Conversion (0.99 -> 0h 59m without input mutation, 24.00 -> 24h 00m)
# -------------------------------------------------------------------------
im_exp = im_act.copy()
draw_exp = ImageDraw.Draw(im_exp)

# Header banner
draw_exp.rectangle([0, 0, w_act, 28], fill="#16A34A")
draw_exp.text((12, 6), "EXPECTED SPECIFICATION: Preserved Decimal Input, Proper Minute Rollover & Min Bounds", fill="#FFFFFF", font=font_title)

# Callout for expected rule
draw_exp.rectangle([385, 65, 870, 125], fill="#DCFCE7", outline="#22C55E", width=2)
draw_exp.text((393, 71), "EXPECTED: User input must NOT be mutated by two-way rounding loop", fill="#065F46", font=font_bold)
draw_exp.text((393, 89), "Rows retain user-typed '0.99'; 60m rolls over to next hour (1.999 -> 2h 00m, NOT 1h 60m)", fill="#047857", font=font_small)
draw_exp.text((393, 105), "Strict min=0.00 bounds block negative hours ('-1.00'); 24.00 correctly displays '24h 00m'", fill="#047857", font=font_small)

out_exp_path = os.path.join(out_dir, "annotated_expected_flexible_decimal_precision.png")
im_exp.save(out_exp_path)
print(f"[SUCCESS] Saved expected annotated image: {out_exp_path}")
