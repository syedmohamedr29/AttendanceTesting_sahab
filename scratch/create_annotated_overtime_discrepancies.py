# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

act_path = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795504286742_c96627f2.png"
exp_path = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795504322405_4290fd74.png"
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_overtime_policy.png"

im_act = Image.open(act_path)
im_exp = Image.open(exp_path)

canvas = Image.new("RGB", (1400, 1020), color="#F4F5F7")
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_section = ImageFont.truetype("arialbd.ttf", 15)
    font_bold = ImageFont.truetype("arialbd.ttf", 12)
    font_reg = ImageFont.truetype("arial.ttf", 11)
except Exception:
    font_title = font_section = font_bold = font_reg = ImageFont.load_default()

# Header Banner
draw.rectangle([(0, 0), (1400, 50)], fill="#DE350B")
draw.text((20, 14), "UI-DEFECT-72: Create Overtime Policy Form Discrepancies vs Approved Figma Design", fill="#FFFFFF", font=font_title)

# --- LEFT PANEL: ACTUAL LIVE UI ---
draw.rectangle([(20, 65), (690, 780)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (690, 105)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE PORTAL (sp.dev.zoolwork.com)", fill="#DE350B", font=font_section)

# Resize actual image
act_target_h = 650
act_target_w = int(im_act.width * (act_target_h / im_act.height))
act_resized = im_act.resize((act_target_w, act_target_h), Image.Resampling.LANCZOS)
canvas.paste(act_resized, (35, 115))

# Annotations overlay on Left
# 1. Blank Arabic Input
draw.rectangle([(28, 235), (275, 275)], outline="#DE350B", width=2)
draw.text((285, 245), "<-- [1] Blank Arabic field (no placeholder)", fill="#DE350B", font=font_bold)

# 2. Split Radio Labels
draw.rectangle([(28, 305), (320, 480)], outline="#DE350B", width=2)
draw.text((330, 370), "<-- [2] Radio options split into 2 lines\n(bold header + description below)", fill="#DE350B", font=font_bold)

# 3. Free text multiplier + static x
draw.rectangle([(130, 605), (320, 680)], outline="#DE350B", width=2)
draw.text((330, 615), "<-- [3] Text inputs prefilled '1.5' & static 'x'\n(allows invalid arbitrary numbers)", fill="#DE350B", font=font_bold)

# 4. Missing Holiday row
draw.rectangle([(28, 682), (320, 715)], fill="#FFEBE6", outline="#DE350B", width=2)
draw.text((33, 690), "[4] MISSING 'Holiday' MULTIPLIER ROW!", fill="#BF2600", font=font_bold)

# 5. Missing Info Card
draw.rectangle([(28, 720), (480, 755)], fill="#FFEBE6", outline="#DE350B", width=2)
draw.text((33, 728), "[5] MISSING 'More about overtime calculation' INFO CARD!", fill="#BF2600", font=font_bold)


# --- RIGHT PANEL: EXPECTED FIGMA DESIGN ---
draw.rectangle([(710, 65), (1380, 780)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(710, 65), (1380, 105)], fill="#E3FCEF")
draw.text((725, 74), "EXPECTED FIGMA DESIGN (V2_Scheduler & Policy - Node 500-53768)", fill="#006644", font=font_section)

# Crop out gray canvas border if needed from im_exp
exp_w, exp_h = im_exp.size
exp_crop = im_exp.crop((int(exp_w * 0.10), 0, exp_w, exp_h))
exp_target_h = 650
exp_target_w = int(exp_crop.width * (exp_target_h / exp_crop.height))
exp_resized = exp_crop.resize((exp_target_w, exp_target_h), Image.Resampling.LANCZOS)
canvas.paste(exp_resized, (725, 115))

# Annotations overlay on Right
# 1. Arabic placeholder
draw.rectangle([(720, 230), (950, 270)], outline="#006644", width=2)
draw.text((960, 245), "<-- [1] Arabic placeholder 'الإسكان'", fill="#006644", font=font_bold)

# 2. Inline Radio labels
draw.rectangle([(720, 295), (1050, 430)], outline="#006644", width=2)
draw.text((1060, 350), "<-- [2] Inline flowing text:\nBold title + sentence on single line", fill="#006644", font=font_bold)

# 3. Dropdowns
draw.rectangle([(850, 500), (990, 620)], outline="#006644", width=2)
draw.text((1000, 520), "<-- [3] 'Select v' Dropdowns (1x, 1.5x, 2x)", fill="#006644", font=font_bold)

# 4. Holiday row present
draw.rectangle([(720, 585), (990, 625)], outline="#006644", width=2)
draw.text((1000, 595), "<-- [4] 'Holiday' multiplier row included", fill="#006644", font=font_bold)

# 5. Informational card present
draw.rectangle([(720, 630), (1070, 710)], outline="#006644", width=2)
draw.text((1080, 650), "<-- [5] Informational Callout Card:\n'More about overtime calculation'", fill="#006644", font=font_bold)


# --- BOTTOM SUMMARY CARD ---
draw.rectangle([(20, 795), (1380, 1005)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 795), (1380, 825)], fill="#F4F5F7")
draw.text((35, 803), "COMPREHENSIVE DESIGN FIDELITY & FUNCTIONAL AUDIT SUMMARY", fill="#172B4D", font=font_bold)

# Column 1
draw.text((35, 835), "1. Calculation Multiplier Control Type", fill="#172B4D", font=font_bold)
draw.text((35, 852), "- Actual: Free text inputs prefilled with '1.5' & static 'x' tag.", fill="#DE350B", font=font_reg)
draw.text((35, 867), "- Expected: Dropdown selectors ('Select v' with 1x, 1.5x, 2x).", fill="#006644", font=font_reg)

draw.text((35, 890), "2. Missing 'Holiday' Multiplier Row", fill="#172B4D", font=font_bold)
draw.text((35, 907), "- Actual: Only 'Working day' & 'Day off' appear; 'Holiday' is missing.", fill="#DE350B", font=font_reg)
draw.text((35, 922), "- Expected: 3 rows: 'Working day', 'Day Off', and 'Holiday'.", fill="#006644", font=font_reg)

draw.text((35, 945), "3. Missing Calculation Info Callout Card", fill="#172B4D", font=font_bold)
draw.text((35, 962), "- Actual: Card completely omitted from bottom of drawer.", fill="#DE350B", font=font_reg)
draw.text((35, 977), "- Expected: 'More about overtime calculation' with formula & SAR example.", fill="#006644", font=font_reg)

# Column 2
draw.text((725, 835), "4. Arabic Name Field Placeholder", fill="#172B4D", font=font_bold)
draw.text((725, 852), "- Actual: Blank input with zero placeholder text.", fill="#DE350B", font=font_reg)
draw.text((725, 867), "- Expected: Placeholder text 'الإسكان'.", fill="#006644", font=font_reg)

draw.text((725, 890), "5. Radio Options Layout & Casing", fill="#172B4D", font=font_bold)
draw.text((725, 907), "- Actual: Split into 2 lines with redundant title; 'Day off' (lowercase).", fill="#DE350B", font=font_reg)
draw.text((725, 922), "- Expected: Inline bold label + sentence; 'Day Off' (Title Case).", fill="#006644", font=font_reg)

draw.text((725, 945), "6. Form Viewport & Layout Compactness", fill="#172B4D", font=font_bold)
draw.text((725, 962), "- Actual: Excessive vertical padding causes form elements to cut off.", fill="#DE350B", font=font_reg)
draw.text((725, 977), "- Expected: Clean, compact spacing displaying all rules & info card.", fill="#006644", font=font_reg)

canvas.save(out_path)
print("Enhanced annotated screenshot saved successfully:", out_path)
