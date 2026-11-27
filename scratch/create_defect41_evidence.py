# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

src_actual = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795089387384_41c4b144.jpg'
src_figma = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795089398762_80eb57c4.png'

out_dir = 'D:/Code/Attendance Testing/UI Defects/screenshots/annotated'
act_out = os.path.join(out_dir, 'annotated_actual_edit_shift_ui_and_labels_mismatch.png')
exp_out = os.path.join(out_dir, 'annotated_expected_edit_shift_figma_v2.png')

try:
    font_bold = ImageFont.truetype("arialbd.ttf", 15)
    font_sub = ImageFont.truetype("arial.ttf", 12)
    font_code = ImageFont.truetype("consola.ttf", 11)
except:
    font_bold = ImageFont.load_default()
    font_sub = ImageFont.load_default()
    font_code = ImageFont.load_default()

# --- 1. ACTUAL SCREENSHOT (RED-LINE ANNOTATED) ---
base_act = Image.open(src_actual).convert("RGBA")
w_act, h_act = base_act.size
act_img = base_act.copy()
draw_act = ImageDraw.Draw(act_img)

# 1. 'EditShift' Title without space
draw_act.rectangle([(60, 65), (140, 92)], outline=(220, 38, 38, 255), width=3)
draw_act.rectangle([(60, 40), (280, 65)], fill=(220, 38, 38, 255))
draw_act.text((65, 45), "1. TITLE TYPO: 'EditShift' (No Space)", fill=(255, 255, 255, 255), font=font_bold)

# 2. 'Name' and 'Code' Labels (should be Work Template Name/Code)
draw_act.rectangle([(75, 160), (120, 180)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(475, 160), (515, 180)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(75, 135), (420, 160)], fill=(220, 38, 38, 255))
draw_act.text((80, 140), "2. WRONG LABELS: 'Name' & 'Code'", fill=(255, 255, 255, 255), font=font_bold)

# 3. Missing helper text under Code
draw_act.rectangle([(475, 215), (665, 235)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(475, 238), (820, 263)], fill=(220, 38, 38, 255))
draw_act.text((480, 243), "3. MISSING: 'The code cannot be changed...'", fill=(255, 255, 255, 255), font=font_bold)

# 4. Wrong Shift Type Icons and Subtitles (Flexible: Sun icon, Split: <> icon)
draw_act.rectangle([(280, 250), (465, 335)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(475, 250), (665, 335)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(280, 338), (665, 363)], fill=(220, 38, 38, 255))
draw_act.text((285, 343), "4. WRONG ICONS & COPY (Sun / <> icons & legacy subtitles)", fill=(255, 255, 255, 255), font=font_bold)

# 5. Missing 'Copy first day' and 'Preview' buttons in Work Schedule card
draw_act.rectangle([(450, 395), (665, 425)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(380, 428), (665, 453)], fill=(220, 38, 38, 255))
draw_act.text((385, 433), "5. MISSING: 'Copy first day' & 'Preview'", fill=(255, 255, 255, 255), font=font_bold)

# Bottom banner for Actual
banner_h = 145
banner = Image.new("RGBA", (w_act, banner_h), (15, 23, 42, 245))
b_draw = ImageDraw.Draw(banner)
b_draw.rectangle([(0, 0), (w_act, 4)], fill=(220, 38, 38, 255))
b_draw.text((20, 10), "UI-DEFECT-41: EDIT SHIFT UI & FORM LABELS INCONSISTENCIES AGAINST FIGMA V2", fill=(248, 113, 113, 255), font=font_bold)
b_draw.text((20, 32), "• Page Header Typo: Header renders 'EditShift' with missing space between words instead of 'Edit Shift'.", fill=(254, 202, 202, 255), font=font_sub)
b_draw.text((20, 52), "• Field Labels Incorrect: Uses generic 'Name' and 'Code' instead of Figma enterprise labels 'Work Template Name' and 'Work Template Code'.", fill=(226, 232, 240, 255), font=font_code)
b_draw.text((20, 72), "• Missing Immutability Notice: Lacks helper note 'The code cannot be changed after the work template is created.' under disabled code input.", fill=(254, 202, 202, 255), font=font_code)
b_draw.text((20, 92), "• Missing Schedule Actions: 'Copy first day to all working days' action and 'Preview' button are absent from the Work Schedule card header.", fill=(226, 232, 240, 255), font=font_code)
b_draw.text((20, 112), "• Outdated Icons & Copy: Uses sun icon and code <> icon with legacy descriptions instead of Figma V2 icons and text.", fill=(203, 213, 225, 255), font=font_code)

act_img.paste(banner, (0, h_act - banner_h), banner)
act_img.convert("RGB").save(act_out, quality=95)
print("Saved actual edit shift evidence to:", act_out)

# --- 2. EXPECTED FIGMA V2 SCREENSHOT ---
base_exp = Image.open(src_figma).convert("RGBA")
w_exp, h_exp = base_exp.size
exp_img = base_exp.copy()
draw_exp = ImageDraw.Draw(exp_img)

# 1. 'Edit Shift' Title with proper space
draw_exp.rectangle([(10, 35), (85, 65)], outline=(16, 185, 129, 255), width=3)
draw_exp.rectangle([(10, 12), (220, 35)], fill=(16, 185, 129, 255))
draw_exp.text((15, 16), "1. TITLE: 'Edit Shift' (Proper Space)", fill=(255, 255, 255, 255), font=font_bold)

# 2. 'Work Template Name' & 'Work Template Code' Labels
draw_exp.rectangle([(175, 125), (280, 145)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(435, 125), (535, 145)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(175, 100), (510, 123)], fill=(16, 185, 129, 255))
draw_exp.text((180, 104), "2. LABELS: 'Work Template Name' & 'Code'", fill=(255, 255, 255, 255), font=font_bold)

# 3. Immutability Warning Note
draw_exp.rectangle([(430, 185), (550, 210)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(430, 212), (720, 235)], fill=(16, 185, 129, 255))
draw_exp.text((435, 216), "3. HELPER: 'The code cannot be changed...'", fill=(255, 255, 255, 255), font=font_bold)

# 4. Correct Icons & Subtitles (Loop & Split arrows)
draw_exp.rectangle([(340, 260), (490, 345)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(500, 260), (645, 345)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(340, 348), (645, 370)], fill=(16, 185, 129, 255))
draw_exp.text((345, 352), "4. FIGMA ICONS: Loop arrows & Split arrows", fill=(255, 255, 255, 255), font=font_bold)

# 5. 'Copy first day' & 'Preview' Action Buttons
draw_exp.rectangle([(470, 400), (670, 440)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(470, 375), (670, 398)], fill=(16, 185, 129, 255))
draw_exp.text((475, 379), "5. ACTIONS: 'Copy first day' & 'Preview'", fill=(255, 255, 255, 255), font=font_bold)

# Bottom banner for Expected
exp_banner = Image.new("RGBA", (w_exp, banner_h), (15, 23, 42, 245))
eb_draw = ImageDraw.Draw(exp_banner)
eb_draw.rectangle([(0, 0), (w_exp, 4)], fill=(16, 185, 129, 255))
eb_draw.text((20, 10), "FIGMA V2 SPECIFICATION: EDIT SHIFT FORM & LABELS DESIGN STANDARDS", fill=(52, 211, 153, 255), font=font_bold)
eb_draw.text((20, 32), "• Page Title: Must render 'Edit Shift' with standard whitespace separation and 'V1.73' version indicator.", fill=(226, 232, 240, 255), font=font_sub)
eb_draw.text((20, 52), "• Form Labels: Full enterprise titles 'Work Template Name' and 'Work Template Code' must be used instead of short labels.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 72), "• Code Immutability Helper: Display explanatory note 'The code cannot be changed after the work template is created.' under disabled code field.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 92), "• Work Schedule Actions: Card header must provide 'Copy first day to all working days' link and 'Preview' modal trigger.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 112), "• Shift Type Visuals: Use refresh loop icon for Flexible and split fork arrows for Split Shift with updated explanatory copy.", fill=(203, 213, 225, 255), font=font_code)

exp_img.paste(exp_banner, (0, h_exp - banner_h), exp_banner)
exp_img.convert("RGB").save(exp_out, quality=95)
print("Saved expected edit shift figma evidence to:", exp_out)
