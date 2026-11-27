# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

im = Image.open('UI Defects/screenshots/actual_holiday_modal_arabic_unlocalized_dates.png')
draw = ImageDraw.Draw(im)

# Red box around "End Date"
draw.rectangle((180, 180, 305, 218), outline='red', width=3)

# Red box around "Start Date"
draw.rectangle((370, 180, 495, 218), outline='red', width=3)

# Callout banner in the middle
callout = (80, 380, 810, 560)
draw.rectangle(callout, fill=(255, 240, 240), outline='red', width=2)

try:
    font_bold = ImageFont.truetype('arialbd.ttf', 16)
    font_reg = ImageFont.truetype('arial.ttf', 13)
except:
    font_bold = font_reg = ImageFont.load_default()

draw.text((100, 395), '🔴 DEFECT UI-DEFECT-54: Hardcoded English "Start Date" & "End Date" in Arabic Mode', fill=(180, 0, 0), font=font_bold)
draw.text((100, 430), '• Live Failure: In Arabic RTL mode, Column 3 and Column 4 headers display hardcoded English text:', fill=(40, 40, 40), font=font_reg)
draw.text((120, 455), '1. "Start Date" → Must be localized to: تاريخ البدء (or تاريخ البداية)', fill=(180, 0, 0), font=font_bold)
draw.text((120, 480), '2. "End Date" → Must be localized to: تاريخ الانتهاء (or تاريخ النهاية)', fill=(180, 0, 0), font=font_bold)
draw.text((100, 510), '• Root Cause: Angular template uses hardcoded string literals instead of translation keys (e.g. {{ "START_DATE" | translate }}).', fill=(40, 40, 40), font=font_reg)
draw.text((100, 532), '• Compliance Impact: Violates Saudi / GCC labor law portal requirement for complete Arabic localization.', fill=(40, 40, 40), font=font_reg)

# Line from End Date to callout
draw.line([(240, 218), (240, 380)], fill='red', width=2)
draw.polygon([(235, 226), (245, 226), (240, 218)], fill='red')

# Line from Start Date to callout
draw.line([(430, 218), (430, 380)], fill='red', width=2)
draw.polygon([(425, 226), (435, 226), (430, 218)], fill='red')

out_path = 'UI Defects/screenshots/annotated/annotated_actual_holiday_modal_arabic_unlocalized_dates.png'
im.save(out_path)
print(f'Saved annotated image to {out_path}')
