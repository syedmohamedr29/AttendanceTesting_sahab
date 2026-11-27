# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

# Source paths
live_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795164907357_10bea679.png"
figma_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795164946964_e68f1978.png"

# Output path
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_location_dropdown_label.png"
os.makedirs(os.path.dirname(out_path), exist_ok=True)

live_im = Image.open(live_img_path)
figma_im = Image.open(figma_img_path)

# Live crop of the card and dropdown area
lw, lh = live_im.size
live_crop = live_im.crop((int(lw * 0.01), int(lh * 0.16), int(lw * 0.99), int(lh * 0.70)))

# Figma crop of the card and dropdown area
fw, fh = figma_im.size
figma_crop = figma_im.crop((int(fw * 0.01), int(fh * 0.05), int(fw * 0.99), int(fh * 0.90)))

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
draw.text((20, 14), "UI-DEFECT-68: Location Dropdown Placeholder Mislabeled 'All Locations' vs Figma 'Location'", fill="#FFFFFF", font=font_title)

# Section 1: Actual Live UI
draw.rectangle([(20, 65), (1180, 430)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (1180, 100)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE BEHAVIOR (sp.dev.zoolwork.com) - Mislabeled as 'All Locations'", fill="#DE350B", font=font_section)

# Paste live crop
lc_w = 700
lc_h = int(live_crop.height * (lc_w / live_crop.width))
live_crop_resized = live_crop.resize((lc_w, lc_h), Image.Resampling.LANCZOS)
canvas.paste(live_crop_resized, (35, 115))

# Annotations on live side
draw.rectangle([(760, 115), (1160, 415)], fill="#FFF0B3", outline="#FFAB00", width=2)
draw.text((775, 130), "DEFECT OBSERVATION (LIVE PORTAL):", fill="#BF2600", font=font_bold)
draw.text((775, 160), "1. Dropdown Mislabeled 'All Locations'", fill="#172B4D", font=font_bold)
draw.text((790, 180), "In the Configuration > Holidays module\n(List of Holiday Plans), the filter dropdown\nrenders with label 'All Locations'.", fill="#42526E", font=font_reg)

draw.text((775, 235), "2. Design System Mismatch", fill="#172B4D", font=font_bold)
draw.text((790, 255), "Figma V2 explicitly specifies the filter\nplaceholder label as 'Location'. Deviating creates\ninconsistency with standard filter conventions.", fill="#42526E", font=font_reg)

draw.text((775, 310), "3. Recommendation", fill="#172B4D", font=font_bold)
draw.text((790, 330), "Update the dropdown default label / placeholder\nfrom 'All Locations' to 'Location' per the\napproved design specification.", fill="#42526E", font=font_reg)

# Section 2: Expected Figma V2 Specification
draw.rectangle([(20, 445), (1180, 900)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 445), (1180, 480)], fill="#E3FCEF")
draw.text((35, 454), "EXPECTED FIGMA V2 SPECIFICATION (Location Holiday Plans - Node 9135-104238: 'Location')", fill="#006644", font=font_section)

# Paste Figma crop
fc_w = 700
fc_h = int(figma_crop.height * (fc_w / figma_crop.width))
figma_crop_resized = figma_crop.resize((fc_w, fc_h), Image.Resampling.LANCZOS)
canvas.paste(figma_crop_resized, (35, 495))

# Annotations on Figma side
draw.rectangle([(760, 495), (1160, 885)], fill="#E3FCEF", outline="#006644", width=2)
draw.text((775, 510), "FIGMA V2 DESIGN SYSTEM SPECIFICATION:", fill="#006644", font=font_bold)

draw.text((775, 540), "1. Exact Placeholder Copy: 'Location'", fill="#172B4D", font=font_bold)
draw.text((790, 560), "The dropdown component indicates its filtering\nfunction via concise placeholder text: 'Location'.", fill="#172B4D", font=font_reg)

draw.rectangle([(790, 600), (1050, 635)], fill="#FFFFFF", outline="#0747A6", width=2)
draw.text((805, 610), "Location  ▼", fill="#172B4D", font=font_bold)

draw.text((775, 660), "2. Visual Layout Specifications", fill="#172B4D", font=font_bold)
draw.text((790, 680), "- Component: Single-select dropdown filter\n- Placeholder text: 'Location' (#172B4D)\n- Border: 1px solid #DFE1E6, border-radius: 6px\n- Dropdown options: 'All Locations', individual locations", fill="#42526E", font=font_reg)

draw.text((775, 765), "3. Localization Requirement", fill="#172B4D", font=font_bold)
draw.text((790, 785), "In Arabic locale, the placeholder must translate\nproperly to Location ('Al-Mawqi') rather than\nAll Locations ('Jami Al-Mawaqi').", fill="#42526E", font=font_reg)

canvas.save(out_path)
print("Saved clean annotated evidence to:", out_path)
