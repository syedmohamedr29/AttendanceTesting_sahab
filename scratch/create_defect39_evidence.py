# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

src_actual = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795087597416_db3002d7.jpg'
src_expected = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795087608094_c8d93c2f.jpg'

out_dir = 'D:/Code/Attendance Testing/UI Defects/screenshots/annotated'
act_out = os.path.join(out_dir, 'annotated_actual_split_card_wrong_days_and_missing_badge.png')
exp_out = os.path.join(out_dir, 'annotated_expected_split_card_correct_badge_and_menu.png')

try:
    font_bold = ImageFont.truetype("arialbd.ttf", 16)
    font_sub = ImageFont.truetype("arial.ttf", 13)
    font_code = ImageFont.truetype("consola.ttf", 12)
except:
    font_bold = ImageFont.load_default()
    font_sub = ImageFont.load_default()
    font_code = ImageFont.load_default()

# --- 1. ACTUAL SCREENSHOT ---
base_act = Image.open(src_actual).convert("RGBA")
w_act, h_act = base_act.size
act_img = base_act.copy()
draw_act = ImageDraw.Draw(act_img)

# Highlight "6 working days a week" badge
draw_act.rectangle([(125, 120), (235, 148)], outline=(220, 38, 38, 255), width=3)
draw_act.rectangle([(125, 90), (450, 120)], fill=(220, 38, 38, 255))
draw_act.text((130, 95), "BUG 1: WRONG COUNT ('6 working days a week')", fill=(255, 255, 255, 255), font=font_bold)

# Callout pointing to missing Split Shift badge
draw_act.rectangle([(245, 120), (320, 148)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(245, 155), (520, 185)], fill=(220, 38, 38, 255))
draw_act.text((250, 160), "BUG 2: MISSING 'Split Shift' TYPE BADGE", fill=(255, 255, 255, 255), font=font_bold)

# Callout pointing to missing 3-dots kebab menu on top right of card
draw_act.rectangle([(910, 120), (940, 150)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(710, 90), (940, 120)], fill=(220, 38, 38, 255))
draw_act.text((715, 95), "BUG 3: MISSING '⋮' KEBAB MENU", fill=(255, 255, 255, 255), font=font_bold)

# Highlight 5 working days columns (Sun to Thu)
draw_act.rectangle([(85, 240), (680, 275)], outline=(16, 185, 129, 255), width=3)
draw_act.rectangle([(85, 215), (480, 240)], fill=(16, 185, 129, 255))
draw_act.text((90, 220), "5 WORKING DAYS: SUN, MON, TUE, WED, THU (8h × 5 = 40h/wk)", fill=(255, 255, 255, 255), font=font_bold)

# Highlight 2 Off days columns (Fri and Sat)
draw_act.rectangle([(695, 240), (930, 275)], outline=(245, 158, 11, 255), width=3)
draw_act.rectangle([(695, 215), (930, 240)], fill=(245, 158, 11, 255))
draw_act.text((700, 220), "2 OFF DAYS: FRI, SAT ('Off')", fill=(255, 255, 255, 255), font=font_bold)

# Bottom banner
banner_h = 135
banner = Image.new("RGBA", (w_act, banner_h), (15, 23, 42, 245))
b_draw = ImageDraw.Draw(banner)
b_draw.rectangle([(0, 0), (w_act, 4)], fill=(220, 38, 38, 255))
b_draw.text((20, 10), "UI-DEFECT-39: CALENDAR CARD WORKING DAYS COUNT MISCALCULATION & MISSING BADGE / MENU", fill=(248, 113, 113, 255), font=font_bold)
b_draw.text((20, 34), "• Miscalculated Working Days: Badge displays '6 working days a week' when only 5 days (Sun-Thu) are active working days.", fill=(254, 202, 202, 255), font=font_sub)
b_draw.text((20, 54), "• Math verification: 5 working days × 8 hours = 40h / wk. Subtitle correctly states '40h / wk', proving exactly 5 working days exist.", fill=(226, 232, 240, 255), font=font_code)
b_draw.text((20, 74), "• Missing Shift Badge: Card header completely omits the green '[icon] Split Shift' badge specified in Figma V2.", fill=(254, 202, 202, 255), font=font_code)
b_draw.text((20, 94), "• Missing Kebab Menu: Three-dots action menu ('⋮') is omitted, blocking users from editing, duplicating, or deleting template.", fill=(254, 202, 202, 255), font=font_code)

act_img.paste(banner, (0, h_act - banner_h), banner)
act_img.convert("RGB").save(act_out, quality=95)
print("Saved actual defect 39 evidence to:", act_out)

# --- 2. EXPECTED SCREENSHOT ---
base_exp = Image.open(src_expected).convert("RGBA")
w_exp, h_exp = base_exp.size
exp_img = base_exp.copy()
draw_exp = ImageDraw.Draw(exp_img)

# Highlight green "Split Shift" badge
draw_exp.rectangle([(185, 255), (245, 280)], outline=(16, 185, 129, 255), width=3)
draw_exp.rectangle([(185, 225), (450, 255)], fill=(16, 185, 129, 255))
draw_exp.text((190, 230), "1. SHIFT TYPE BADGE: '[icon] Split Shift'", fill=(255, 255, 255, 255), font=font_bold)

# Highlight "5 working days a week" badge
draw_exp.rectangle([(250, 255), (350, 280)], outline=(16, 185, 129, 255), width=3)
draw_exp.rectangle([(250, 290), (550, 320)], fill=(16, 185, 129, 255))
draw_exp.text((255, 295), "2. ACCURATE BADGE: '5 working days a week'", fill=(255, 255, 255, 255), font=font_bold)

# Highlight 3-dots kebab menu
draw_exp.rectangle([(930, 255), (945, 285)], outline=(16, 185, 129, 255), width=3)
draw_exp.rectangle([(750, 225), (945, 255)], fill=(16, 185, 129, 255))
draw_exp.text((755, 230), "3. ACTION MENU: '⋮' Kebab Menu", fill=(255, 255, 255, 255), font=font_bold)

# Bottom banner for expected
exp_banner = Image.new("RGBA", (w_exp, banner_h), (15, 23, 42, 245))
eb_draw = ImageDraw.Draw(exp_banner)
eb_draw.rectangle([(0, 0), (w_exp, 4)], fill=(16, 185, 129, 255))
eb_draw.text((20, 10), "FIGMA V2 SPECIFICATION: FULL TEMPLATE CARD HEADER COMPONENTS & ACCURATE COUNT", fill=(52, 211, 153, 255), font=font_bold)
eb_draw.text((20, 34), "• Accurate Working Days: Badge dynamically calculates active working days (Mon-Fri = 5 working days a week).", fill=(226, 232, 240, 255), font=font_sub)
eb_draw.text((20, 54), "• Shift Type Pill: Prominent green badge '[icon] Split Shift' renders beside template title across all Split Shift templates.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 74), "• Action Kebab Menu: Three-dots ('⋮') menu button rendered on the card header to provide Edit, Duplicate, and Delete options.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 94), "• Consistent styling and metadata across Fixed, Flexible, and Split schedule cards.", fill=(203, 213, 225, 255), font=font_code)

exp_img.paste(exp_banner, (0, h_exp - banner_h), exp_banner)
exp_img.convert("RGB").save(exp_out, quality=95)
print("Saved expected defect 39 evidence to:", exp_out)
