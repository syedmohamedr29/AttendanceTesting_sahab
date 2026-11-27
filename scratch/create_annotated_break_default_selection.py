# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

act_path = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795516702775_5d6d7583.png"
exp_path = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795516509052_1091d8d5.png"
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_break_dropdown_default_preselected.png"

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
draw.text((20, 14), "UI-DEFECT-78: Break Policy - Break Type & Duration Prematurely Pre-Selected by Default vs Figma 'Select v'", fill="#FFFFFF", font=font_title)

# --- LEFT PANEL: ACTUAL LIVE UI ---
draw.rectangle([(20, 65), (690, 780)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (690, 105)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE PORTAL (sp.dev.zoolwork.com)", fill="#DE350B", font=font_section)

act_target_h = 650
act_target_w = int(im_act.width * (act_target_h / im_act.height))
act_resized = im_act.resize((act_target_w, act_target_h), Image.Resampling.LANCZOS)
canvas.paste(act_resized, (35, 115))

# Annotations overlay on Left
# 1. Pre-selected Type 'Paid'
draw.rectangle([(250, 420), (395, 465)], outline="#DE350B", width=2)
draw.text((410, 425), "<-- [1] Type PRE-SELECTED as 'Paid' by default!\n(User hasn't chosen a type yet)", fill="#DE350B", font=font_bold)

# 2. Pre-selected Duration '30 Mins'
draw.rectangle([(400, 420), (510, 465)], outline="#DE350B", width=2)
draw.text((410, 480), "<-- [2] Duration PRE-SELECTED as '30 Mins'!\n(Should be empty until user selects/enters)", fill="#DE350B", font=font_bold)

# 3. Pre-filled Name 'Lunch Break'
draw.rectangle([(60, 420), (240, 465)], outline="#DE350B", width=2)
draw.text((60, 475), "[3] Pre-filled 'Lunch Break'\n(Should be empty placeholder)", fill="#BF2600", font=font_bold)


# --- RIGHT PANEL: EXPECTED FIGMA DESIGN ---
draw.rectangle([(710, 65), (1380, 780)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(710, 65), (1380, 105)], fill="#E3FCEF")
draw.text((725, 74), "EXPECTED FIGMA DESIGN (V2_Scheduler & Policy - Node 500-53768)", fill="#006644", font=font_section)

exp_w, exp_h = im_exp.size
exp_crop = im_exp.crop((int(exp_w * 0.05), 0, exp_w, exp_h))
exp_target_h = 650
exp_target_w = int(exp_crop.width * (exp_target_h / exp_crop.height))
exp_resized = exp_crop.resize((exp_target_w, exp_target_h), Image.Resampling.LANCZOS)
canvas.paste(exp_resized, (725, 115))

# Annotations overlay on Right
# 1. Unselected Type Placeholder 'Select v'
draw.rectangle([(930, 385), (1075, 430)], outline="#006644", width=2)
draw.text((1085, 395), "<-- [1] Unselected Placeholder: 'Select v'\n(User must actively click & choose)", fill="#006644", font=font_bold)

# 2. Duration Numeric Input with Placeholder
draw.rectangle([(1080, 385), (1220, 430)], outline="#006644", width=2)
draw.text((1085, 450), "<-- [2] Clean Placeholder: '[ e.g. 30 ] [ mins ]'\n(No pre-filled value)", fill="#006644", font=font_bold)

# 3. Clean Name Field
draw.rectangle([(755, 385), (915, 430)], outline="#006644", width=2)
draw.text((755, 445), "[3] Clean empty Name input\nfor user's custom break name", fill="#006644", font=font_bold)


# --- BOTTOM SUMMARY CARD ---
draw.rectangle([(20, 795), (1380, 1005)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 795), (1380, 825)], fill="#F4F5F7")
draw.text((35, 803), "DEFECT ROOT CAUSE & ARCHITECTURAL IMPACT ANALYSIS", fill="#172B4D", font=font_bold)

# Column 1
draw.text((35, 835), "1. Presumptive Data Defaults in Initial Form State", fill="#172B4D", font=font_bold)
draw.text((35, 852), "- Actual: Drawer opens with Type pre-selected as 'Paid' and Duration as '30 Mins'.", fill="#DE350B", font=font_reg)
draw.text((35, 867), "- Expected: Form must present unselected placeholder 'Select v' requiring explicit user choice.", fill="#006644", font=font_reg)

draw.text((35, 895), "2. Accidental Submission Risk (Unintended Paid Breaks)", fill="#172B4D", font=font_bold)
draw.text((35, 912), "- When an administrator creates a policy, defaulting to 'Paid' and '30 Mins' risks accidental creation", fill="#42526E", font=font_reg)
draw.text((35, 927), "  of paid breaks that cost company payroll without deliberate administrator selection.", fill="#42526E", font=font_reg)

# Column 2
draw.text((725, 835), "3. Validation Bypass Flaw", fill="#172B4D", font=font_bold)
draw.text((725, 852), "- Because fields are pre-populated, frontend validation checking required selection cannot fire.", fill="#DE350B", font=font_reg)
draw.text((725, 867), "- Expected: Dropdown must be null/empty initially; clicking 'Create' without selection must validate.", fill="#006644", font=font_reg)

draw.text((725, 895), "4. User Workflow / Interaction Contract", fill="#172B4D", font=font_bold)
draw.text((725, 912), "- In Figma V2, user enters custom Name -> clicks Type dropdown -> selects Paid/Unpaid -> enters Duration.", fill="#0747A6", font=font_reg)
draw.text((725, 927), "- The live portal incorrectly hardcodes all three fields on load.", fill="#DE350B", font=font_reg)

canvas.save(out_path)
print("Saved default preselection annotated screenshot:", out_path)
