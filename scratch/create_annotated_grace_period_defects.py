# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

img_act = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795519412797_2cbe4306.png")
img_exp = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795519419142_1f42bbcf.png")

# Normalize widths for side-by-side or stacked comparisons
# Target width per panel = 480
w_act, h_act = img_act.size
w_exp, h_exp = img_exp.size

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_sub = ImageFont.truetype("arial.ttf", 13)
    font_sec = ImageFont.truetype("arialbd.ttf", 15)
    font_callout = ImageFont.truetype("arialbd.ttf", 12)
    font_box = ImageFont.truetype("arialbd.ttf", 11)
except:
    font_title = font_sub = font_sec = font_callout = font_box = ImageFont.load_default()

pad = 20
hdr_h = 75

# -------------------------------------------------------------
# 1. Defect 88: Missing '+ Add Leave' button & card styling
# -------------------------------------------------------------
# Crop leave type card area:
# In act (673, 1024): Leave type card is roughly y: 700 to 920, x: 20 to 650
crop_leave_act = img_act.crop((20, 710, 650, 920))
# In exp (483, 676): Leave type card is roughly y: 430 to 600, x: 10 to 470
crop_leave_exp = img_exp.crop((10, 430, 470, 600))

target_w = 460
h_l_act = int(crop_leave_act.height * (target_w / crop_leave_act.width))
crop_leave_act = crop_leave_act.resize((target_w, h_l_act), Image.Resampling.LANCZOS)
h_l_exp = int(crop_leave_exp.height * (target_w / crop_leave_exp.width))
crop_leave_exp = crop_leave_exp.resize((target_w, h_l_exp), Image.Resampling.LANCZOS)

panel_h = max(h_l_act, h_l_exp)
canvas_w = target_w * 2 + pad * 3
canvas_h = pad + hdr_h + panel_h + 30 + 150 + pad

canvas88 = Image.new("RGB", (canvas_w, canvas_h), (255, 255, 255))
draw88 = ImageDraw.Draw(canvas88)

# Header
draw88.rectangle([(pad, pad), (canvas_w - pad, pad + hdr_h - 10)], fill=(245, 247, 250), outline=(208, 213, 221), width=1)
draw88.text((pad + 15, pad + 10), "UI-DEFECT-88: Grace Period Policy - Complete Omission of '+ Add Leave' Button", fill=(16, 24, 40), font=font_title)
draw88.text((pad + 15, pad + 38), "Live Portal sp.dev.zoolwork.com vs Approved Figma V2 Specification (V2_Scheduler & Policy - Node 500-53768)", fill=(71, 84, 103), font=font_sub)

y_cursor = pad + hdr_h

# Actual Panel (Left)
draw88.rectangle([(pad, y_cursor), (pad + target_w, y_cursor + 24)], fill=(254, 243, 242))
draw88.text((pad + 10, y_cursor + 4), "[ACTUAL PORTAL] Missing '+ Add Leave' Button", fill=(180, 35, 24), font=font_sec)
canvas88.paste(crop_leave_act, (pad, y_cursor + 28))
# Highlight missing area in actual
draw88.rectangle([(pad + 20, y_cursor + 85), (pad + target_w - 20, y_cursor + 130)], outline=(220, 38, 38), width=3)

# Expected Panel (Right)
x_exp = pad * 2 + target_w
draw88.rectangle([(x_exp, y_cursor), (x_exp + target_w, y_cursor + 24)], fill=(236, 253, 243))
draw88.text((x_exp + 10, y_cursor + 4), "[EXPECTED FIGMA V2] '+ Add Leave' Multi-Tier Workflow", fill=(2, 122, 72), font=font_sec)
canvas88.paste(crop_leave_exp, (x_exp, y_cursor + 28))
# Highlight '+ Add Leave' in expected
draw88.rectangle([(x_exp + 20, y_cursor + 80), (x_exp + 150, y_cursor + 115)], outline=(2, 122, 72), width=3)

# Summary Card
y_box = y_cursor + panel_h + 35
draw88.rectangle([(pad, y_box), (canvas_w - pad, canvas_h - pad)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
draw88.text((pad + 15, y_box + 10), "Audit Findings & Functional Impact:", fill=(180, 35, 24), font=font_sec)
draw88.text((pad + 20, y_box + 35), "1. Complete Omission of '+ Add Leave' CTA: In Figma V2, a dedicated '+ Add Leave' button enables administrators to configure multi-tier sequential leave balance deductions (e.g. deduct first from Annual Leave, then Casual Leave, before fallback to Absent).", fill=(180, 35, 24), font=font_box)
draw88.text((pad + 20, y_box + 58), "2. Single-Tier Restriction: In the live portal, administrators are strictly limited to one leave dropdown before Absent, destroying multi-tier policy flexibility.", fill=(180, 35, 24), font=font_box)
draw88.text((pad + 20, y_box + 81), "3. Container Card Border Discrepancy: Figma defines an explicit #E4E7EC border (8px radius) around the deduction rules; live UI lacks proper container styling.", fill=(180, 35, 24), font=font_box)

out88 = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_grace_period_missing_add_leave.png"
canvas88.save(out88, quality=95)
print("Saved UI-DEFECT-88 evidence at:", out88)

# -------------------------------------------------------------
# 2. Defect 89: Hardcoded defaults ('Weekly', '0') vs 'Select'
# -------------------------------------------------------------
# Crop "When deviations are" section:
# In act: y: 500 to 710, x: 20 to 650
crop_dev_act = img_act.crop((20, 510, 650, 710))
# In exp: y: 300 to 430, x: 10 to 470
crop_dev_exp = img_exp.crop((10, 310, 470, 430))

h_d_act = int(crop_dev_act.height * (target_w / crop_dev_act.width))
crop_dev_act = crop_dev_act.resize((target_w, h_d_act), Image.Resampling.LANCZOS)
h_d_exp = int(crop_dev_exp.height * (target_w / crop_dev_exp.width))
crop_dev_exp = crop_dev_exp.resize((target_w, h_d_exp), Image.Resampling.LANCZOS)

panel_h = max(h_d_act, h_d_exp)
canvas_h = pad + hdr_h + panel_h + 30 + 140 + pad

canvas89 = Image.new("RGB", (canvas_w, canvas_h), (255, 255, 255))
draw89 = ImageDraw.Draw(canvas89)

draw89.rectangle([(pad, pad), (canvas_w - pad, pad + hdr_h - 10)], fill=(245, 247, 250), outline=(208, 213, 221), width=1)
draw89.text((pad + 15, pad + 10), "UI-DEFECT-89: Grace Period - Hardcoded Defaults ('Weekly', '0') vs Figma 'Select'", fill=(16, 24, 40), font=font_title)
draw89.text((pad + 15, pad + 38), "Live Portal sp.dev.zoolwork.com vs Approved Figma V2 Specification (V2_Scheduler & Policy - Node 500-53768)", fill=(71, 84, 103), font=font_sub)

y_cursor = pad + hdr_h

# Actual Panel (Left)
draw89.rectangle([(pad, y_cursor), (pad + target_w, y_cursor + 24)], fill=(254, 243, 242))
draw89.text((pad + 10, y_cursor + 4), "[ACTUAL PORTAL] Premature Defaults: 'Weekly' & '0'", fill=(180, 35, 24), font=font_sec)
canvas89.paste(crop_dev_act, (pad, y_cursor + 28))
# Highlight hardcoded Weekly & 0
draw89.rectangle([(pad + 250, y_cursor + 45), (pad + 400, y_cursor + 90)], outline=(220, 38, 38), width=3)
draw89.rectangle([(pad + 65, y_cursor + 95), (pad + 180, y_cursor + 140)], outline=(220, 38, 38), width=3)

# Expected Panel (Right)
draw89.rectangle([(x_exp, y_cursor), (x_exp + target_w, y_cursor + 24)], fill=(236, 253, 243))
draw89.text((x_exp + 10, y_cursor + 4), "[EXPECTED FIGMA V2] Clean Placeholders: 'Select ∨' & Blank Input", fill=(2, 122, 72), font=font_sec)
canvas89.paste(crop_dev_exp, (x_exp, y_cursor + 28))
# Highlight Select & blank in expected
draw89.rectangle([(x_exp + 250, y_cursor + 45), (x_exp + 400, y_cursor + 90)], outline=(2, 122, 72), width=3)
draw89.rectangle([(x_exp + 65, y_cursor + 95), (x_exp + 180, y_cursor + 140)], outline=(2, 122, 72), width=3)

# Summary Card
y_box = y_cursor + panel_h + 35
draw89.rectangle([(pad, y_box), (canvas_w - pad, canvas_h - pad)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
draw89.text((pad + 15, y_box + 10), "Audit Findings & Form Validation Impact:", fill=(180, 35, 24), font=font_sec)
draw89.text((pad + 20, y_box + 35), "1. Frequency Premature Selection: Live UI hardcodes 'Weekly' by default. Figma specifies an unselected placeholder 'Select ∨' requiring intentional user choice.", fill=(180, 35, 24), font=font_box)
draw89.text((pad + 20, y_box + 58), "2. Deduct Amount Pre-fill: Live UI pre-populates numeric input with '0', bypassing required field validation and risking inadvertent zero-day deduction submissions.", fill=(180, 35, 24), font=font_box)
draw89.text((pad + 20, y_box + 81), "3. Form Validation Bypass: Unset defaults in Figma ensure administrators deliberately configure both deduction frequency and deduction day values.", fill=(180, 35, 24), font=font_box)

out89 = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_grace_period_hardcoded_defaults.png"
canvas89.save(out89, quality=95)
print("Saved UI-DEFECT-89 evidence at:", out89)

# -------------------------------------------------------------
# 3. Defect 90: Policy Name Placeholders (Arabic & English)
# -------------------------------------------------------------
# Crop top section with Policy Name fields:
# In act: y: 80 to 280, x: 20 to 650
crop_name_act = img_act.crop((20, 80, 650, 280))
# In exp: y: 110 to 280, x: 10 to 470
crop_name_exp = img_exp.crop((10, 110, 470, 280))

h_n_act = int(crop_name_act.height * (target_w / crop_name_act.width))
crop_name_act = crop_name_act.resize((target_w, h_n_act), Image.Resampling.LANCZOS)
h_n_exp = int(crop_name_exp.height * (target_w / crop_name_exp.width))
crop_name_exp = crop_name_exp.resize((target_w, h_n_exp), Image.Resampling.LANCZOS)

panel_h = max(h_n_act, h_n_exp)
canvas_h = pad + hdr_h + panel_h + 30 + 140 + pad

canvas90 = Image.new("RGB", (canvas_w, canvas_h), (255, 255, 255))
draw90 = ImageDraw.Draw(canvas90)

draw90.rectangle([(pad, pad), (canvas_w - pad, pad + hdr_h - 10)], fill=(245, 247, 250), outline=(208, 213, 221), width=1)
draw90.text((pad + 15, pad + 10), "UI-DEFECT-90: Grace Period - Policy Name Input Placeholders Inconsistent vs Figma", fill=(16, 24, 40), font=font_title)
draw90.text((pad + 15, pad + 38), "Live Portal sp.dev.zoolwork.com vs Approved Figma V2 Specification (V2_Scheduler & Policy - Node 500-53768)", fill=(71, 84, 103), font=font_sub)

y_cursor = pad + hdr_h

# Actual Panel (Left)
draw90.rectangle([(pad, y_cursor), (pad + target_w, y_cursor + 24)], fill=(254, 243, 242))
draw90.text((pad + 10, y_cursor + 4), "[ACTUAL PORTAL] Missing Arabic Placeholder | Extra English Placeholder", fill=(180, 35, 24), font=font_sec)
canvas90.paste(crop_name_act, (pad, y_cursor + 28))
# Highlight Arabic input (empty) and English input
draw90.rectangle([(pad + 120, y_cursor + 115), (pad + target_w - 20, y_cursor + 160)], outline=(220, 38, 38), width=3)

# Expected Panel (Right)
draw90.rectangle([(x_exp, y_cursor), (x_exp + target_w, y_cursor + 24)], fill=(236, 253, 243))
draw90.text((x_exp + 10, y_cursor + 4), "[EXPECTED FIGMA V2] Arabic Placeholder 'Al-Iskan' Specified", fill=(2, 122, 72), font=font_sec)
canvas90.paste(crop_name_exp, (x_exp, y_cursor + 28))
# Highlight Arabic placeholder in expected
draw90.rectangle([(x_exp + 120, y_cursor + 115), (x_exp + target_w - 20, y_cursor + 160)], outline=(2, 122, 72), width=3)

# Summary Card
y_box = y_cursor + panel_h + 35
draw90.rectangle([(pad, y_box), (canvas_w - pad, canvas_h - pad)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
draw90.text((pad + 15, y_box + 10), "Audit Findings & Design Fidelity Discrepancies:", fill=(180, 35, 24), font=font_sec)
draw90.text((pad + 20, y_box + 35), "1. Missing Arabic Placeholder: In Figma V2, the Arabic Name input displays designated placeholder text 'Al-Iskan' (Housing). Live UI leaves the field completely blank.", fill=(180, 35, 24), font=font_box)
draw90.text((pad + 20, y_box + 58), "2. English Placeholder Discrepancy: Live UI displays 'Enter policy name' whereas Figma specifies a clean input field with no placeholder text.", fill=(180, 35, 24), font=font_box)
draw90.text((pad + 20, y_box + 81), "3. Cross-Module Inconsistency: Mirrors the placeholder discrepancies identified in Overtime Policy (UI-DEFECT-72) and Break Policy.", fill=(180, 35, 24), font=font_box)

out90 = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_grace_period_placeholders.png"
canvas90.save(out90, quality=95)
print("Saved UI-DEFECT-90 evidence at:", out90)
