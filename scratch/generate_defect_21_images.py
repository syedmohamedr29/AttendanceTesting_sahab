import os
from PIL import Image, ImageDraw, ImageFont

src_img = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795067456346_4d2cee7e.png'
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
d_act.text((12, 5), 'ACTUAL BUG: Footer Layout Collapse, Text Clipping & Trailing Comma Punctuation Bug', fill='white', font=font_title)

# Callout 1: Total Duration clipped & multiline collapse
draw_callout(d_act, [15, 545, 140, 660], '1. Total Duration Layout Collapse: Text wraps into 4 rows & \"56\" is clipped', 'red', text_above=True)

# Callout 2: Day off label wrapping
draw_callout(d_act, [145, 560, 200, 630], '2. \"Day off:\" wraps to 2 lines (missing nowrap)', 'red', text_above=True)

# Callout 3: Trailing comma at end of list
draw_callout(d_act, [735, 605, 830, 645], '3. Trailing Comma \",\" at end of list instead of \".\" or clean delimiter', 'red', text_above=True)

act_out = os.path.join(out_dir, 'annotated_actual_footer_alignment_and_comma_bug.png')
im_act.save(act_out)
print('Saved actual annotated:', act_out)

# 2. EXPECTED SPECIFICATION SCREENSHOT
im_exp = Image.open(src_img).convert('RGB')
d_exp = ImageDraw.Draw(im_exp)

# Erase the entire buggy footer area and render properly formatted single-line footer
d_exp.rectangle([10, 540, 960, 660], fill=(255, 255, 255))

# Draw clean single-line footer
d_exp.text((25, 560), 'Total Duration: 56 Hrs 0 Mins', fill=(33, 37, 41), font=font_bold)
d_exp.text((260, 560), 'Day off: Mon (1st, 3rd & 5th Monday), Tue (1st, 3rd & 5th Tuesday), Wed (1st, 3rd & 5th Wednesday),', fill=(33, 37, 41), font=font)
d_exp.text((310, 582), 'Thu (1st, 3rd & 5th Thursday), Fri (1st, 3rd & 5th Friday), Sat (1st, 3rd & 5th Saturday), Sun (1st, 3rd & 5th Sunday).', fill=(33, 37, 41), font=font)

d_exp.rectangle([0, 0, 1024, 26], fill=(0, 120, 50))
d_exp.text((12, 5), 'EXPECTED BEHAVIOR: Clean Single-Line Alignment, Non-Clipping Metrics & Period (.) Ending', fill='white', font=font_title)

# Callout 1: Proper alignment
draw_callout(d_exp, [20, 550, 240, 600], '1. Total Duration on Single Line without Clipping', 'green', text_above=True)

# Callout 2: Proper punctuation with dot (.)
draw_callout(d_exp, [750, 575, 960, 610], '2. Ends with Period (.) instead of Dangling Comma (,)', 'green', text_above=False)

exp_out = os.path.join(out_dir, 'annotated_expected_footer_clean_layout.png')
im_exp.save(exp_out)
print('Saved expected annotated:', exp_out)
