# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

# Source paths
live_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795155442284_fd2eaf64.png"
figma_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795158207917_08cef9cd.png"

# Output path
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_copy_previous_year.png"
os.makedirs(os.path.dirname(out_path), exist_ok=True)

live_im = Image.open(live_img_path)
figma_im = Image.open(figma_img_path)

# Live crop of the empty state card area:
lw, lh = live_im.size
live_card = live_im.crop((int(lw * 0.16), int(lh * 0.40), int(lw * 0.98), int(lh * 0.82)))

# Target canvas: 1200 x 950
canvas = Image.new("RGB", (1200, 950), color="#F4F5F7")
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
draw.text((20, 14), "UI-DEFECT-65: Copy Previous Year Holidays Missing from Live UI vs Figma V2 Specification", fill="#FFFFFF", font=font_title)

# Section 1: Actual Live UI
draw.rectangle([(20, 65), (1180, 430)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (1180, 100)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE BEHAVIOR (sp.dev.zoolwork.com) - Incomplete Empty State & Missing Feature", fill="#DE350B", font=font_section)

# Resize live card
lc_w = 700
lc_h = int(live_card.height * (lc_w / live_card.width))
live_card_resized = live_card.resize((lc_w, lc_h), Image.Resampling.LANCZOS)
canvas.paste(live_card_resized, (35, 115))

# Draw annotations on live side
draw.rectangle([(760, 120), (1160, 410)], fill="#FFF0B3", outline="#FFAB00", width=2)
draw.text((775, 135), "CRITICAL FUNCTIONAL DEFECT:", fill="#BF2600", font=font_bold)
draw.text((775, 165), "1. Missing 'Copy from Previous Year' Button", fill="#172B4D", font=font_bold)
draw.text((790, 185), "Live empty state displays ONLY '+ Add Holidays'.\nThe secondary action to copy prior year is\ncompletely omitted from development.", fill="#42526E", font=font_reg)

draw.text((775, 235), "2. Subtitle Copy Inconsistency", fill="#172B4D", font=font_bold)
draw.text((790, 255), "Live: 'Add holidays for the selected year.'\nExpected: 'Add holidays manually or copy from\nlast year. This is a one-time setup.'", fill="#42526E", font=font_reg)

draw.text((775, 305), "3. Rollover Workflow Missing", fill="#172B4D", font=font_bold)
draw.text((790, 325), "No confirmation dialog or automated\npre-population for new calendar years (e.g. 2027).\nHR must re-enter all recurring holidays manually.", fill="#42526E", font=font_reg)

# Red highlight around the missing button spot next to + Add Holidays in the preview card
draw.rectangle([(310, 330), (460, 375)], outline="#DE350B", width=3)
draw.text((315, 310), "MISSING BUTTON HERE", fill="#DE350B", font=font_bold)

# Section 2: Expected Figma V2 Specification
draw.rectangle([(20, 445), (1180, 930)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 445), (1180, 480)], fill="#E3FCEF")
draw.text((35, 454), "EXPECTED FIGMA V2 SPECIFICATION (1 Holidays Creation - Node 9135-104238: 'Copy Previous Year')", fill="#006644", font=font_section)

# Paste the Figma flow image
fg_w = 1140
fg_h = int(figma_im.height * (fg_w / figma_im.width))
figma_resized = figma_im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
canvas.paste(figma_resized, (30, 495))

# Description boxes under Figma
draw.rectangle([(35, 785), (395, 915)], fill="#F4F5F7", outline="#C1C7D0", width=1)
draw.text((45, 795), "Step 1: Empty State Actions", fill="#0747A6", font=font_bold)
draw.text((45, 820), "Empty state offers two actions:\n1. [Copy from Previous Year] (Secondary)\n2. [+ Add Holidays] (Primary Blue)\nAllows effortless 1-click rollover.", fill="#172B4D", font=font_reg)

draw.rectangle([(415, 785), (775, 915)], fill="#F4F5F7", outline="#C1C7D0", width=1)
draw.text((425, 795), "Step 2: Confirmation Dialog", fill="#0747A6", font=font_bold)
draw.text((425, 820), "Dialog: 'Copy Holidays from Previous Year'\nBody: 'This will copy all holidays from the\nprevious year to the selected year. You can\nremove and modify them before publishing.'", fill="#172B4D", font=font_reg)

draw.rectangle([(795, 785), (1165, 915)], fill="#F4F5F7", outline="#C1C7D0", width=1)
draw.text((805, 795), "Step 3: Pre-Populated Grid", fill="#0747A6", font=font_bold)
draw.text((805, 820), "'Add Holidays - 2027' modal opens with\nprior year rows prefilled (Founding Day,\nSaudi Flag Day, Eid al-Fitr, National Day).\nAdmin reviews and saves in seconds.", fill="#172B4D", font=font_reg)

canvas.save(out_path)
print("Saved annotated evidence to:", out_path)
