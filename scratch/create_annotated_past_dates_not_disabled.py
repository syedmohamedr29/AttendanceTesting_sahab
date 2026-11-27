# -*- coding: utf-8 -*-
import shutil
from PIL import Image, ImageDraw, ImageFont

src = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795156002102_7f4a89b7.png'
dst = 'UI Defects/screenshots/actual_add_holiday_past_dates_not_disabled.png'
shutil.copyfile(src, dst)
print('Copied user image to UI Defects/screenshots!')

im = Image.open(dst).convert('RGB')
draw = ImageDraw.Draw(im)

try:
    font_title = ImageFont.truetype('arialbd.ttf', 16)
    font_bold = ImageFont.truetype('arialbd.ttf', 13)
    font_reg = ImageFont.truetype('arial.ttf', 12)
except:
    font_title = font_bold = font_reg = ImageFont.load_default()

# In im (1024, 572):
# Datepicker is around x=710..975, y=280..510
# Month grid days:
# Header "< November 2026 >" is around y=315..335, x=725..960
# Days 1 to 19 are around x=720..950, y=365..480
# Day 20 is around x=910..935, y=475..495

# 1. Red box around past dates 1..19 in datepicker
draw.rectangle((720, 365, 960, 475), outline='red', width=3)
draw.text((725, 345), '🚨 Past Days (1-19 Nov) Enabled & Selectable!', fill='red', font=font_bold)

# 2. Blue box around Day 20 (Today)
draw.rectangle((900, 475, 940, 505), outline=(0, 100, 220), width=2)
draw.text((800, 508), 'Today (20 Nov) ➔', fill=(0, 100, 220), font=font_bold)

# 3. Orange box around Left navigation arrow "<" (allows going to past months)
draw.rectangle((720, 310, 745, 335), outline=(230, 90, 0), width=2)
draw.text((640, 312), 'Past Months (<) ➔', fill=(230, 90, 0), font=font_bold)

# 4. Expand canvas at bottom for clear callout banner
header_h = im.height
banner_h = 200
total_h = header_h + banner_h + 20

canvas = Image.new('RGB', (im.width, total_h), (255, 255, 255))
canvas.paste(im, (0, 0))
draw_canvas = ImageDraw.Draw(canvas)

callout = (25, header_h + 10, im.width - 25, total_h - 10)
draw_canvas.rectangle(callout, fill=(255, 245, 245), outline='red', width=2)

draw_canvas.text((45, header_h + 20), '🔴 DEFECT UI-DEFECT-64: Datepicker Fails to Disable Past Dates & Past Months in Current Year Holiday Calendar', fill=(180, 0, 0), font=font_title)
draw_canvas.text((45, header_h + 50), '• Live Failure: In the "Add Holidays" datepicker for current year (2026), all past dates (1 to 19 Nov 2026) and previous months (Jan - Oct)', fill=(40, 40, 40), font=font_reg)
draw_canvas.text((45, header_h + 70), '  are fully enabled and selectable. The UI fails to bind a minimum selectable date (`minDate`).', fill=(180, 0, 0), font=font_bold)
draw_canvas.text((45, header_h + 95), '• Backend Rejection (Cit.Attendance:1706): When a user selects a past date and submits, the backend strictly rejects the payload:', fill=(40, 40, 40), font=font_reg)
draw_canvas.text((45, header_h + 115), '  `HTTP 400 Cit.Attendance:1706: "For current year, holiday dates must be future dates."` (Ref: Test Cases HC-DTO-68 & HC-BUS-19).', fill=(180, 0, 0), font=font_bold)
draw_canvas.text((45, header_h + 140), '• UX Defect: The UI permits picking past dates that the system cannot accept, creating user confusion and submission failures ("unable to add").', fill=(40, 40, 40), font=font_reg)
draw_canvas.text((45, header_h + 165), '• Required Fix: Enforce `[minDate]="today"` on the datepicker component for current year calendars, automatically disabling past days (1..19)', fill=(0, 100, 200), font=font_bold)
draw_canvas.text((45, header_h + 185), '  and disabling backward navigation `<` to past months, ensuring only valid future dates can be selected.', fill=(0, 100, 200), font=font_reg)

# Line connecting past dates box to callout
draw_canvas.line([(840, 475), (840, header_h + 10)], fill='red', width=2)

out_path = 'UI Defects/screenshots/annotated/annotated_actual_add_holiday_past_dates_not_disabled.png'
canvas.save(out_path)
print(f'Saved annotated image to {out_path} (Dimensions: {canvas.size})')
