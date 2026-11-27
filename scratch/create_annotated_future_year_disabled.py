# -*- coding: utf-8 -*-
import shutil
from PIL import Image, ImageDraw, ImageFont

src = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795155892714_a631cd23.png'
dst = 'UI Defects/screenshots/actual_add_holiday_future_year_disabled.png'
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

# In im (1024, 920):
# Datepicker popup is around x=510..980, y=250..510
# Months grid (Jan..Dec) is around x=560..910, y=330..490
draw.rectangle((550, 330, 930, 490), outline='red', width=3)
draw.text((560, 305), '🚨 All Months Greyed Out & Disabled in 2027!', fill='red', font=font_bold)

# Datepicker Year header "< 2027 >" is around x=520..950, y=260..310
draw.rectangle((690, 270, 770, 305), outline=(0, 100, 220), width=2)
draw.text((780, 280), '➔ Future Year 2027', fill=(0, 100, 220), font=font_bold)

# Modal title "Add Holidays - 2026"
draw.rectangle((25, 10, 250, 40), outline=(230, 90, 0), width=2)
draw.text((260, 18), '➔ Hardcoded Current Year (2026) in Modal Context', fill=(230, 90, 0), font=font_bold)

# Callout banner at bottom in open white space (y=530..880, x=40..984)
callout = (30, 540, 994, 870)
draw.rectangle(callout, fill=(255, 245, 245), outline='red', width=2)

draw.text((50, 555), '🔴 DEFECT UI-DEFECT-63 / CRIT-DEFECT-05: Unable to Add Holidays for Future Years (Calendar Months / Dates Disabled in 2027+)', fill=(180, 0, 0), font=font_title)
draw.text((50, 585), '• Live Failure: In the "Add Holidays" datepicker, navigating forward to future year 2027 disables all 12 months (Jan through Dec).', fill=(40, 40, 40), font=font_reg)
draw.text((50, 607), '  Users and administrators CANNOT select any date or create any holidays for future years.', fill=(180, 0, 0), font=font_bold)
draw.text((50, 632), '• Critical Enterprise Planning Blocker: Corporate HR policies mandate scheduling company and statutory holidays for the upcoming year', fill=(40, 40, 40), font=font_reg)
draw.text((50, 650), '  (Y+1 = 2027) well in advance so work schedules, shift templates, rotations, and leave planning can be activated.', fill=(40, 40, 40), font=font_reg)
draw.text((50, 675), '• Landing Page Dual Failure: Switching the main Holiday List landing page dropdown from 2026 to 2027 reveals that the "+ Add Holiday" button', fill=(40, 40, 40), font=font_reg)
draw.text((50, 693), '  is completely omitted (Count: 0), leaving administrators with zero path to initialize or add future year holidays through the UI.', fill=(180, 0, 0), font=font_bold)
draw.text((50, 718), '• Backend API Parity: The backend .NET 9 API contract explicitly allows creating holidays for next year (`yearlyCalendar.year = Y+1`, Ref DOC-B-02),', fill=(40, 40, 40), font=font_reg)
draw.text((50, 736), '  proving that this is an artificial frontend datepicker clamping defect (`maxDate = 31/12/2026`).', fill=(40, 40, 40), font=font_reg)
draw.text((50, 761), '• Recommended Architectural Fix:', fill=(40, 40, 40), font=font_bold)
draw.text((70, 781), '1. Remove the restrictive `maxDate` clamping on the Datepicker to allow selection across current (2026) and future (2027) planning horizons.', fill=(0, 100, 200), font=font_reg)
draw.text((70, 803), '2. Render the "+ Add Holiday" action button on future years (e.g. 2027) on the main landing page to support next-year holiday calendar setup.', fill=(0, 100, 200), font=font_reg)
draw.text((70, 825), '3. Dynamically set modal context to the selected year (e.g. "Add Holidays - 2027" when 2027 is active).', fill=(0, 100, 200), font=font_reg)

# Line connecting months box to callout
draw.line([(740, 490), (740, 540)], fill='red', width=2)

out_path = 'UI Defects/screenshots/annotated/annotated_actual_add_holiday_future_year_disabled.png'
im.save(out_path)
print(f'Saved annotated image to {out_path} (Dimensions: {im.size})')
