# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

img_path = 'UI Defects/screenshots/actual_add_holiday_modal_missing_arabic.png'
im = Image.open(img_path).convert('RGB')
draw = ImageDraw.Draw(im)

# Input box coordinates:
# Header: Holiday Name at ~ (315, 185)
# Input box: ~ (314, 226) to (428, 276)
box = (312, 224, 430, 278)
draw.rectangle(box, outline='red', width=3)

# Draw red callout banner below or to the side
banner_box = (312, 340, 880, 490)
draw.rectangle(banner_box, fill=(255, 240, 240), outline='red', width=2)

try:
    font_bold = ImageFont.truetype('arialbd.ttf', 16)
    font_reg = ImageFont.truetype('arial.ttf', 14)
except:
    font_bold = font_reg = ImageFont.load_default()

draw.text((325, 350), '🔴 DEFECT UI-DEFECT-48: Missing Arabic Holiday Name Input & Placeholder', fill=(180, 0, 0), font=font_bold)
draw.text((325, 380), '• UI Gap: Modal only displays a single English input ("Holiday Name" with "e.g. New year").', fill=(40, 40, 40), font=font_reg)
draw.text((325, 405), '• Missing Arabic Field: No input or placeholder for Arabic Holiday Name (اسم العطلة).', fill=(40, 40, 40), font=font_reg)
draw.text((325, 430), '• API Model Breach: Backend expects {"holidayName": {"en": string, "ar": string}}.', fill=(40, 40, 40), font=font_reg)
draw.text((325, 455), '• Impact: Arabic portal displays blank/English fallback names, failing GCC bilingual compliance.', fill=(40, 40, 40), font=font_reg)

# Draw red arrow from banner to input box
draw.line([(370, 340), (370, 280)], fill='red', width=2)
# arrow head
draw.polygon([(365, 288), (375, 288), (370, 278)], fill='red')

out_path = 'UI Defects/screenshots/annotated/annotated_actual_add_holiday_missing_arabic_name.png'
im.save(out_path)
print(f'Annotated image saved successfully to {out_path}!')
