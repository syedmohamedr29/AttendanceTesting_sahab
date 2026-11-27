# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

img_per_day_path = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795086812630_5152f492.png'
img_per_week_path = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795086827370_965179d5.png'
out_dir = 'D:/Code/Attendance Testing/UI Defects/screenshots/annotated'
os.makedirs(out_dir, exist_ok=True)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_bold = ImageFont.truetype("arialbd.ttf", 16)
    font_sub = ImageFont.truetype("arial.ttf", 14)
    font_code = ImageFont.truetype("consola.ttf", 13)
except:
    font_title = ImageFont.load_default()
    font_bold = ImageFont.load_default()
    font_sub = ImageFont.load_default()
    font_code = ImageFont.load_default()

# --- 1. ACTUAL COMPOSITE (PER DAY -3 & PER WEEK -1) ---
im_day = Image.open(img_per_day_path).convert("RGBA")
im_week = Image.open(img_per_week_path).convert("RGBA")

# Let's crop the relevant area from im_week (the header + input)
w_w, h_w = im_week.size
# Crop around the hours per week input
crop_week = im_week.crop((20, 20, int(w_w * 0.95), int(h_w * 0.90)))

# Resize im_day to standard 1200 width
scale = 1200 / im_day.width
im_day_scaled = im_day.resize((1200, int(im_day.height * scale)), Image.Resampling.LANCZOS)
w, h = im_day_scaled.size

# Create a composite canvas
canvas_h = h + 240
canvas = Image.new("RGBA", (w, canvas_h), (255, 255, 255, 255))
canvas.paste(im_day_scaled, (0, 0))

# Paste week crop thumbnail in bottom right area
crop_week_scaled = crop_week.resize((520, int(crop_week.height * (520 / crop_week.width))), Image.Resampling.LANCZOS)
cw_w, cw_h = crop_week_scaled.size
canvas.paste(crop_week_scaled, (w - cw_w - 40, h - 280))

draw = ImageDraw.Draw(canvas)

# Red highlight around Per day -3
draw.rectangle([(420, 280), (600, 375)], outline=(220, 38, 38, 255), width=4)
draw.rectangle([(420, 250), (740, 280)], fill=(220, 38, 38, 255))
draw.text((425, 255), "BUG 1: 'Hours per day' decrements to -3", fill=(255, 255, 255, 255), font=font_bold)

# Red highlight around Per week -1
draw.rectangle([(w - cw_w - 40, h - 280), (w - 40, h - 280 + cw_h)], outline=(220, 38, 38, 255), width=3)
draw.rectangle([(w - cw_w - 40, h - 310), (w - cw_w + 320, h - 280)], fill=(220, 38, 38, 255))
draw.text((w - cw_w - 35, h - 305), "BUG 2: 'Hours per week' decrements to -1", fill=(255, 255, 255, 255), font=font_bold)

# Bottom explanation banner
banner = Image.new("RGBA", (w, 140), (15, 23, 42, 245))
b_draw = ImageDraw.Draw(banner)
b_draw.rectangle([(0, 0), (w, 4)], fill=(220, 38, 38, 255))
b_draw.text((25, 12), "CRITICAL INPUT STEPPER DEFECT: DOWN ARROW (v) DECREMENTS INTO NEGATIVE HOURS (-1, -2, -3)", fill=(248, 113, 113, 255), font=font_title)
b_draw.text((25, 42), "• Missing 'min' Attribute: Both 'Hours per day' and 'Hours per week' stepper controls lack min='0' (or min='0.00').", fill=(226, 232, 240, 255), font=font_sub)
b_draw.text((25, 64), "• Clicking Down Arrow (v) from 0 decrements directly into negative integers (-1, -2, -3), producing invalid negative durations.", fill=(254, 202, 202, 255), font=font_code)
b_draw.text((25, 86), "• Missing 'max' Attribute: Stepper up arrow (^) also lacks upper boundary enforcement (permits > 23.99 daily / > 168 weekly).", fill=(226, 232, 240, 255), font=font_code)
b_draw.text((25, 108), "• Required Fix: Enforce [min]='0' and [max]='23.99' on daily, and [min]='0' and [max]='168' on weekly; disable down arrow at 0.", fill=(134, 239, 172, 255), font=font_code)

canvas.paste(banner, (0, canvas_h - 140), banner)

act_path = os.path.join(out_dir, "annotated_actual_flexible_stepper_negative_values.png")
canvas.convert("RGB").save(act_path, quality=95)
print(f"Saved: {act_path}")


# --- 2. EXPECTED SCREENSHOT (CLAMPED TO POSITIVE >= 0) ---
canvas_exp = Image.new("RGBA", (w, canvas_h), (255, 255, 255, 255))
canvas_exp.paste(im_day_scaled, (0, 0))

# On im_day_scaled, cover the "-3" with "8" (standard GCC default) or "0"
exp_draw = ImageDraw.Draw(canvas_exp)
# Clean overlay box over the input box
exp_draw.rectangle([(440, 295), (540, 350)], fill=(255, 255, 255, 255))
exp_draw.rectangle([(440, 295), (540, 350)], outline=(34, 197, 94, 255), width=2)
exp_draw.text((460, 308), "8", fill=(15, 23, 42, 255), font=font_title)
# Up/down arrow representation
exp_draw.text((515, 302), "▲", fill=(100, 116, 139, 255), font=font_sub)
exp_draw.text((515, 322), "▼", fill=(203, 213, 225, 255), font=font_sub) # greyed out if at min

# Green callout
exp_draw.rectangle([(420, 250), (750, 280)], fill=(34, 197, 94, 255))
exp_draw.text((425, 255), "EXPECTED: Clamped to Positive Values (min=0)", fill=(255, 255, 255, 255), font=font_bold)

# Expected bottom banner
banner_exp = Image.new("RGBA", (w, 140), (15, 23, 42, 245))
be_draw = ImageDraw.Draw(banner_exp)
be_draw.rectangle([(0, 0), (w, 4)], fill=(34, 197, 94, 255))
be_draw.text((25, 12), "EXPECTED SPECIFICATION: BOUNDED POSITIVE STEPPER CONTROLS (CLIPPED AT min=0.00)", fill=(134, 239, 172, 255), font=font_title)
be_draw.text((25, 42), "• Stepper Down Arrow Clamped at 0: Clicking down arrow (v) must STOP at 0 (or 0.00 / 0.01) and visually disable.", fill=(226, 232, 240, 255), font=font_sub)
be_draw.text((25, 64), "• No Negative Numbers Allowed: Input component must strictly reject negative values and never decrement to -1, -2, -3.", fill=(187, 247, 208, 255), font=font_code)
be_draw.text((25, 86), "• Daily Stepper Range: Min 0.00 to Max 23.99 (or 24.00) hours per day; step interval 1.0 (or 0.5 / 0.25).", fill=(226, 232, 240, 255), font=font_code)
be_draw.text((25, 108), "• Weekly Stepper Range: Min 0.00 to Max 168.00 hours per week; down arrow strictly disabled when value reaches 0.", fill=(134, 239, 172, 255), font=font_code)

canvas_exp.paste(banner_exp, (0, canvas_h - 140), banner_exp)

exp_path = os.path.join(out_dir, "annotated_expected_flexible_stepper_clamped_positive.png")
canvas_exp.convert("RGB").save(exp_path, quality=95)
print(f"Saved: {exp_path}")
