# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

act_path = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795516515941_70e322f2.png"
exp_path = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795516509052_1091d8d5.png"
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_break_policy.png"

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
draw.text((20, 14), "UI-DEFECT-74: Create Break Policy Form Discrepancies & Calculation Failure vs Figma V2", fill="#FFFFFF", font=font_title)

# --- LEFT PANEL: ACTUAL LIVE UI ---
draw.rectangle([(20, 65), (690, 780)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (690, 105)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE PORTAL (sp.dev.zoolwork.com)", fill="#DE350B", font=font_section)

act_target_h = 650
act_target_w = int(im_act.width * (act_target_h / im_act.height))
act_resized = im_act.resize((act_target_w, act_target_h), Image.Resampling.LANCZOS)
canvas.paste(act_resized, (35, 115))

# Annotations overlay on Left
# 1. Missing Card Border
draw.rectangle([(28, 335), (490, 590)], outline="#DE350B", width=2)
draw.text((495, 345), "<-- [1] No enclosing card border\n(Elements placed directly on canvas)", fill="#DE350B", font=font_bold)

# 2. Duration Dropdown
draw.rectangle([(320, 415), (465, 455)], outline="#DE350B", width=2)
draw.text((495, 425), "<-- [2] Dropdown selector ('30 Mins v')\n(Rigid 15-min preset intervals)", fill="#DE350B", font=font_bold)

# 3. Missing divider line
draw.rectangle([(35, 510), (465, 525)], fill="#FFEBE6", outline="#DE350B", width=1)
draw.text((495, 505), "<-- [3] Missing horizontal divider line", fill="#DE350B", font=font_bold)

# 4. Total Duration Calculation Failure (0 Mins)
draw.rectangle([(320, 535), (465, 575)], fill="#FFEBE6", outline="#DE350B", width=3)
draw.text((495, 545), "<-- [4] FUNCTIONAL FAILURE!\nTotal Duration shows '0 Mins'\ndespite 30 Mins break configured!", fill="#BF2600", font=font_bold)


# --- RIGHT PANEL: EXPECTED FIGMA DESIGN ---
draw.rectangle([(710, 65), (1380, 780)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(710, 65), (1380, 105)], fill="#E3FCEF")
draw.text((725, 74), "EXPECTED FIGMA DESIGN (V2_Scheduler & Policy - Node 500-53768)", fill="#006644", font=font_section)

# Crop out gray canvas border if needed from im_exp
exp_w, exp_h = im_exp.size
exp_crop = im_exp.crop((int(exp_w * 0.05), 0, exp_w, exp_h))
exp_target_h = 650
exp_target_w = int(exp_crop.width * (exp_target_h / exp_crop.height))
exp_resized = exp_crop.resize((exp_target_w, exp_target_h), Image.Resampling.LANCZOS)
canvas.paste(exp_resized, (725, 115))

# Annotations overlay on Right
# 1. Enclosed Card Container
draw.rectangle([(740, 315), (1240, 535)], outline="#006644", width=2)
draw.text((1050, 325), "<-- [1] Styled Container Card\n(Rounded 8px border #E4E7EC)", fill="#006644", font=font_bold)

# 2. Duration Numeric Input + Unit Badge
draw.rectangle([(1030, 385), (1190, 425)], outline="#006644", width=2)
draw.text((1045, 435), "<-- [2] Numeric Input '[ e.g. 30 ]' + Unit '[ mins ]'", fill="#006644", font=font_bold)

# 3. Horizontal Divider Line
draw.rectangle([(750, 465), (1230, 470)], fill="#006644")
draw.text((1050, 460), "<-- [3] Clean Horizontal Divider Line", fill="#006644", font=font_bold)

# 4. Total Duration Calculation Box
draw.rectangle([(1030, 475), (1190, 515)], outline="#006644", width=2)
draw.text((1050, 500), "<-- [4] Dynamic Total Duration Sum", fill="#006644", font=font_bold)


# --- BOTTOM SUMMARY CARD ---
draw.rectangle([(20, 795), (1380, 1005)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 795), (1380, 825)], fill="#F4F5F7")
draw.text((35, 803), "BREAK POLICY AUDIT SUMMARY & DEFECT TAXONOMY", fill="#172B4D", font=font_bold)

# Column 1
draw.text((35, 835), "1. Total Duration Calculation Bug (Functional Failure)", fill="#172B4D", font=font_bold)
draw.text((35, 852), "- Actual: With 30 Mins break selected, Total Duration displays '0 Mins'.", fill="#DE350B", font=font_reg)
draw.text((35, 867), "- Expected: Real-time recalculation summing all configured break durations (should be '30 Mins').", fill="#006644", font=font_reg)

draw.text((35, 890), "2. Breaks Section Container Card Border Missing", fill="#172B4D", font=font_bold)
draw.text((35, 907), "- Actual: Breaks section lacks enclosing card border; elements placed bare on white background.", fill="#DE350B", font=font_reg)
draw.text((35, 922), "- Expected: Entire Breaks section wrapped in rounded card border (#E4E7EC, 8px radius).", fill="#006644", font=font_reg)

draw.text((35, 945), "3. Missing Horizontal Divider Line", fill="#172B4D", font=font_bold)
draw.text((35, 962), "- Actual: Empty whitespace separates '+ Add Break' from Total Duration.", fill="#DE350B", font=font_reg)
draw.text((35, 977), "- Expected: Full-width horizontal divider line (<hr>) separating break entries from total footer.", fill="#006644", font=font_reg)

# Column 2
draw.text((725, 835), "4. Duration Control: Dropdown vs Numeric Input + Unit", fill="#172B4D", font=font_bold)
draw.text((725, 852), "- Actual: Dropdown selector with fixed 15-min intervals ('30 Mins v').", fill="#DE350B", font=font_reg)
draw.text((725, 867), "- Expected: Numeric text input '[ e.g. 30 ]' with attached unit badge '[ mins ]'.", fill="#006644", font=font_reg)

draw.text((725, 890), "5. Premature Delete Row Icon on Row 1 (Earlier Discrepancy)", fill="#172B4D", font=font_bold)
draw.text((725, 907), "- Actual: Disabled delete icon ('-') rendered on single mandatory Row 1.", fill="#DE350B", font=font_reg)
draw.text((725, 922), "- Expected: Row 1 has NO delete icon; '-' only appears dynamically on Row 2+.", fill="#006644", font=font_reg)

draw.text((725, 945), "6. Bug Logging Recommendation: Granular vs Grouped", fill="#172B4D", font=font_bold)
draw.text((725, 962), "- Calculation Failure ('0 Mins') is a Functional State Bug (assign to Frontend dev).", fill="#0747A6", font=font_reg)
draw.text((725, 977), "- Card border, divider, and input type are Design Fidelity issues (assign to UI/CSS dev).", fill="#0747A6", font=font_reg)

canvas.save(out_path)
print("Break policy annotated screenshot saved successfully:", out_path)
