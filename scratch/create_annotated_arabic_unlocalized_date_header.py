# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

im = Image.open('UI Defects/screenshots/actual_holiday_table_arabic_unlocalized_date_header.png').convert('RGB')
draw = ImageDraw.Draw(im)

# Red box around "Date" column header
draw.rectangle((375, 280, 465, 310), outline='red', width=3)

# Orange box around "Nov 2026 05" (English Latin month name in Arabic locale)
draw.rectangle((350, 325, 440, 355), outline=(230, 110, 0), width=2)

# Callout banner at bottom
callout = (60, 375, 960, 530)
draw.rectangle(callout, fill=(255, 245, 245), outline='red', width=2)

try:
    font_bold = ImageFont.truetype('arialbd.ttf', 15)
    font_reg = ImageFont.truetype('arial.ttf', 12)
except:
    font_bold = font_reg = ImageFont.load_default()

draw.text((80, 388), '🔴 DEFECT UI-DEFECT-57: Holiday List Table "Date" Column Header & Cell Formats Unlocalized in Arabic Mode', fill=(180, 0, 0), font=font_bold)
draw.text((80, 418), '• Live Failure: In Arabic RTL mode (قائمة العطلات), table headers are partially localized:', fill=(40, 40, 40), font=font_reg)
draw.text((100, 438), '1. Column 1 (Date): Header displays hardcoded English "Date" instead of Arabic: التاريخ', fill=(180, 0, 0), font=font_bold)
draw.text((100, 458), '2. Cell Format: Formatted as English Latin "Nov 2026 05" instead of localized Arabic numerals/month: 05 نوفمبر 2026', fill=(180, 80, 0), font=font_bold)
draw.text((80, 485), '• Root Cause: Holiday List table header template binds raw string "Date" without i18n pipe, and date pipe lacks Arabic locale provider.', fill=(40, 40, 40), font=font_reg)
draw.text((80, 505), '• Expected per Figma V2: All table headers and date values must fully respect the selected portal locale (ar-SA).', fill=(40, 40, 40), font=font_reg)

# Line from Date to callout
draw.line([(420, 310), (420, 375)], fill='red', width=2)
draw.polygon([(415, 320), (425, 320), (420, 310)], fill='red')

out_path = 'UI Defects/screenshots/annotated/annotated_actual_holiday_table_arabic_unlocalized_date_header.png'
im.save(out_path)
print(f'Saved annotated image to {out_path}')

