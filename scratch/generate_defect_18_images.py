import os
from PIL import Image, ImageDraw, ImageFont

src_img = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795066700709_64ffe27d.png'
out_dir = r'D:/Code/Attendance Testing/UI Defects/screenshots/annotated'
os.makedirs(out_dir, exist_ok=True)

try:
    font = ImageFont.truetype('arial.ttf', 13)
    font_bold = ImageFont.truetype('arialbd.ttf', 13)
    font_title = ImageFont.truetype('arialbd.ttf', 15)
except Exception:
    font = ImageFont.load_default()
    font_bold = font
    font_title = font

def draw_callout(draw, box, label, color='red', text_above=True):
    draw.rectangle(box, outline=color, width=3)
    tb = draw.textbbox((0, 0), label, font=font_bold)
    tw = tb[2] - tb[0]
    th = tb[3] - tb[1]
    
    if text_above:
        ty1 = max(0, box[1] - th - 8)
        ty2 = box[1]
        tx1 = box[0]
        tx2 = box[0] + tw + 12
    else:
        ty1 = box[3]
        ty2 = box[3] + th + 8
        tx1 = box[0]
        tx2 = box[0] + tw + 12
        
    draw.rectangle([tx1, ty1, tx2, ty2], fill=color)
    draw.text((tx1 + 6, ty1 + 4), label, fill='white', font=font_bold)

# 1. ACTUAL DEFECT SCREENSHOT
im_act = Image.open(src_img).convert('RGB')
d_act = ImageDraw.Draw(im_act)

d_act.rectangle([0, 0, 1024, 26], fill=(180, 0, 0))
d_act.text((12, 5), 'ACTUAL BUG: Time Calculation Failure on Manual Time Input (10:00 AM - 05:00 PM = 1h 00m)', fill='white', font=font_title)

# Callout 1: Time inputs
draw_callout(d_act, [345, 160, 615, 220], '1. Manual Timing Set: 10:00 AM to 05:00 PM (Span = 7 Hours)', 'red', text_above=True)

# Callout 2: Erroneous row duration
draw_callout(d_act, [840, 165, 930, 215], '2. BROKEN CALCULATION: Displays \"1h 00m\" instead of \"7h 00m\"', 'red', text_above=True)

# Callout 3: Timepicker overlay
draw_callout(d_act, [340, 230, 520, 415], '3. Timepicker Manual Input / Spinner Not Bound to Duration Recalc', 'red', text_above=False)

# Callout 4: Footer corrupted
draw_callout(d_act, [30, 540, 200, 615], '4. Corrupted Total Duration: \"1 Hrs 0 Mins\" (Expected 7 Hrs / 14 Hrs)', 'red', text_above=True)

act_out = os.path.join(out_dir, 'annotated_actual_time_calculation_bug.png')
im_act.save(act_out)
print('Saved actual annotated:', act_out)

# 2. EXPECTED CALCULATION SPECIFICATION SCREENSHOT
im_exp = Image.open(src_img).convert('RGB')
d_exp = ImageDraw.Draw(im_exp)

# Erase the erroneous "1h 00m" and replace with "7h 00m"
d_exp.rectangle([835, 170, 930, 210], fill=(255, 255, 255))
d_exp.text((850, 180), '7h 00m', fill=(33, 37, 41), font=font_bold)

# Erase footer "1 Hrs 0 Mins" and replace with "7 Hrs 0 Mins"
d_exp.rectangle([80, 555, 185, 605], fill=(255, 255, 255))
d_exp.text((88, 560), 'Total        7 Hrs 0', fill=(33, 37, 41), font=font_bold)
d_exp.text((88, 580), 'Duration: Mins', fill=(33, 37, 41), font=font_bold)

d_exp.rectangle([0, 0, 1024, 26], fill=(0, 120, 50))
d_exp.text((12, 5), 'EXPECTED BEHAVIOR: Accurate Shift Duration Calculation (10:00 AM - 05:00 PM = 7h 00m)', fill='white', font=font_title)

# Callout 1: Time inputs
draw_callout(d_exp, [345, 160, 615, 220], '1. Timing: 10:00 AM to 05:00 PM', 'green', text_above=True)

# Callout 2: Accurate row duration
draw_callout(d_exp, [840, 165, 930, 215], '2. Accurate Duration: \"7h 00m\" (7 Hours Elapsed)', 'green', text_above=True)

# Callout 3: Reactive binding
draw_callout(d_exp, [340, 230, 520, 415], '3. Timepicker & Input (ngModelChange) Reactively Recalculates', 'green', text_above=False)

# Callout 4: Footer correct
draw_callout(d_exp, [30, 540, 200, 615], '4. Correct Total Duration: \"7 Hrs 0 Mins\"', 'green', text_above=True)

exp_out = os.path.join(out_dir, 'annotated_expected_time_calculation.png')
im_exp.save(exp_out)
print('Saved expected annotated:', exp_out)
