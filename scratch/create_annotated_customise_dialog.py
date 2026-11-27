# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

# Source paths
live_dlg_path = r"scratch/live_customise_dialog.png"
figma_dlg_path = r"scratch/figma_customise_dialog.png"

# Output path
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_customise_dialog_formatting.png"
os.makedirs(os.path.dirname(out_path), exist_ok=True)

live_im = Image.open(live_dlg_path)
figma_im = Image.open(figma_dlg_path)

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
draw.text((20, 14), "UI-DEFECT-70: 'Customise Location Holidays' Dialog Missing Paragraph Break & Button Spelling Clash", fill="#FFFFFF", font=font_title)

# Section 1: Actual Live UI
draw.rectangle([(20, 65), (1180, 430)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (1180, 100)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE BEHAVIOR (sp.dev.zoolwork.com) - Unbroken Text Block & Spelling Inconsistency", fill="#DE350B", font=font_section)

# Paste live dialog
ld_w = 680
ld_h = int(live_im.height * (ld_w / live_im.width))
live_resized = live_im.resize((ld_w, ld_h), Image.Resampling.LANCZOS)
canvas.paste(live_resized, (35, 115))

# Red annotations on live side
draw.rectangle([(750, 115), (1160, 415)], fill="#FFF0B3", outline="#FFAB00", width=2)
draw.text((765, 130), "DEFECT OBSERVATION (LIVE PORTAL):", fill="#BF2600", font=font_bold)

draw.text((765, 160), "1. Missing Paragraph Break / Line Separation", fill="#172B4D", font=font_bold)
draw.text((780, 180), "Live body copy runs continuously into one single\nunbroken block without the second line break:\n'Future company updates will not automatically apply\nhere.' is merged directly with the first sentence.", fill="#42526E", font=font_reg)

draw.text((765, 240), "2. Internal Spelling Conflict ('Customise' vs 'Customize')", fill="#172B4D", font=font_bold)
draw.text((780, 260), "- Dialog Title uses British: 'Customise Location Holidays'\n- Primary Action Button uses American: 'Customize'\nCreates inconsistent tone within the same dialog.", fill="#42526E", font=font_reg)

draw.text((765, 320), "3. Icon Mismatch", fill="#172B4D", font=font_bold)
draw.text((780, 340), "Live renders info icon '(i)' instead of the Figma\nwarning/alert notice icon '(!)' designed for caution.", fill="#42526E", font=font_reg)

# Section 2: Expected Figma V2 Specification
draw.rectangle([(20, 445), (1180, 900)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 445), (1180, 480)], fill="#E3FCEF")
draw.text((35, 454), "EXPECTED FIGMA V2 SPECIFICATION (Location Holidays - Node 9135-104238: Customise Dialog)", fill="#006644", font=font_section)

# Paste Figma dialog
fd_w = 680
fd_h = int(figma_im.height * (fd_w / figma_im.width))
figma_resized = figma_im.resize((fd_w, fd_h), Image.Resampling.LANCZOS)
canvas.paste(figma_resized, (35, 495))

# Annotations on Figma side
draw.rectangle([(750, 495), (1160, 885)], fill="#E3FCEF", outline="#006644", width=2)
draw.text((765, 510), "FIGMA V2 DESIGN SYSTEM SPECIFICATION:", fill="#006644", font=font_bold)

draw.text((765, 540), "1. Two Distinct Paragraphs (Line Break)", fill="#172B4D", font=font_bold)
draw.text((780, 560), "Body copy is clearly split across two paragraphs:\n¶1: 'This will make this location independent from the\ncompany holiday calendar.'\n[Paragraph spacing / empty line]\n¶2: 'Future company updates will not automatically\napply here.'", fill="#172B4D", font=font_reg)

draw.text((765, 650), "2. Consistent British Spelling: 'Customise'", fill="#172B4D", font=font_bold)
draw.text((780, 670), "Both dialog title and primary CTA button use 'Customise'\nwith an 's', maintaining uniform brand localization.", fill="#172B4D", font=font_reg)

draw.text((765, 725), "3. Notice/Warning Icon '(!)'", fill="#172B4D", font=font_bold)
draw.text((780, 745), "Uses light blue warning exclamation icon '(!)'\nto signal an unlinking of inherited company rules.", fill="#42526E", font=font_reg)

canvas.save(out_path)
print("Saved clean annotated evidence to:", out_path)
