# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

src_img = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795087149064_f28ca2cb.png'
out_dir = 'D:/Code/Attendance Testing/UI Defects/screenshots/annotated'
os.makedirs(out_dir, exist_ok=True)

act_out = os.path.join(out_dir, 'annotated_actual_arabic_somethingwentwrong_unlocalized.png')
exp_out = os.path.join(out_dir, 'annotated_expected_arabic_localized_error_toast.png')

# Fonts
try:
    font_bold = ImageFont.truetype("arialbd.ttf", 18)
    font_sub = ImageFont.truetype("arial.ttf", 14)
    font_code = ImageFont.truetype("consola.ttf", 13)
except:
    font_bold = ImageFont.load_default()
    font_sub = ImageFont.load_default()
    font_code = ImageFont.load_default()

# --- 1. ACTUAL SCREENSHOT ---
base = Image.open(src_img).convert("RGBA")
w, h = base.size
act_img = base.copy()
draw = ImageDraw.Draw(act_img)

# Red highlight around the unlocalized error toast
draw.rectangle([(715, 105), (990, 210)], outline=(220, 38, 38, 255), width=3)
draw.rectangle([(715, 75), (990, 105)], fill=(220, 38, 38, 255))
draw.text((722, 80), "BUG: UNLOCALIZED TOAST IN ARABIC UI", fill=(255, 255, 255, 255), font=font_bold)

# Callout pointing to English "Error"
draw.line([(700, 135), (745, 135)], fill=(220, 38, 38, 255), width=2)
draw.rectangle([(440, 115), (700, 155)], fill=(255, 255, 255, 240), outline=(220, 38, 38, 255), width=2)
draw.text((448, 120), "Title: English 'Error'", fill=(220, 38, 38, 255), font=font_bold)
draw.text((448, 137), "Expected Arabic: 'خطأ'", fill=(30, 41, 59, 255), font=font_sub)

# Callout pointing to PascalCase "SomethingWentWrong"
draw.line([(700, 175), (750, 175)], fill=(220, 38, 38, 255), width=2)
draw.rectangle([(390, 160), (700, 205)], fill=(255, 255, 255, 240), outline=(220, 38, 38, 255), width=2)
draw.text((398, 165), "Body: 'SomethingWentWrong'", fill=(220, 38, 38, 255), font=font_bold)
draw.text((398, 185), "Raw Developer PascalCase Leaked!", fill=(185, 28, 28, 255), font=font_sub)

# Callout on bottom action button "إضافة وردية"
draw.rectangle([(20, 940), (100, 980)], outline=(16, 185, 129, 255), width=2)

# Bottom Banner
banner_h = 130
banner = Image.new("RGBA", (w, banner_h), (15, 23, 42, 245))
b_draw = ImageDraw.Draw(banner)
b_draw.rectangle([(0, 0), (w, 4)], fill=(220, 38, 38, 255))
b_draw.text((20, 12), "UI-DEFECT-38: BACKEND API ERROR TOAST COMPLETELY UNLOCALIZED IN ARABIC MODE", fill=(248, 113, 113, 255), font=font_bold)
b_draw.text((20, 38), "• Application is running in Arabic RTL ('رواتب سحاب | إنشاء جدول العمل'), but error toast contains 0% Arabic text.", fill=(226, 232, 240, 255), font=font_sub)
b_draw.text((20, 58), "• Title is hardcoded English 'Error' instead of localized Arabic 'خطأ'.", fill=(254, 202, 202, 255), font=font_code)
b_draw.text((20, 78), "• Body leaks raw technical PascalCase code 'SomethingWentWrong' instead of friendly Arabic: 'حدث خطأ غير متوقع، يرجى المحاولة مرة أخرى'.", fill=(254, 202, 202, 255), font=font_code)
b_draw.text((20, 98), "• Triggered by UI-DEFECT-36 (Flexible Per week payload rejection HTTP 400); violates Figma V2 Arabic localization standards.", fill=(203, 213, 225, 255), font=font_code)

act_img.paste(banner, (0, h - banner_h), banner)
act_img.convert("RGB").save(act_out, quality=95)
print("Saved actual defect 38 evidence to:", act_out)

# --- 2. EXPECTED SCREENSHOT ---
exp_img = base.copy()
draw_exp = ImageDraw.Draw(exp_img)

# Cover actual toast with a localized Arabic toast
# Background toast box: #FEF2F2 with red border #F87171
toast_box = [(715, 105), (990, 210)]
draw_exp.rectangle(toast_box, fill=(254, 242, 242, 255), outline=(239, 68, 68, 255), width=2)

# Red circle with white exclamation point
draw_exp.ellipse([(950, 125), (976, 151)], fill=(239, 68, 68, 255))
draw_exp.text((960, 127), "!", fill=(255, 255, 255, 255), font=font_bold)

# Localized Arabic title and message (RTL styled)
draw_exp.text((900, 125), "خطأ", fill=(153, 27, 27, 255), font=font_bold)
draw_exp.text((735, 155), "حدث خطأ غير متوقع، يرجى المحاولة لاحقاً", fill=(185, 28, 28, 255), font=font_sub)

# Close 'x' icon on left
draw_exp.text((730, 120), "✕", fill=(153, 27, 27, 255), font=font_bold)

# Green highlight around localized toast
draw_exp.rectangle([(710, 75), (995, 215)], outline=(16, 185, 129, 255), width=3)
draw_exp.rectangle([(710, 45), (995, 75)], fill=(16, 185, 129, 255))
draw_exp.text((720, 50), "EXPECTED: FULLY LOCALIZED ARABIC TOAST", fill=(255, 255, 255, 255), font=font_bold)

# Bottom Banner for Expected
exp_banner = Image.new("RGBA", (w, banner_h), (15, 23, 42, 245))
eb_draw = ImageDraw.Draw(exp_banner)
eb_draw.rectangle([(0, 0), (w, 4)], fill=(16, 185, 129, 255))
eb_draw.text((20, 12), "FIGMA V2 SPECIFICATION: FULL ARABIC ERROR TOAST LOCALIZATION", fill=(52, 211, 153, 255), font=font_bold)
eb_draw.text((20, 38), "• Error toast header must dynamically localize to Arabic 'خطأ' when language is Arabic.", fill=(226, 232, 240, 255), font=font_sub)
eb_draw.text((20, 58), "• Toast body must present a polite, human-readable Arabic message ('حدث خطأ غير متوقع، يرجى المحاولة لاحقاً' or translated API validator message).", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 78), "• Zero technical PascalCase strings (e.g. 'SomethingWentWrong') allowed in end-user interface.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 98), "• Layout must adhere to RTL conventions with error icon on the right and dismiss button on the left.", fill=(203, 213, 225, 255), font=font_code)

exp_img.paste(exp_banner, (0, h - banner_h), exp_banner)
exp_img.convert("RGB").save(exp_out, quality=95)
print("Saved expected defect 38 evidence to:", exp_out)
