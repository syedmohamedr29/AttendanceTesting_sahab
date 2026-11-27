# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

im = Image.open('UI Defects/screenshots/actual_holiday_modal_end_date_not_prepopulated.png')
draw = ImageDraw.Draw(im)

# Green box around Start Date (16 Nov 20...)
draw.rectangle((505, 212, 655, 260), outline=(40, 167, 69), width=3)
# Red box around End Date (DD / M...)
draw.rectangle((705, 212, 840, 260), outline='red', width=3)

# Callout banner below
callout = (100, 360, 920, 560)
draw.rectangle(callout, fill=(255, 240, 240), outline='red', width=2)

try:
    font_bold = ImageFont.truetype('arialbd.ttf', 16)
    font_reg = ImageFont.truetype('arial.ttf', 13)
except:
    font_bold = font_reg = ImageFont.load_default()

draw.text((120, 375), '🔴 DEFECT UI-DEFECT-55: End Date Not Prepopulated When Start Date is Changed', fill=(180, 0, 0), font=font_bold)
draw.text((120, 410), '• Observed Behavior: When selecting a new Start Date (\"16 Nov 2026\"), End Date fails to auto-sync,', fill=(40, 40, 40), font=font_reg)
draw.text((140, 432), 'leaving the input blank (\"DD / M...\") despite the single-day auto-fill convention.', fill=(40, 40, 40), font=font_reg)
draw.text((120, 460), '• Reactive Binding Flaw: The (dateChange) or valueChanges subscription only fires on initial click and fails', fill=(40, 40, 40), font=font_reg)
draw.text((140, 482), 'to maintain synchronization when Start Date is edited, causing incomplete form state.', fill=(40, 40, 40), font=font_reg)
draw.text((120, 510), '• Risk of Inverted Dates: If Start Date is shifted past an existing End Date, dates become inverted (EndDate < StartDate).', fill=(180, 0, 0), font=font_reg)
draw.text((120, 532), '• Expected Fix: Bind startDate.valueChanges to automatically update endDate whenever endDate is empty or < startDate.', fill=(30, 126, 52), font=font_reg)

# Line from Start Date to callout
draw.line([(580, 260), (580, 360)], fill=(40, 167, 69), width=2)
draw.polygon([(575, 268), (585, 268), (580, 260)], fill=(40, 167, 69))

# Line from End Date to callout
draw.line([(770, 260), (770, 360)], fill='red', width=2)
draw.polygon([(765, 268), (775, 268), (770, 260)], fill='red')

out_path = 'UI Defects/screenshots/annotated/annotated_actual_holiday_modal_end_date_not_prepopulated.png'
im.save(out_path)
print(f'Saved annotated image to {out_path}')
