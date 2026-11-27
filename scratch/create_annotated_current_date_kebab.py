# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

im = Image.open('UI Defects/screenshots/actual_holiday_row_current_date_kebab_enabled.png').convert('RGB')
draw = ImageDraw.Draw(im)

try:
    font_title = ImageFont.truetype('arialbd.ttf', 15)
    font_bold = ImageFont.truetype('arialbd.ttf', 13)
    font_reg = ImageFont.truetype('arial.ttf', 12)
except:
    font_title = font_bold = font_reg = ImageFont.load_default()

# 1. Orange/Red box around Date "20 Nov 2026"
draw.rectangle((615, 345, 715, 375), outline=(230, 90, 0), width=3)
draw.text((580, 320), '📅 Current Date / Today (20 Nov 2026)', fill=(230, 90, 0), font=font_bold)

# 2. Red box around three-dot menu button
draw.rectangle((950, 340, 985, 380), outline='red', width=3)
draw.text((790, 395), '🚨 DEFECT: Three-Dot Menu ENABLED!', fill='red', font=font_bold)

# 3. Callout banner in the open space below the row
callout = (40, 420, 984, 575)
draw.rectangle(callout, fill=(255, 245, 245), outline='red', width=2)

draw.text((55, 432), '🔴 DEFECT UI-DEFECT-62: Three-Dot Menu ("⋮") Enabled on Current Date Holiday (Must Be Disabled for Past & Current Dates)', fill=(180, 0, 0), font=font_title)
draw.text((55, 460), '• Product Business Rule Mandate:', fill=(40, 40, 40), font=font_bold)
draw.text((75, 478), '1. Past Holidays (< Today) ➔ Three-Dot Menu MUST BE DISABLED', fill=(100, 100, 100), font=font_reg)
draw.text((75, 496), '2. Current Day Holidays (== Today, 20 Nov 2026) ➔ Three-Dot Menu MUST BE DISABLED (FAILED: Currently ENABLED)', fill=(180, 0, 0), font=font_bold)
draw.text((75, 514), '3. Future Holidays (> Today) ➔ Three-Dot Menu ONLY ENABLED', fill=(0, 120, 0), font=font_bold)
draw.text((55, 535), '• Root Cause: Frontend logic checks `date < today` instead of `date <= today` (`isSameOrBefore(today, \'day\')`).', fill=(40, 40, 40), font=font_reg)
draw.text((55, 553), '• Required Fix: Enforce `disabled` state on kebab button whenever `holiday.startDate <= currentDate`.', fill=(180, 0, 0), font=font_bold)

# Line connecting Date to callout
draw.line([(665, 375), (665, 420)], fill=(230, 90, 0), width=2)
# Line connecting Kebab to callout
draw.line([(967, 380), (967, 420)], fill='red', width=2)

out_path = 'UI Defects/screenshots/annotated/annotated_actual_holiday_row_current_date_kebab_enabled.png'
im.save(out_path)
print(f'Saved annotated image to {out_path} (Dimensions: {im.size})')
