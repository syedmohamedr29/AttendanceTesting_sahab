import os
from PIL import Image, ImageDraw, ImageFont

f_actual = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795068312344_62d8e64a.png'
f_expected = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795068272299_50921269.png'

out_dir = r'd:/Code/Attendance Testing/UI Defects/screenshots/annotated'
os.makedirs(out_dir, exist_ok=True)

try:
    font_title = ImageFont.truetype('arialbd.ttf', 14)
    font_bold = ImageFont.truetype('arialbd.ttf', 12)
    font_small = ImageFont.truetype('arial.ttf', 11)
except Exception:
    font_title = ImageFont.load_default()
    font_bold = ImageFont.load_default()
    font_small = ImageFont.load_default()

# ----------------------------------------------------
# 1. ANNOTATE ACTUAL (Live UI)
# ----------------------------------------------------
im_act = Image.open(f_actual).convert('RGB')
draw_act = ImageDraw.Draw(im_act)

# Header banner
draw_act.rectangle([0, 0, im_act.width, 32], fill='#DC2626')
draw_act.text((15, 7), 'ACTUAL LIVE UI (DEFECT): Missing Alternating Summary Row & Missing Schedule Notification Banner', fill='#FFFFFF', font=font_title)

# Defect 1: Summary Card Missing Alternating Row
# Summary Card coordinates: x ~740..960, y ~110..270
draw_act.rectangle([740, 230, 960, 265], outline='#EF4444', width=3)
draw_act.rectangle([740, 268, 960, 310], fill='#FEE2E2', outline='#EF4444', width=1)
draw_act.text((745, 272), 'DEFECT: Missing \"Alternating\" Row', fill='#B91C1C', font=font_bold)
draw_act.text((745, 290), 'Summary card omits alternating recurrence metadata', fill='#7F1D1D', font=font_small)

# Defect 2: Work Schedule Missing Notification Banner Card & Redundant Legacy Footer
draw_act.rectangle([35, 470, 735, 565], outline='#EF4444', width=3)
draw_act.rectangle([35, 425, 620, 467], fill='#FEE2E2', outline='#EF4444', width=1)
draw_act.text((40, 428), 'DEFECT: Missing Recurrence Notification Banner Card', fill='#B91C1C', font=font_bold)
draw_act.text((40, 447), 'No [Calendar Icon] explanation card; retains broken legacy footer toolbar', fill='#7F1D1D', font=font_small)

out_actual = os.path.join(out_dir, 'annotated_actual_missing_alternating_and_banner.png')
im_act.save(out_actual)
print('Saved actual annotated:', out_actual)

# ----------------------------------------------------
# 2. ANNOTATE EXPECTED (Figma V2)
# ----------------------------------------------------
im_exp = Image.open(f_expected).convert('RGB')
draw_exp = ImageDraw.Draw(im_exp)

# Header banner
draw_exp.rectangle([0, 0, im_exp.width, 32], fill='#059669')
draw_exp.text((15, 7), 'EXPECTED FIGMA V2: Contextual \"Alternating\" Summary Row + Schedule Notification Banner', fill='#FFFFFF', font=font_title)

# Expected 1: Summary card "Alternating" row
# In figma, Summary card alternating row is around x=580..845, y=175..215
draw_exp.rectangle([580, 175, 845, 218], outline='#10B981', width=3)
draw_exp.rectangle([580, 220, 845, 258], fill='#DCFCE7', outline='#10B981', width=1)
draw_exp.text((585, 223), 'FIGMA V2: Dynamic \"Alternating\" Row', fill='#065F46', font=font_bold)
draw_exp.text((585, 240), 'Sat · 2nd and 4th formatted with clean right alignment', fill='#047857', font=font_small)

# Expected 2: Work Schedule Notification Banner Card
# Banner is around x=45, y=665, w=590, h=50
draw_exp.rectangle([45, 665, 630, 715], outline='#10B981', width=3)
draw_exp.rectangle([45, 718, 630, 755], fill='#DCFCE7', outline='#10B981', width=1)
draw_exp.text((50, 721), 'FIGMA V2: Informational Notification Banner Card', fill='#065F46', font=font_bold)
draw_exp.text((50, 738), '[Calendar] Saturday: 2nd and 4th week of the month — off on remaining', fill='#047857', font=font_small)

out_expected = os.path.join(out_dir, 'annotated_expected_alternating_summary_and_banner.png')
im_exp.save(out_expected)
print('Saved expected annotated:', out_expected)
