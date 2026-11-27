# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

src_img = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795089623451_4b3bdb59.png'
out_dir = 'D:/Code/Attendance Testing/UI Defects/screenshots/annotated'
act_out = os.path.join(out_dir, 'annotated_actual_version_history_arabic_unlocalized.png')
exp_out = os.path.join(out_dir, 'annotated_expected_version_history_arabic_localized.png')

try:
    font_bold = ImageFont.truetype("arialbd.ttf", 15)
    font_sub = ImageFont.truetype("arial.ttf", 12)
    font_code = ImageFont.truetype("consola.ttf", 11)
except:
    font_bold = ImageFont.load_default()
    font_sub = ImageFont.load_default()
    font_code = ImageFont.load_default()

# --- 1. ACTUAL SCREENSHOT ---
base = Image.open(src_img).convert("RGBA")
w, h = base.size
act_img = base.copy()
draw = ImageDraw.Draw(act_img)

# 1. Box around Version 3.0 English audit trail
draw.rectangle([(360, 255), (885, 282)], outline=(220, 38, 38, 255), width=2)
draw.rectangle([(360, 230), (740, 255)], fill=(220, 38, 38, 255))
draw.text((365, 235), "1. UNLOCALIZED: 'Work Type: Fixed -> Flexible...'", fill=(255, 255, 255, 255), font=font_bold)

# 2. Box around Version 2.0 English audit trail
draw.rectangle([(510, 340), (885, 368)], outline=(220, 38, 38, 255), width=2)
draw.rectangle([(510, 315), (860, 340)], fill=(220, 38, 38, 255))
draw.text((515, 320), "2. UNLOCALIZED: 'Day off: Fri-Sat -> Thu-Sat...'", fill=(255, 255, 255, 255), font=font_bold)

# 3. Box around Version 1.0 English audit trail
draw.rectangle([(760, 425), (885, 452)], outline=(220, 38, 38, 255), width=2)
draw.rectangle([(620, 400), (885, 425)], fill=(220, 38, 38, 255))
draw.text((625, 405), "3. UNLOCALIZED: 'Work template created'", fill=(255, 255, 255, 255), font=font_bold)

# 4. Box around timestamps (English month 'Nov' & 'pm')
draw.rectangle([(115, 240), (235, 450)], outline=(220, 38, 38, 255), width=2)
draw.rectangle([(115, 215), (345, 240)], fill=(220, 38, 38, 255))
draw.text((120, 220), "4. SCRAMBLED DATE: 'Nov 2026, 5:26pm 19'", fill=(255, 255, 255, 255), font=font_bold)

# Bottom banner for Actual
banner_h = 145
banner = Image.new("RGBA", (w, banner_h), (15, 23, 42, 245))
b_draw = ImageDraw.Draw(banner)
b_draw.rectangle([(0, 0), (w, 4)], fill=(220, 38, 38, 255))
b_draw.text((20, 10), "UI-DEFECT-42: VERSION HISTORY ('سجل الإصدارات') AUDIT ENTRIES & DATES COMPLETELY UNLOCALIZED", fill=(248, 113, 113, 255), font=font_bold)
b_draw.text((20, 32), "• Arabic Interface Breakdown: In Arabic RTL mode ('سجل الإصدارات'), all audit log entries are rendered in 100% hardcoded English.", fill=(254, 202, 202, 255), font=font_sub)
b_draw.text((20, 52), "• Hardcoded Description: Version 1.0 shows 'Work template created' (expected: 'تم إنشاء جدول العمل' / 'تم إنشاء قالب العمل').", fill=(226, 232, 240, 255), font=font_code)
b_draw.text((20, 72), "• Unlocalized Metadata Keys: 'Work Type:', 'Day off:', 'Timings Changed', 'Weekly hours:' bypass Arabic translation dictionaries.", fill=(254, 202, 202, 255), font=font_code)
b_draw.text((20, 92), "• English Day & Shift Names: Shift types ('Fixed', 'Flexible') and day abbreviations ('Thu', 'Fri', 'Sat', 'Sun') remain in English.", fill=(226, 232, 240, 255), font=font_code)
b_draw.text((20, 112), "• Date Formatting Flaw: Timestamps use English month 'Nov' and 'pm' with scrambled RTL syntax ('Nov 2026, 5:26pm 19').", fill=(203, 213, 225, 255), font=font_code)

act_img.paste(banner, (0, h - banner_h), banner)
act_img.convert("RGB").save(act_out, quality=95)
print("Saved actual defect 42 evidence to:", act_out)

# --- 2. EXPECTED SCREENSHOT ---
exp_img = base.copy()
draw_exp = ImageDraw.Draw(exp_img)

# Cover Version 3.0 description with localized Arabic
draw_exp.rectangle([(300, 252), (885, 285)], fill=(255, 255, 255, 255))
# Cover Version 2.0 description
draw_exp.rectangle([(300, 337), (885, 370)], fill=(255, 255, 255, 255))
# Cover Version 1.0 description
draw_exp.rectangle([(650, 422), (885, 455)], fill=(255, 255, 255, 255))
# Cover timestamps
draw_exp.rectangle([(110, 240), (240, 455)], fill=(255, 255, 255, 255))

# Draw localized Arabic text (using font_sub)
draw_exp.text((360, 260), "نوع الوردية: ثابتة ← مرنة · أيام العطلة: الخميس–السبت ← السبت–الأحد · تم تعديل الأوقات · الساعات الأسبوعية: 34 س ← 50 س", fill=(15, 23, 42, 255), font=font_sub)
draw_exp.text((430, 345), "أيام العطلة: الجمعة–السبت ← الخميس–السبت · تم تعديل الأوقات · الساعات الأسبوعية: 45 س ← 34 س", fill=(15, 23, 42, 255), font=font_sub)
draw_exp.text((760, 430), "تم إنشاء جدول العمل بنجاح", fill=(15, 23, 42, 255), font=font_sub)

# Localized timestamps
draw_exp.text((115, 247), "19 نوفمبر 2026، 5:26 م", fill=(100, 116, 139, 255), font=font_sub)
draw_exp.text((115, 332), "19 نوفمبر 2026، 5:25 م", fill=(100, 116, 139, 255), font=font_sub)
draw_exp.text((115, 417), "19 نوفمبر 2026، 5:23 م", fill=(100, 116, 139, 255), font=font_sub)

# Green callouts for expected
draw_exp.rectangle([(350, 225), (890, 287)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(350, 202), (760, 225)], fill=(16, 185, 129, 255))
draw_exp.text((355, 206), "EXPECTED: FULLY LOCALIZED ARABIC AUDIT LOG", fill=(255, 255, 255, 255), font=font_bold)

draw_exp.rectangle([(110, 218), (260, 450)], outline=(16, 185, 129, 255), width=2)
draw_exp.rectangle([(110, 195), (320, 218)], fill=(16, 185, 129, 255))
draw_exp.text((115, 199), "LOCALIZED ARABIC DATES", fill=(255, 255, 255, 255), font=font_bold)

# Bottom banner for Expected
exp_banner = Image.new("RGBA", (w, banner_h), (15, 23, 42, 245))
eb_draw = ImageDraw.Draw(exp_banner)
eb_draw.rectangle([(0, 0), (w, 4)], fill=(16, 185, 129, 255))
eb_draw.text((20, 10), "FIGMA V2 SPECIFICATION: FULL ARABIC LOCALIZATION FOR AUDIT TRAIL & VERSION HISTORY", fill=(52, 211, 153, 255), font=font_bold)
eb_draw.text((20, 32), "• Dynamic Audit Translation: All change event keys ('Work Type', 'Day off', 'Timings Changed', 'Weekly hours') must pass through i18n pipes.", fill=(226, 232, 240, 255), font=font_sub)
eb_draw.text((20, 52), "• Entity Translation: Shift archetype names ('ثابتة' / 'مرنة') and day names ('الخميس', 'الجمعة', 'السبت') must be localized in change diffs.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 72), "• Creation Message: Initial creation log must render 'تم إنشاء جدول العمل' in Arabic mode.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 92), "• Locale DatePipe: Timestamps must use Arabic date pipe ('19 نوفمبر 2026، 5:26 م') with proper RTL syntax.", fill=(226, 232, 240, 255), font=font_code)
eb_draw.text((20, 112), "• Zero unlocalized English strings permitted across the entire Arabic user journey.", fill=(203, 213, 225, 255), font=font_code)

exp_img.paste(exp_banner, (0, h - banner_h), exp_banner)
exp_img.convert("RGB").save(exp_out, quality=95)
print("Saved expected defect 42 evidence to:", exp_out)
