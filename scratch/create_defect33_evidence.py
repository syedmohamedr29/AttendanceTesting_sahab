# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

src_dir = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded"
out_dir = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated"
os.makedirs(out_dir, exist_ok=True)

img_path = os.path.join(src_dir, "media_1795080895360_4c3cb25e.jpg")

try:
    font_title = ImageFont.truetype("arialbd.ttf", 14)
    font_bold = ImageFont.truetype("arialbd.ttf", 11)
    font_small = ImageFont.truetype("arial.ttf", 10)
except Exception:
    font_title = ImageFont.load_default()
    font_bold = ImageFont.load_default()
    font_small = ImageFont.load_default()

# -------------------------------------------------------------------------
# 1. ACTUAL DEFECT: 106 hours per day & 742 hours weekly (no bounds validation)
# -------------------------------------------------------------------------
im_act = Image.open(img_path).convert("RGB")
w_act, h_act = im_act.size
draw_act = ImageDraw.Draw(im_act)

# Header banner
draw_act.rectangle([0, 0, w_act, 28], fill="#DC2626")
draw_act.text((12, 6), "ACTUAL DEFECT: Missing Range & Format Validation on Flexible Hours (Accepts 106h/day -> 742h/week)", fill="#FFFFFF", font=font_title)

# Highlight master input box "106"
# (Around x=280..400, y=90..155)
draw_act.rectangle([285, 95, 400, 155], outline="#EF4444", width=3)
# Callout for master input
draw_act.rectangle([415, 95, 870, 155], fill="#FEE2E2", outline="#EF4444", width=2)
draw_act.text((423, 101), "DEFECT: Master input accepted '106' hours (Day has only 24 hours!)", fill="#B91C1C", font=font_bold)
draw_act.text((423, 119), "Fails Rule: Must allow at most 2 digits before decimal, max 2 decimals (e.g. 23.99)", fill="#7F1D1D", font=font_small)
draw_act.text((423, 135), "Missing validation: min=0.01, max=23.99; pattern=/^(?:[0-9]|[1-9][0-9])(?:\.[0-9]{1,2})?$/", fill="#7F1D1D", font=font_small)

# Highlight cascaded rows (Mon..Sun with 106h)
draw_act.rectangle([355, 310, 475, 620], outline="#EF4444", width=2)
draw_act.rectangle([850, 310, 950, 620], outline="#EF4444", width=2)

# Highlight footer "742 Hrs 0 Mins"
draw_act.rectangle([55, 645, 235, 675], outline="#EF4444", width=3)
draw_act.rectangle([245, 640, 780, 675], fill="#FEE2E2", outline="#EF4444", width=2)
draw_act.text((253, 646), "IMPOSSIBLE DURATION: '742 Hrs 0 Mins' in a 168-hour week (+441% over maximum!)", fill="#B91C1C", font=font_bold)
draw_act.text((253, 660), "Calculation engine accepts physically impossible durations without error or blocking", fill="#7F1D1D", font=font_small)

out_act_path = os.path.join(out_dir, "annotated_actual_flexible_106h_unbounded_validation.png")
im_act.save(out_act_path)
print(f"[SUCCESS] Saved actual annotated image: {out_act_path}")

# -------------------------------------------------------------------------
# 2. EXPECTED MOCKUP: 2-digit decimal validation (max 23.99)
# -------------------------------------------------------------------------
im_exp = im_act.copy()
draw_exp = ImageDraw.Draw(im_exp)

# Header banner
draw_exp.rectangle([0, 0, w_act, 28], fill="#16A34A")
draw_exp.text((12, 6), "EXPECTED SPECIFICATION: Strict Range (Max 23.99h/day) & 2-Digit Decimal Validation", fill="#FFFFFF", font=font_title)

# Cover the 106 in master input with 23.99
draw_exp.rectangle([290, 100, 365, 150], fill="#FFFFFF")
draw_exp.text((298, 116), "23.99", fill="#0F172A", font=font_bold)

# Callout for expected rule
draw_exp.rectangle([415, 95, 870, 155], fill="#DCFCE7", outline="#22C55E", width=2)
draw_exp.text((423, 101), "EXPECTED: Bounded 2-digit format with up to 2 decimal places (e.g. 23.99)", fill="#065F46", font=font_bold)
draw_exp.text((423, 119), "Enforce min=0.01, max=23.99. Block 3-digit inputs (e.g. 106) with inline validation", fill="#047857", font=font_small)
draw_exp.text((423, 135), "Weekly total duration must never exceed 168 physical hours (7 days x 24h)", fill="#047857", font=font_small)

# Cover footer with valid calculation (e.g. 167.93 Hrs)
draw_exp.rectangle([55, 645, 235, 675], fill="#FFFFFF")
draw_exp.text((58, 652), "Total Duration: 167 Hrs 56 Mins", fill="#0F172A", font=font_bold)

draw_exp.rectangle([245, 640, 780, 675], fill="#DCFCE7", outline="#22C55E", width=2)
draw_exp.text((253, 646), "VALIDATED DURATION: Weekly hours capped within 168 physical hours", fill="#065F46", font=font_bold)
draw_exp.text((253, 660), "Accurate duration calculations strictly adhere to 24-hour daily limits", fill="#047857", font=font_small)

out_exp_path = os.path.join(out_dir, "annotated_expected_flexible_23_99_validation.png")
im_exp.save(out_exp_path)
print(f"[SUCCESS] Saved expected annotated image: {out_exp_path}")
