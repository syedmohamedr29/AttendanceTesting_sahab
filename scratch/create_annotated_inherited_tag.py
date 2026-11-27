# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

# Source paths
live_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795165288358_085f9be1.png"
figma_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795165303125_5e1d98c6.png"

# Output path
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_inherited_tag_style.png"
os.makedirs(os.path.dirname(out_path), exist_ok=True)

live_im = Image.open(live_img_path)
figma_im = Image.open(figma_img_path)

# Live crop of the card and tag area
lw, lh = live_im.size
live_crop = live_im.crop((int(lw * 0.01), int(lh * 0.40), int(lw * 0.99), int(lh * 0.70)))

# Figma crop of the card and tag area
fw, fh = figma_im.size
figma_crop = figma_im.crop((int(fw * 0.09), int(fh * 0.40), int(fw * 0.87), int(fh * 0.75)))

# Target canvas: 1200 x 920
canvas = Image.new("RGB", (1200, 920), color="#F4F5F7")
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_section = ImageFont.truetype("arialbd.ttf", 16)
    font_bold = ImageFont.truetype("arialbd.ttf", 13)
    font_reg = ImageFont.truetype("arial.ttf", 12)
except Exception:
    font_title = font_section = font_bold = font_reg = ImageFont.load_default()

# Header banner
draw.rectangle([(0, 0), (1200, 50)], fill="#0747A6")
draw.text((20, 14), "UI-DEFECT-69: 'Inherited from Company' Tag Styling Discrepancy vs Figma V2 Pill Design", fill="#FFFFFF", font=font_title)

# Section 1: Actual Live UI
draw.rectangle([(20, 65), (1180, 420)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (1180, 100)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE BEHAVIOR (sp.dev.zoolwork.com) - Boxy Rounded Rectangle Tag", fill="#DE350B", font=font_section)

# Paste live crop
lc_w = 700
lc_h = int(live_crop.height * (lc_w / live_crop.width))
live_crop_resized = live_crop.resize((lc_w, lc_h), Image.Resampling.LANCZOS)
canvas.paste(live_crop_resized, (35, 115))

# Annotations on live side
draw.rectangle([(760, 115), (1160, 405)], fill="#FFF0B3", outline="#FFAB00", width=2)
draw.text((775, 130), "DEFECT OBSERVATION (LIVE PORTAL):", fill="#BF2600", font=font_bold)
draw.text((775, 160), "1. Boxy Border Radius (border-radius: 4px)", fill="#172B4D", font=font_bold)
draw.text((790, 180), "The 'Inherited from Company' tag renders with\nflat vertical side edges and slight 4px corner rounding,\nresembling a standard Bootstrap badge.", fill="#42526E", font=font_reg)

draw.text((775, 235), "2. Missing Distinct Pill Border Stroke", fill="#172B4D", font=font_bold)
draw.text((790, 255), "Live tag uses a faint fill with negligible border,\nlacking the crisp design-system pill definition.", fill="#42526E", font=font_reg)

draw.text((775, 305), "3. Inconsistent Padding", fill="#172B4D", font=font_bold)
draw.text((790, 325), "Padding is cramped vertically and horizontally,\nviolating DS pill badge spacing tokens.", fill="#42526E", font=font_reg)

# Section 2: Expected Figma V2 Specification
draw.rectangle([(20, 435), (1180, 900)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 435), (1180, 470)], fill="#E3FCEF")
draw.text((35, 444), "EXPECTED FIGMA V2 SPECIFICATION (Location Holiday Plans - Node 9135-104238: Pill Tag)", fill="#006644", font=font_section)

# Paste Figma crop
fc_w = 700
fc_h = int(figma_crop.height * (fc_w / figma_crop.width))
figma_crop_resized = figma_crop.resize((fc_w, fc_h), Image.Resampling.LANCZOS)
canvas.paste(figma_crop_resized, (35, 485))

# Annotations on Figma side
draw.rectangle([(760, 485), (1160, 885)], fill="#E3FCEF", outline="#006644", width=2)
draw.text((775, 500), "FIGMA V2 DESIGN SYSTEM SPECIFICATION:", fill="#006644", font=font_bold)

draw.text((775, 530), "1. Fully Rounded Pill Shape (border-radius: 9999px)", fill="#172B4D", font=font_bold)
draw.text((790, 550), "Tag must use full-capsule pill radius (50rem / 9999px),\nproducing smooth, semi-circular left and right caps.", fill="#172B4D", font=font_reg)

draw.text((775, 605), "2. Crisp Thin Border Stroke", fill="#172B4D", font=font_bold)
draw.text((790, 625), "Specified with 1px solid blue border stroke (#4C9AFF\nor #0747A6) on transparent / light white-blue fill.", fill="#172B4D", font=font_reg)

draw.text((775, 680), "3. CSS Implementation Guidance", fill="#172B4D", font=font_bold)
draw.rectangle([(790, 705), (1140, 805)], fill="#F4F5F7", outline="#C1C7D0")
draw.text((800, 715), "display: inline-flex;\nalign-items: center;\nborder-radius: 9999px;\nborder: 1px solid #4C9AFF;\npadding: 2px 10px;\nfont-size: 11px;\nfont-weight: 500;\ncolor: #0747A6;", fill="#0747A6", font=font_reg)

canvas.save(out_path)
print("Saved annotated evidence to:", out_path)
