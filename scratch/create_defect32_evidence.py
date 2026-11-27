# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

src_dir = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded"
out_dir = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated"
os.makedirs(out_dir, exist_ok=True)

img1_path = os.path.join(src_dir, "media_1795080378529_51c523c0.png")
img2_path = os.path.join(src_dir, "media_1795080394867_220d6e02.png")
img3_path = os.path.join(src_dir, "media_1795080409162_5c6daca7.png")
img4_path = os.path.join(src_dir, "media_1795080421134_f872b1ff.png")

try:
    font_title = ImageFont.truetype("arialbd.ttf", 14)
    font_bold = ImageFont.truetype("arialbd.ttf", 11)
    font_small = ImageFont.truetype("arial.ttf", 10)
except Exception:
    font_title = ImageFont.load_default()
    font_bold = ImageFont.load_default()
    font_small = ImageFont.load_default()

# -------------------------------------------------------------------------
# 1. ACTUAL DEFECT: Backspace coerces empty input to 0 (img3)
# -------------------------------------------------------------------------
im_act = Image.open(img3_path).convert("RGB")
w_act, h_act = im_act.size
draw_act = ImageDraw.Draw(im_act)

# Header banner
draw_act.rectangle([0, 0, w_act, 28], fill="#DC2626")
draw_act.text((12, 6), "ACTUAL DEFECT: Backspace on Flexible Hours Input Snaps Back to '0' Instead of Placeholder", fill="#FFFFFF", font=font_title)

# Highlight the input box in row 1 (Mon)
# Bounding box for input in img3 (around x=340..460, y=150..225)
input_box_act = [340, 153, 465, 226]
draw_act.rectangle(input_box_act, outline="#EF4444", width=3)

# Callout banner above/below
tx1, ty1, tx2, ty2 = 340, 95, 820, 145
draw_act.rectangle([tx1, ty1, tx2, ty2], fill="#FEE2E2", outline="#EF4444", width=2)
draw_act.text((tx1 + 8, ty1 + 6), "BUG: User pressed Backspace to delete '6', but input immediately snapped to '0'", fill="#B91C1C", font=font_bold)
draw_act.text((tx1 + 8, ty1 + 24), "Angular model prematurely coerces '' to 0; cursor locked as '0|', suppressing placeholder 'hours'", fill="#7F1D1D", font=font_small)

out_act_path = os.path.join(out_dir, "annotated_actual_flexible_backspace_coerces_zero.png")
im_act.save(out_act_path)
print(f"[SUCCESS] Saved actual annotated image: {out_act_path}")

# -------------------------------------------------------------------------
# 2. EXPECTED STATE: Placeholder 'hours' displayed when cleared (img4)
# -------------------------------------------------------------------------
im_exp = Image.open(img4_path).convert("RGB")
w_exp, h_exp = im_exp.size
draw_exp = ImageDraw.Draw(im_exp)

# Header banner
draw_exp.rectangle([0, 0, w_exp, 28], fill="#16A34A")
draw_exp.text((12, 6), "EXPECTED BEHAVIOR: Input Shows Placeholder 'hours' When Cleared (No Premature '0' Coercion)", fill="#FFFFFF", font=font_title)

# Highlight the input box in img4 showing 'hours' placeholder
input_box_exp = [365, 85, 495, 168]
draw_exp.rectangle(input_box_exp, outline="#22C55E", width=3)

# Callout banner
tx1, ty1, tx2, ty2 = 365, 175, 845, 225
draw_exp.rectangle([tx1, ty1, tx2, ty2], fill="#DCFCE7", outline="#22C55E", width=2)
draw_exp.text((tx1 + 8, ty1 + 6), "EXPECTED: Field allows empty value ('') and displays HTML placeholder 'hours'", fill="#065F46", font=font_bold)
draw_exp.text((tx1 + 8, ty1 + 24), "User can freely type multi-digit numbers without leading zeroes; 0 fallback only occurs on blur", fill="#047857", font=font_small)

out_exp_path = os.path.join(out_dir, "annotated_expected_flexible_placeholder_hours.png")
im_exp.save(out_exp_path)
print(f"[SUCCESS] Saved expected annotated image: {out_exp_path}")

# -------------------------------------------------------------------------
# 3. 4-STEP REPRODUCTION COMPOSITE
# -------------------------------------------------------------------------
im1 = Image.open(img1_path).convert("RGB")
im2 = Image.open(img2_path).convert("RGB")
im3 = Image.open(img3_path).convert("RGB")
im4 = Image.open(img4_path).convert("RGB")

# Crop the relevant row from each image
# Let's crop y: 130 to 250 in each image (or appropriate height)
crop1 = im1.crop((0, 130, 1024, 250))
crop2 = im2.crop((0, 120, 1024, 240))
crop3 = im3.crop((0, 130, 1024, 250))
crop4 = im4.crop((0, 60, 1024, 180))

comp_w = 1024
comp_h = 32 + (120 * 4) + (24 * 4)
composite = Image.new("RGB", (comp_w, comp_h), "#F8FAFC")
draw_comp = ImageDraw.Draw(composite)

draw_comp.rectangle([0, 0, comp_w, 32], fill="#1E293B")
draw_comp.text((12, 7), "UI-DEFECT-32: 4-STEP REPRODUCTION LIFECYCLE (FLEXIBLE HOURS INPUT COERCION)", fill="#FFFFFF", font=font_title)

steps = [
    ("Step 1: Toggle Monday ON -> Input defaults to '0' (0h 00m duration)", crop1, "#E2E8F0"),
    ("Step 2: User types '6' -> Row duration updates to 6h 00m", crop2, "#E2E8F0"),
    ("Step 3 [BUG]: User presses Backspace to clear '6' -> System forcibly snaps back to '0' (cursor '0|')", crop3, "#FEE2E2"),
    ("Step 4 [EXPECTED]: Field should remain empty and reveal placeholder 'hours'", crop4, "#DCFCE7")
]

cur_y = 36
for title, crop_img, banner_bg in steps:
    draw_comp.rectangle([0, cur_y, comp_w, cur_y + 24], fill=banner_bg)
    draw_comp.text((12, cur_y + 4), title, fill="#0F172A" if banner_bg == "#E2E8F0" else ("#B91C1C" if banner_bg == "#FEE2E2" else "#065F46"), font=font_bold)
    cur_y += 24
    composite.paste(crop_img, (0, cur_y))
    cur_y += 120

out_comp_path = os.path.join(out_dir, "annotated_actual_flexible_backspace_4step_reproduction.png")
composite.save(out_comp_path)
print(f"[SUCCESS] Saved reproduction composite: {out_comp_path}")
