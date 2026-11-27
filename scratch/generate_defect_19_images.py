import os
from PIL import Image, ImageDraw, ImageFont

src_img = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795067025723_f5aeaefd.png'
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
d_act.text((12, 5), 'ACTUAL BUG: Missing Hyphen \"-\" for Day off in Footer (Inconsistent with Summary Card)', fill='white', font=font_title)

# Callout 1: Empty day off footer
draw_callout(d_act, [180, 420, 380, 470], '1. \"Day off: \" Left Blank (Missing Hyphen \"-\" Placeholder)', 'red', text_above=True)

# Callout 2: Summary card showing hyphen
draw_callout(d_act, [730, 140, 930, 195], '2. Summary Card Correctly Displays Hyphen \"Days Off: -\"', 'red', text_above=True)

# Callout 3: Monday calculation defect
draw_callout(d_act, [250, 160, 700, 225], '3. Mon 09:00 AM - 06:00 PM shows 8h 00m (Should be 9h 00m - UI-DEFECT-18)', 'red', text_above=True)

act_out = os.path.join(out_dir, 'annotated_actual_day_off_missing_hyphen.png')
im_act.save(act_out)
print('Saved actual annotated:', act_out)

# 2. EXPECTED SCREENSHOT
im_exp = Image.open(src_img).convert('RGB')
d_exp = ImageDraw.Draw(im_exp)

# Draw hyphen '-' next to Day off:
d_exp.text((250, 425), '-', fill=(33, 37, 41), font=font_bold)

d_exp.rectangle([0, 0, 1024, 26], fill=(0, 120, 50))
d_exp.text((12, 5), 'EXPECTED SPECIFICATION: Consistent Hyphen \"-\" Placeholder When 0 Days Off Configured', fill='white', font=font_title)

# Callout 1: Consistent hyphen in footer
draw_callout(d_exp, [180, 420, 380, 470], '1. Consistent Placeholder: \"Day off: -\" When 0 Days Off', 'green', text_above=True)

# Callout 2: Summary card
draw_callout(d_exp, [730, 140, 930, 195], '2. Summary Card: \"Days Off: -\" (Consistent Design Pattern)', 'green', text_above=True)

exp_out = os.path.join(out_dir, 'annotated_expected_day_off_hyphen.png')
im_exp.save(exp_out)
print('Saved expected annotated:', exp_out)
