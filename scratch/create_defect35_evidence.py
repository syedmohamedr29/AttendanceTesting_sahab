# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

src_dir = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded"
out_dir = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated"
os.makedirs(out_dir, exist_ok=True)

img_per_week = os.path.join(src_dir, "media_1795083762640_3a08380e.png")
img_per_day = os.path.join(src_dir, "media_1795083778660_44b50e72.png")

try:
    font_title = ImageFont.truetype("arialbd.ttf", 14)
    font_bold = ImageFont.truetype("arialbd.ttf", 11)
    font_small = ImageFont.truetype("arial.ttf", 10)
except Exception:
    font_title = ImageFont.load_default()
    font_bold = ImageFont.load_default()
    font_small = ImageFont.load_default()

# -------------------------------------------------------------------------
# 1. ACTUAL DEFECT: 'Copy first day' missing in Per week mode
# -------------------------------------------------------------------------
im_act = Image.open(img_per_week).convert("RGB")
w_act, h_act = im_act.size
draw_act = ImageDraw.Draw(im_act)

# Header banner
draw_act.rectangle([0, 0, w_act, 28], fill="#DC2626")
draw_act.text((12, 6), "ACTUAL DEFECT: 'Copy first day to all working days' Missing When 'Per week' Mode is Selected", fill="#FFFFFF", font=font_title)

# Highlight missing area in header (around x=480..850, y=0..45)
draw_act.rectangle([480, 5, 850, 42], outline="#EF4444", width=3)
draw_act.rectangle([480, 45, 960, 95], fill="#FEE2E2", outline="#EF4444", width=2)
draw_act.text((488, 51), "DEFECT: 'Copy first day to all working days' completely disappears in 'Per week' mode!", fill="#B91C1C", font=font_bold)
draw_act.text((488, 69), "Users cannot bulk-copy recurrence rules (e.g. '1st & 3rd only') across other working days", fill="#7F1D1D", font=font_small)

# Highlight Per week toggle selected
draw_act.rectangle([130, 140, 235, 195], outline="#EF4444", width=2)

# Highlight Monday custom recurrence vs Tuesday Every Week
draw_act.rectangle([150, 335, 335, 390], outline="#EF4444", width=2)
draw_act.rectangle([150, 415, 330, 465], outline="#EF4444", width=2)

out_act_path = os.path.join(out_dir, "annotated_actual_flexible_per_week_missing_copy.png")
im_act.save(out_act_path)
print(f"[SUCCESS] Saved actual annotated image: {out_act_path}")

# -------------------------------------------------------------------------
# 2. EXPECTED: 'Copy first day' present in Per day mode (reference behavior)
# -------------------------------------------------------------------------
im_exp = Image.open(img_per_day).convert("RGB")
w_exp, h_exp = im_exp.size
draw_exp = ImageDraw.Draw(im_exp)

# Header banner
draw_exp.rectangle([0, 0, w_exp, 28], fill="#16A34A")
draw_exp.text((12, 6), "EXPECTED BEHAVIOR: 'Copy first day' Action Available to Replicate Recurrence in Both Modes", fill="#FFFFFF", font=font_title)

# Highlight the 'Copy first day to all working days' link in header
draw_exp.rectangle([530, 100, 725, 140], outline="#22C55E", width=3)
draw_exp.rectangle([530, 145, 990, 195], fill="#DCFCE7", outline="#22C55E", width=2)
draw_exp.text((538, 151), "EXPECTED: 'Copy first day to all working days' must be present in both 'Per day' AND 'Per week'", fill="#065F46", font=font_bold)
draw_exp.text((538, 169), "Allows 1-click replication of recurrence schedules; prevents header layout shift and manual row edits", fill="#047857", font=font_small)

out_exp_path = os.path.join(out_dir, "annotated_expected_flexible_copy_first_day_present.png")
im_exp.save(out_exp_path)
print(f"[SUCCESS] Saved expected annotated image: {out_exp_path}")
