# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

p1 = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795520197567_a89a53eb.jpg'
p2 = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795520220166_39abdf17.png'
p3 = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795520232726_c7d47c15.png'

im1 = Image.open(p1).convert("RGB")
im2 = Image.open(p2).convert("RGB")
im3 = Image.open(p3).convert("RGB")

crop1 = im1.crop((240, 95, 540, 220))
crop2 = im2.crop((700, 30, 990, 155))
crop3 = im3.crop((520, 60, 750, 160))

try:
    font_title = ImageFont.truetype("arialbd.ttf", 18)
    font_sub = ImageFont.truetype("arial.ttf", 12)
    font_sec = ImageFont.truetype("arialbd.ttf", 14)
    font_box = ImageFont.truetype("arial.ttf", 11)
    font_bold = ImageFont.truetype("arialbd.ttf", 11)
except Exception:
    font_title = font_sub = font_sec = font_box = font_bold = ImageFont.load_default()

pad = 20
hdr_h = 70
card_w = 420
card_h = 160
canvas_w = card_w * 2 + pad * 3
canvas_h = pad + hdr_h + card_h + 30 + 130 + pad

# --- 1. UI-DEFECT-92 (Create Toast) ---
c92 = Image.new("RGB", (canvas_w, canvas_h), (255, 255, 255))
d92 = ImageDraw.Draw(c92)

# Top header
d92.rectangle([(pad, pad), (canvas_w - pad, pad + hdr_h)], fill=(245, 247, 250), outline=(208, 213, 221), width=1)
d92.text((pad + 15, pad + 10), "UI-DEFECT-92: Grace Period Creation Toast Copy, Interpolation, & Icon Mismatch", fill=(16, 24, 40), font=font_title)
d92.text((pad + 15, pad + 38), "Live Portal sp.dev.zoolwork.com vs Approved Figma V2 Specification (V2_Scheduler & Policy - Node 500-53768)", fill=(71, 84, 103), font=font_sub)

y_cur = pad + hdr_h + 20

# Left: Actual Live Toast
d92.rectangle([(pad, y_cur), (pad + card_w, y_cur + 24)], fill=(254, 243, 242))
d92.text((pad + 10, y_cur + 4), "[ACTUAL PORTAL] Generic 'Success' Toast & (!) Icon", fill=(180, 35, 24), font=font_sec)
d92.rectangle([(pad, y_cur + 28), (pad + card_w, y_cur + card_h)], fill=(249, 250, 251), outline=(228, 231, 236))
# Center crop1
c1_res = crop1.resize((320, 110), Image.Resampling.LANCZOS)
c92.paste(c1_res, (pad + int((card_w - 320)/2), y_cur + 38))

# Right: Expected Figma Toast
x_exp = pad * 2 + card_w
d92.rectangle([(x_exp, y_cur), (x_exp + card_w, y_cur + 24)], fill=(236, 253, 243))
d92.text((x_exp + 10, y_cur + 4), "[EXPECTED FIGMA V2] 'Grace period Created Successfully'", fill=(2, 122, 72), font=font_sec)
d92.rectangle([(x_exp, y_cur + 28), (x_exp + card_w, y_cur + card_h)], fill=(249, 250, 251), outline=(228, 231, 236))
c2_res = crop2.resize((320, 110), Image.Resampling.LANCZOS)
c92.paste(c2_res, (x_exp + int((card_w - 320)/2), y_cur + 38))

# Summary Card
y_box = y_cur + card_h + 25
d92.rectangle([(pad, y_box), (canvas_w - pad, canvas_h - pad)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
d92.text((pad + 15, y_box + 10), "Audit Findings & Visual Discrepancies:", fill=(180, 35, 24), font=font_sec)
d92.text((pad + 20, y_box + 35), "1. Title Copy: Live toast renders generic 'Success'. Figma V2 specifies 'Grace period Created Successfully'.", fill=(180, 35, 24), font=font_box)
d92.text((pad + 20, y_box + 55), "2. Dynamic Policy Name Interpolation: Live displays static 'Grace period policy created'. Figma specifies dynamic '<Policy Name> created successfully'.", fill=(180, 35, 24), font=font_box)
d92.text((pad + 20, y_box + 75), "3. Semantic Icon Mismatch: Live renders warning exclamation '(!)' inside green pill. Figma specifies dual-circle checkmark '(✓)'.", fill=(180, 35, 24), font=font_box)

dst92 = "UI Defects/screenshots/annotated/annotated_grace_period_create_toast.png"
c92.save(dst92, quality=95)
print(f"[CREATED] {dst92}")


# --- 2. UI-DEFECT-93 (Edit Toast) ---
c93 = Image.new("RGB", (canvas_w, canvas_h), (255, 255, 255))
d93 = ImageDraw.Draw(c93)

# Top header
d93.rectangle([(pad, pad), (canvas_w - pad, pad + hdr_h)], fill=(245, 247, 250), outline=(208, 213, 221), width=1)
d93.text((pad + 15, pad + 10), "UI-DEFECT-93: Grace Period Edit Toast Erroneously Displays 'Created' Copy", fill=(16, 24, 40), font=font_title)
d93.text((pad + 15, pad + 38), "Live Portal sp.dev.zoolwork.com vs Approved Figma V2 Specification (V2_Scheduler & Policy - Node 500-53768)", fill=(71, 84, 103), font=font_sub)

# Left: Actual Live Edit Toast
d93.rectangle([(pad, y_cur), (pad + card_w, y_cur + 24)], fill=(254, 243, 242))
d93.text((pad + 10, y_cur + 4), "[ACTUAL PORTAL] Erroneously Displays 'created' on Edit", fill=(180, 35, 24), font=font_sec)
d93.rectangle([(pad, y_cur + 28), (pad + card_w, y_cur + card_h)], fill=(249, 250, 251), outline=(228, 231, 236))
c93.paste(c1_res, (pad + int((card_w - 320)/2), y_cur + 38))

# Right: Expected Figma Edit Toast
d93.rectangle([(x_exp, y_cur), (x_exp + card_w, y_cur + 24)], fill=(236, 253, 243))
d93.text((x_exp + 10, y_cur + 4), "[EXPECTED FIGMA V2] 'Grace period Edited Successfully'", fill=(2, 122, 72), font=font_sec)
d93.rectangle([(x_exp, y_cur + 28), (x_exp + card_w, y_cur + card_h)], fill=(249, 250, 251), outline=(228, 231, 236))
c3_res = crop3.resize((320, 110), Image.Resampling.LANCZOS)
c93.paste(c3_res, (x_exp + int((card_w - 320)/2), y_cur + 38))

# Summary Card
d93.rectangle([(pad, y_box), (canvas_w - pad, canvas_h - pad)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
d93.text((pad + 15, y_box + 10), "Audit Findings & Edit Flow Defect:", fill=(180, 35, 24), font=font_sec)
d93.text((pad + 20, y_box + 35), "1. Erroneous 'Created' Verb on Edit: Saving an existing Grace Period policy erroneously triggers 'Grace period policy created' toast.", fill=(180, 35, 24), font=font_box)
d93.text((pad + 20, y_box + 55), "2. Expected Figma V2 Copy: Toast header must display 'Grace period Edited Successfully' with subtitle '<Policy Name> edited successfully'.", fill=(180, 35, 24), font=font_box)
d93.text((pad + 20, y_box + 75), "3. Icon & Name Interpolation: Missing dynamic policy name interpolation and displays alert icon '(!)' instead of success checkmark '(✓)'.", fill=(180, 35, 24), font=font_box)

dst93 = "UI Defects/screenshots/annotated/annotated_grace_period_edit_toast.png"
c93.save(dst93, quality=95)
print(f"[CREATED] {dst93}")
