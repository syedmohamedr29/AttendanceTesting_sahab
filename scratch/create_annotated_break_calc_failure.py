# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

act_path = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795516515941_70e322f2.png"
exp_path = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795516509052_1091d8d5.png"
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_break_calculation_failure.png"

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
draw.text((20, 14), "UI-DEFECT-79: Break Policy - Total Duration Calculation Failure (Stuck at '0 Mins' with Active 30 Mins Break)", fill="#FFFFFF", font=font_title)

# --- LEFT PANEL: ACTUAL LIVE UI ---
draw.rectangle([(20, 65), (690, 780)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (690, 105)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE PORTAL (sp.dev.zoolwork.com) - CALCULATION BUG", fill="#DE350B", font=font_section)

act_target_h = 650
act_target_w = int(im_act.width * (act_target_h / im_act.height))
act_resized = im_act.resize((act_target_w, act_target_h), Image.Resampling.LANCZOS)
canvas.paste(act_resized, (35, 115))

# Red Highlight Box 1: Configured 30 Mins in Row 1
draw.rectangle([(320, 415), (465, 455)], outline="#DE350B", width=3)
draw.text((475, 425), "<-- [STEP 1] User configures 30 Mins break", fill="#DE350B", font=font_bold)

# Red Highlight Box 2: Total Duration Stuck at 0 Mins
draw.rectangle([(320, 535), (465, 575)], fill="#FFEBE6", outline="#DE350B", width=4)
draw.text((475, 545), "<-- [STEP 2] BUG: Total Duration STUCK AT '0 Mins'!\n(Calculation engine does not sum durations)", fill="#BF2600", font=font_bold)


# --- RIGHT PANEL: EXPECTED FIGMA SPECIFICATION ---
draw.rectangle([(710, 65), (1380, 780)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(710, 65), (1380, 105)], fill="#E3FCEF")
draw.text((725, 74), "EXPECTED FIGMA DESIGN (Dynamic Real-Time Duration Summation)", fill="#006644", font=font_section)

exp_w, exp_h = im_exp.size
exp_crop = im_exp.crop((int(exp_w * 0.05), 0, exp_w, exp_h))
exp_target_h = 650
exp_target_w = int(exp_crop.width * (exp_target_h / exp_crop.height))
exp_resized = exp_crop.resize((exp_target_w, exp_target_h), Image.Resampling.LANCZOS)
canvas.paste(exp_resized, (725, 115))

# Green Highlights on Expected
draw.rectangle([(1030, 385), (1190, 425)], outline="#006644", width=2)
draw.text((1050, 435), "<-- [EXPECTED] Break duration input", fill="#006644", font=font_bold)

draw.rectangle([(1030, 475), (1190, 515)], outline="#006644", width=3)
draw.text((1050, 500), "<-- [EXPECTED] Total Duration dynamically updates\nto display total minutes of all active breaks", fill="#006644", font=font_bold)


# --- BOTTOM SUMMARY CARD ---
draw.rectangle([(20, 795), (1380, 1005)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 795), (1380, 825)], fill="#F4F5F7")
draw.text((35, 803), "FUNCTIONAL DEFECT ANALYSIS & ACCEPTANCE CRITERIA", fill="#172B4D", font=font_bold)

draw.text((35, 835), "1. Defect Description & Steps to Reproduce", fill="#172B4D", font=font_bold)
draw.text((35, 852), "1. Navigate to Configuration -> Attendance Policy -> Break tab.", fill="#42526E", font=font_reg)
draw.text((35, 867), "2. Click '+ Create Policy' to open Create Break Policy drawer.", fill="#42526E", font=font_reg)
draw.text((35, 882), "3. Configure Row 1: Name = 'Lunch Break', Type = 'Paid', Duration = '30 Mins'.", fill="#42526E", font=font_reg)
draw.text((35, 897), "4. Observe the 'Total Duration' field at the bottom of the Breaks card.", fill="#42526E", font=font_reg)

draw.text((725, 835), "2. Actual vs Expected Behavior", fill="#172B4D", font=font_bold)
draw.text((725, 852), "- Actual Result: 'Total Duration' displays '0 Mins'. Frontend state management fails to trigger sum.", fill="#DE350B", font=font_bold)
draw.text((725, 867), "- Expected Result: 'Total Duration' must immediately recalculate to '30 Mins' (and sum multiple rows).", fill="#006644", font=font_bold)

draw.text((725, 895), "3. Engineering Impact & Assignee", fill="#172B4D", font=font_bold)
draw.text((725, 912), "- Severity: P1 - CRITICAL / P2 - HIGH (Core Calculation Engine Failure).", fill="#DE350B", font=font_bold)
draw.text((725, 927), "- Assign to: Frontend Angular Component State Engineer (Fix FormArray valueChanges subscription).", fill="#0747A6", font=font_reg)

canvas.save(out_path)
print("Saved calculation failure annotated screenshot:", out_path)
