# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

img_path = 'UI Defects/screenshots/actual_add_holiday_submit_enabled_unfilled.png'
im = Image.open(img_path).convert('RGB')
draw = ImageDraw.Draw(im)

# 1. Box around unfilled inputs:
# Name is ~ (444, 149, 545, 175)
# Type is ~ (574, 149, 675, 175)
# Start Date is ~ (707, 149, 797, 175)
# End Date is ~ (827, 149, 907, 175)
draw.rectangle((570, 145, 915, 180), outline='red', width=3)

# 2. Box around Submit button:
# Submit button is ~ (928, 553, 980, 575)
draw.rectangle((925, 550, 985, 576), outline='red', width=3)

# 3. Callout Box in the middle
callout = (450, 240, 980, 390)
draw.rectangle(callout, fill=(255, 240, 240), outline='red', width=2)

try:
    font_bold = ImageFont.truetype('arialbd.ttf', 15)
    font_reg = ImageFont.truetype('arial.ttf', 13)
except:
    font_bold = font_reg = ImageFont.load_default()

draw.text((465, 250), '🔴 DEFECT UI-DEFECT-49: Submit Button Remains Enabled on Unfilled / Incomplete Form', fill=(180, 0, 0), font=font_bold)
draw.text((465, 280), '• Mandatory Fields Empty: Type, Start Date, and End Date are blank / unselected.', fill=(40, 40, 40), font=font_reg)
draw.text((465, 305), '• Active Submit Button: Bottom-right \"Submit\" is bright blue (enabled) instead of disabled.', fill=(40, 40, 40), font=font_reg)
draw.text((465, 330), '• Expected Fix: Apply [disabled]=\"!form.valid\" until ALL mandatory inputs in all rows are valid.', fill=(40, 40, 40), font=font_reg)
draw.text((465, 355), '• UX Impact: Prevents deceptive enabled state that triggers silent failure or bad requests.', fill=(40, 40, 40), font=font_reg)

# Line from unfilled inputs to callout
draw.line([(680, 180), (680, 240)], fill='red', width=2)
draw.polygon([(675, 188), (685, 188), (680, 180)], fill='red')

# Line from callout to Submit button
draw.line([(955, 390), (955, 550)], fill='red', width=2)
draw.polygon([(950, 542), (960, 542), (955, 550)], fill='red')

out_path = 'UI Defects/screenshots/annotated/annotated_actual_add_holiday_submit_enabled_unfilled.png'
im.save(out_path)
print(f'Annotated screenshot saved to {out_path}')
