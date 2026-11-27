# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

img = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795518386608_c17b4670.png")

# Crop the dialog popup
crop_popup = img.crop((30, 30, 730, 270))

target_w = 800
h_pop = int(crop_popup.height * (target_w / crop_popup.width))
crop_popup = crop_popup.resize((target_w, h_pop), Image.Resampling.LANCZOS)

pad = 20
hdr_h = 75
canvas_w = target_w + 2 * pad
canvas_h = pad + hdr_h + h_pop + 220 + pad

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
draw.text((pad + 15, pad + 10), "UI-DEFECT-86: Delete Policy Confirmation Modal - Design & Localization Discrepancies", fill=(16, 24, 40), font=font_title)
draw.text((pad + 15, pad + 38), "Live Portal sp.dev.zoolwork.com vs Approved Figma V2 Design & Localization System", fill=(71, 84, 103), font=font_sub)

y_cursor = pad + hdr_h

# Actual section
draw.rectangle([(pad, y_cursor), (canvas_w - pad, y_cursor + 26)], fill=(254, 243, 242))
draw.text((pad + 10, y_cursor + 5), "[ACTUAL LIVE MODAL] Orange CTA (#FA6400) vs Red Icon Badge | Unlocalized English in Arabic Mode | Copy Typos", fill=(180, 35, 24), font=font_sec)
y_cursor += 30

canvas.paste(crop_popup, (pad, y_cursor))

# Highlight delete button (orange)
draw.rectangle([(pad + 600, y_cursor + 165), (pad + 725, y_cursor + 225)], outline=(220, 38, 38), width=3)
# Highlight body text spacing error
draw.rectangle([(pad + 120, y_cursor + 90), (pad + 580, y_cursor + 130)], outline=(220, 38, 38), width=2)
# Highlight title and icon
draw.rectangle([(pad + 50, y_cursor + 40), (pad + 320, y_cursor + 95)], outline=(220, 38, 38), width=2)

y_cursor += h_pop + 15

# Audit Breakdown Box
draw.rectangle([(pad, y_cursor), (canvas_w - pad, canvas_h - pad)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
draw.text((pad + 15, y_cursor + 10), "Design & Localization Audit Failures in Delete Policy Confirmation Modal:", fill=(180, 35, 24), font=font_sec)

items = [
    "1. Destructive Button Color Inconsistency: 'Delete' CTA button is styled in bright Orange (#FA6400 / #FDAD43) instead of Figma's designated Destructive Red (#D92D20 / #F04438), visually clashing with the red trash can icon badge.",
    "2. Complete Lack of Arabic Localization: In Arabic mode, modal remains 100% hardcoded in English (Title 'Delete Policy', body copy, 'Cancel', 'Delete' buttons), completely failing RTL localization.",
    "3. Missing RTL Layout Flipping: In Arabic locale, trash icon remains left-aligned, typography left-aligned, and button order remains LTR rather than mirroring to RTL standards.",
    "4. Punctuation & Formatting Typo: Body copy displays an extraneous whitespace before the question mark: 'Are you sure you want to delete Break policy ?' (Expected: no leading space, proper quotes around policy name).",
    "5. Contextual Naming: Modal uses generic title 'Delete Policy' instead of module-specific title 'Delete Break Policy' (consistent with 'Create Break Policy' and 'Edit Break Policy')."
]

y_txt = y_cursor + 35
for item in items:
    draw.text((pad + 20, y_txt), "- " + item, fill=(180, 35, 24), font=font_box)
    y_txt += 22

out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_delete_policy_modal.png"
canvas.save(out_path, quality=95)
print("Successfully generated annotated evidence at:", out_path)
