import os
from PIL import Image, ImageDraw, ImageFont

src_img = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795067125430_ef960cf6.jpg'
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
d_act.text((12, 5), 'ACTUAL BUG: Toggle Switch Flickering & Incomplete Copy First Day (06:00 PM Not Copied)', fill='white', font=font_title)

# Callout 1: Copy button
draw_callout(d_act, [550, 25, 820, 85], '1. \"Copy first day to all working days\" Triggered', 'red', text_above=False)

# Callout 2: Mon Source row
draw_callout(d_act, [330, 135, 600, 185], '2. First Day Source: 09:00 AM to 06:00 PM (2nd & 4th only)', 'red', text_above=True)

# Callout 3: Failed timing copy on Tue-Sun
draw_callout(d_act, [470, 205, 600, 500], '3. BROKEN COPY: End Time Not Copied! Still 05:00 PM on all days', 'red', text_above=False)

# Callout 4: Toggle switch flicker
draw_callout(d_act, [50, 130, 120, 500], '4. Toggle Switches Flicker on/off immediately (Not Static - Missing trackBy)', 'red', text_above=True)

act_out = os.path.join(out_dir, 'annotated_actual_copy_first_day_and_toggle_flicker.png')
im_act.save(act_out)
print('Saved actual annotated:', act_out)

# 2. EXPECTED SCREENSHOT
im_exp = Image.open(src_img).convert('RGB')
d_exp = ImageDraw.Draw(im_exp)

# Overwrite 05:00 PM with 06:00 PM on Tue-Sun in expected
for y_pos in [217, 272, 327, 382, 437, 492]:
    d_exp.rectangle([490, y_pos, 570, y_pos + 25], fill=(255, 255, 255))
    d_exp.text((495, y_pos + 4), '06:00 PM', fill=(33, 37, 41), font=font_bold)

d_exp.rectangle([0, 0, 1024, 26], fill=(0, 120, 50))
d_exp.text((12, 5), 'EXPECTED BEHAVIOR: Complete Shift Copy (06:00 PM Synced) & Static Toggle Switches', fill='white', font=font_title)

# Callout 1: Complete copy
draw_callout(d_exp, [550, 25, 820, 85], '1. Copy First Day Action Executes Full Sync', 'green', text_above=False)

# Callout 2: Full timing copied
draw_callout(d_exp, [470, 205, 600, 500], '2. EXPECTED: End Time 06:00 PM Fully Synced to All Working Days', 'green', text_above=False)

# Callout 3: Static toggles
draw_callout(d_exp, [50, 130, 120, 500], '3. Static, Stable Toggle Switch Transitions (No DOM Flickering)', 'green', text_above=True)

exp_out = os.path.join(out_dir, 'annotated_expected_copy_first_day_and_static_toggle.png')
im_exp.save(exp_out)
print('Saved expected annotated:', exp_out)
