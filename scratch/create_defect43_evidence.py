# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

src_actual = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795089800146_be55c46f.png'
out_dir = 'D:/Code/Attendance Testing/UI Defects/screenshots/annotated'
act_out = os.path.join(out_dir, 'annotated_actual_version_history_duplicate_stacked_headers.png')
exp_out = os.path.join(out_dir, 'annotated_expected_version_history_clean_single_header.png')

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

# 1. Red highlight on Top Header (Parent Calendar Shell)
draw_act.rectangle([(40, 70), (980, 230)], outline=(220, 38, 38, 255), width=3)
draw_act.rectangle([(40, 45), (550, 70)], fill=(220, 38, 38, 255))
draw_act.text((45, 50), "1. STUCK PARENT HEADER: 'Calendar' Shell & Tabs", fill=(255, 255, 255, 255), font=font_bold)

# 2. Red highlight on Top Right Topbar 1
draw_act.rectangle([(850, 105), (980, 150)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(630, 80), (980, 105)], fill=(220, 38, 38, 255))
draw_act.text((635, 85), "Duplicate Topbar 1: 'V1.73' + Icons", fill=(255, 255, 255, 255), font=font_bold)

# 3. Red highlight on Second Header (Child Version History Shell)
draw_act.rectangle([(40, 270), (980, 385)], outline=(220, 38, 38, 255), width=3)
draw_act.rectangle([(40, 245), (550, 270)], fill=(220, 38, 38, 255))
draw_act.text((45, 250), "2. DUPLICATE CHILD HEADER: 'Version History'", fill=(255, 255, 255, 255), font=font_bold)

# 4. Red highlight on Top Right Topbar 2
draw_act.rectangle([(830, 320), (965, 365)], outline=(220, 38, 38, 255), width=2)
draw_act.rectangle([(630, 295), (965, 320)], fill=(220, 38, 38, 255))
draw_act.text((635, 300), "Duplicate Topbar 2: 'V1.73' + Icons", fill=(255, 255, 255, 255), font=font_bold)

# Bottom banner for Actual
banner_h = 145
banner = Image.new("RGBA", (w_act, banner_h), (15, 23, 42, 245))
b_draw = ImageDraw.Draw(banner)
b_draw.rectangle([(0, 0), (w_act, 4)], fill=(220, 38, 38, 255))
b_draw.text((20, 10), "UI-DEFECT-43: ROUTING BUG - DUPLICATE STACKED HEADERS & TOPBARS ON VERSION HISTORY NAVIGATION", fill=(248, 113, 113, 255), font=font_bold)
b_draw.text((20, 32), "• SPA Router Outlet Leak: Navigating from Calendar Card ('⋮' -> 'Version History') fails to unmount the parent Calendar header shell.", fill=(254, 202, 202, 255), font=font_sub)
b_draw.text((20, 52), "• Double Header Stacking: Both 'Calendar' (with tabs) and 'Version History' headers render simultaneously on the same screen.", fill=(226, 232, 240, 255), font=font_code)
b_draw.text((20, 72), "• Duplicate Topbars: System version 'V1.73', notification bell, language globe, and user avatar are duplicated twice in the viewport.", fill=(254, 202, 202, 255), font=font_code)
b_draw.text((20, 92), "• Lifecycle Anomaly: Occurs strictly on client-side router navigation; hard page refresh (F5) unmounts parent and loads normally.", fill=(226, 232, 240, 255), font=font_code)
b_draw.text((20, 112), "• Root Cause: Improper Angular route hierarchy (nested inside CalendarComponent outlet rather than standalone sibling feature route).", fill=(203, 213, 225, 255), font=font_code)

act_img.paste(banner, (0, h_act - banner_h), banner)
act_img.convert("RGB").save(act_out, quality=95)
print("Saved actual defect 43 evidence to:", act_out)

# --- 2. EXPECTED SCREENSHOT ---
# For expected: take the Version History section (from y=260 downwards) and place it at y=60, removing the stuck Calendar header!
exp_img = Image.new("RGBA", (w_act, h_act), (248, 250, 252, 255))

# Crop the clean Version History section: y=270 to y=650
vh_crop = base_act.crop((0, 270, w_act, h_act - 100))
# Paste it near the top (y=70)
exp_img.paste(vh_crop, (0, 70))

draw_exp = ImageDraw.Draw(exp_img)

# Add green highlight around the clean single header
draw_exp.rectangle([(40, 70), (980, 170)], outline=(16, 185, 129, 255), width=3)
draw_exp.rectangle([(40, 45), (550, 70)], fill=(16, 185, 129, 255))
draw_exp.text((45, 50), "EXPECTED: CLEAN SINGLE VERSION HISTORY HEADER", fill=(255, 255, 255, 255), font=font_bold)

draw_exp.rectangle([(830, 110), (965, 155)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(640, 85), (965, 110)], fill=(16, 185, 129, 255))
draw_exp.text((645, 90), "Single Topbar: 'V1.73' + Icons", fill=(255, 255, 255, 255), font=font_bold)

# Bottom banner for Expected
exp_banner = Image.new("RGBA", (w_act, banner_h), (15, 23, 42, 245))
eb_draw = ImageDraw.Draw(exp_banner)
eb_draw.rectangle([(0, 0), (w_act, 4)], fill=(16, 185, 129, 255))
eb_draw.text((20, 10), "FIGMA V2 SPECIFICATION: CLEAN ROUTER NAVIGATION & SINGLE HEADER SHELL", fill=(52, 211, 153, 255), font=font_bold)
eb_draw.text((20, 32), "• Route Decoupling: Version History route must be configured as a standalone feature page or cleanly replace parent calendar outlet.", fill=(226, 232, 240, 255), font=font_sub)
eb_draw.text((20, 52), "• Single Header Guarantee: Navigating to '/version-history' must cleanly tear down parent 'Calendar' title, subtitle, and tabs.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 72), "• Single Topbar Shell: Only one system version 'V1.73' and utility icon bar must render at the root layout header.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 92), "• Consistent Behavior: UI display must be identical whether arrived at via in-app router navigation or direct URL hard refresh.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 112), "• Adheres to Angular routing best practices and Figma V2 layout component architecture.", fill=(203, 213, 225, 255), font=font_code)

exp_img.paste(exp_banner, (0, h_act - banner_h), exp_banner)
exp_img.convert("RGB").save(exp_out, quality=95)
print("Saved expected defect 43 evidence to:", exp_out)
