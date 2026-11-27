# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

src_actual = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795087597416_db3002d7.jpg'
src_figma = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795087608094_c8d93c2f.jpg'

out_dir = 'D:/Code/Attendance Testing/UI Defects/screenshots/annotated'
act_out = os.path.join(out_dir, 'annotated_actual_view_page_design_mismatch.png')
exp_out = os.path.join(out_dir, 'annotated_expected_view_page_figma_v2.png')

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

# 1. Missing Page Header Callout
draw_act.rectangle([(10, 5), (600, 35)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(10, 5), (420, 25)], fill=(220, 38, 38, 255))
draw_act.text((15, 8), "1. MISSING PAGE HEADER (← Back, 'Calendar', Subtitle)", fill=(255, 255, 255, 255), font=font_bold)

# 2. Missing Split Shift Badge Callout
draw_act.rectangle([(235, 120), (320, 148)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(235, 155), (490, 180)], fill=(220, 38, 38, 255))
draw_act.text((240, 160), "2. MISSING GREEN '[icon] Split Shift' BADGE", fill=(255, 255, 255, 255), font=font_bold)

# 3. Miscalculated Working Days Badge Callout
draw_act.rectangle([(125, 120), (230, 148)], outline=(220, 38, 38, 255), width=3)
draw_act.rectangle([(125, 88), (430, 115)], fill=(220, 38, 38, 255))
draw_act.text((130, 93), "3. WRONG COUNT: '6 working days a week'", fill=(255, 255, 255, 255), font=font_bold)

# 4. Missing Kebab Action Menu Callout
draw_act.rectangle([(900, 115), (940, 150)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(710, 85), (940, 112)], fill=(220, 38, 38, 255))
draw_act.text((715, 90), "4. MISSING '⋮' KEBAB ACTION MENU", fill=(255, 255, 255, 255), font=font_bold)

# 5. Timing Cramped 3 Lines Callout
draw_act.rectangle([(90, 290), (200, 385)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(90, 388), (340, 413)], fill=(220, 38, 38, 255))
draw_act.text((95, 393), "5. CRAMPED: 3 stacked lines per cell", fill=(255, 255, 255, 255), font=font_bold)

# 6. Flat Off Cells Callout
draw_act.rectangle([(695, 290), (930, 385)], outline=(245, 158, 11, 255), width=2)
draw_act.rectangle([(695, 388), (930, 413)], fill=(245, 158, 11, 255))
draw_act.text((700, 393), "6. FLAT: Off cells lack container cards", fill=(255, 255, 255, 255), font=font_bold)

# Bottom banner for Actual
banner_h = 145
banner = Image.new("RGBA", (w_act, banner_h), (15, 23, 42, 245))
b_draw = ImageDraw.Draw(banner)
b_draw.rectangle([(0, 0), (w_act, 4)], fill=(220, 38, 38, 255))
b_draw.text((20, 10), "UI-DEFECT-40: CALENDAR VIEW PAGE COMPREHENSIVE DESIGN MISMATCH AGAINST FIGMA V2", fill=(248, 113, 113, 255), font=font_bold)
b_draw.text((20, 32), "• Missing Page Header: Lacks '← Back' link, 'Calendar' title, and descriptive subtitle ('Calendar information provides details...').", fill=(254, 202, 202, 255), font=font_sub)
b_draw.text((20, 52), "• Card Header Inconsistencies: Missing green '[icon] Split Shift' badge, missing 3-dots action menu ('⋮'), and displays '6 working days a week' for 5 days.", fill=(226, 232, 240, 255), font=font_code)
b_draw.text((20, 72), "• Timing Typography Breakdown: Split timings are split across 3 stacked lines ('09:00-13:00 ·' / '17:00-21:00' / '8h') instead of Figma's clean single-line format.", fill=(254, 202, 202, 255), font=font_code)
b_draw.text((20, 92), "• Grid Visual Flaws: Heavy blue borders (#2563EB) create visual clutter; Off cells lack rounded container cards matching active shift cells.", fill=(226, 232, 240, 255), font=font_code)
b_draw.text((20, 112), "• Root Cause: Page layout component fails to integrate Figma V2 page shell, card header actions, and cell component templates.", fill=(203, 213, 225, 255), font=font_code)

act_img.paste(banner, (0, h_act - banner_h), banner)
act_img.convert("RGB").save(act_out, quality=95)
print("Saved actual view page mismatch evidence to:", act_out)

# --- 2. EXPECTED FIGMA V2 SCREENSHOT ---
base_exp = Image.open(src_figma).convert("RGBA")
w_exp, h_exp = base_exp.size
exp_img = base_exp.copy()
draw_exp = ImageDraw.Draw(exp_img)

# 1. Page Header Specification
draw_exp.rectangle([(5, 5), (650, 120)], outline=(16, 185, 129, 255), width=3)
draw_exp.rectangle([(5, 122), (480, 148)], fill=(16, 185, 129, 255))
draw_exp.text((10, 127), "1. FIGMA PAGE HEADER (← Back, 'Calendar', & Description)", fill=(255, 255, 255, 255), font=font_bold)

# 2. Split Shift Badge Specification
draw_exp.rectangle([(185, 255), (245, 280)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(185, 225), (420, 252)], fill=(16, 185, 129, 255))
draw_exp.text((190, 230), "2. GREEN BADGE: '[icon] Split Shift'", fill=(255, 255, 255, 255), font=font_bold)

# 3. Working Days Badge Specification
draw_exp.rectangle([(250, 255), (350, 280)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(250, 290), (520, 317)], fill=(16, 185, 129, 255))
draw_exp.text((255, 295), "3. ACCURATE: '5 working days a week'", fill=(255, 255, 255, 255), font=font_bold)

# 4. Kebab Action Menu Specification
draw_exp.rectangle([(930, 255), (945, 285)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(750, 225), (945, 252)], fill=(16, 185, 129, 255))
draw_exp.text((755, 230), "4. ACTION MENU: '⋮' Kebab Button", fill=(255, 255, 255, 255), font=font_bold)

# 5. Single-Line Timings Format Specification
draw_exp.rectangle([(190, 410), (320, 490)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(190, 380), (510, 407)], fill=(16, 185, 129, 255))
draw_exp.text((195, 385), "5. CLEAN: '08:00–12:00 · 12:01–16:00' on 1 line", fill=(255, 255, 255, 255), font=font_bold)

# 6. Styled Off Cells Specification
draw_exp.rectangle([(105, 410), (180, 490)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(105, 380), (330, 407)], fill=(16, 185, 129, 255))
draw_exp.text((110, 385), "6. SYMMETRY: Container cards for Off cells", fill=(255, 255, 255, 255), font=font_bold)

# Bottom banner for Expected
exp_banner = Image.new("RGBA", (w_exp, banner_h), (15, 23, 42, 245))
eb_draw = ImageDraw.Draw(exp_banner)
eb_draw.rectangle([(0, 0), (w_exp, 4)], fill=(16, 185, 129, 255))
eb_draw.text((20, 10), "FIGMA V2 SPECIFICATION: CALENDAR VIEW PAGE ARCHITECTURE & COMPONENT STANDARDS", fill=(52, 211, 153, 255), font=font_bold)
eb_draw.text((20, 32), "• Page Header Shell: Must render '← Back' breadcrumb, 'Calendar' title, and descriptive subtitle with divider rule.", fill=(226, 232, 240, 255), font=font_sub)
eb_draw.text((20, 52), "• Template Card Header: Renders title, shift type badge ('[icon] Split Shift'), accurate working days badge ('5 working days a week'), and action menu ('⋮').", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 72), "• Shift Timing Formatting: Renders timings on a single line ('08:00–12:00 · 12:01–16:00') with en-dash and middle dot, followed by duration ('7h 59m').", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 92), "• Grid Visual Hierarchy: Neutral subtle border (#CBD5E1) on active cards; uniform rounded rectangular containers for 'Off' day cells.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 112), "• Full Alignment with Figma V2 (Node 3702-97230) across all Calendar landing views and schedule cards.", fill=(203, 213, 225, 255), font=font_code)

exp_img.paste(exp_banner, (0, h_exp - banner_h), exp_banner)
exp_img.convert("RGB").save(exp_out, quality=95)
print("Saved expected view page figma evidence to:", exp_out)
