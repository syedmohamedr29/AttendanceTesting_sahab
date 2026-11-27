import os
from PIL import Image, ImageDraw, ImageFont

src_act = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795068114263_1b1f61c3.png'
src_exp = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795068150832_ca83c8ac.jpg'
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
im_act = Image.open(src_act).convert('RGB')
d_act = ImageDraw.Draw(im_act)

d_act.rectangle([0, 0, 1024, 26], fill=(180, 0, 0))
d_act.text((12, 5), 'ACTUAL BUG: Redundant Bottom Footer Inside Work Schedule Card (Not in Figma V2)', fill='white', font=font_title)

# Callout 1: Footer circled
draw_callout(d_act, [95, 500, 560, 580], '1. Redundant Bottom Footer: \"Total Duration... Day off...\" (Remove completely)', 'red', text_above=True)

# Callout 2: Summary Card
draw_callout(d_act, [750, 110, 930, 240], '2. Summary Card Already Tracks Totals & Days Off', 'red', text_above=True)

act_out = os.path.join(out_dir, 'annotated_actual_redundant_work_schedule_footer.png')
im_act.save(act_out)
print('Saved actual annotated:', act_out)

# 2. EXPECTED FIGMA SPECIFICATION SCREENSHOT
im_exp = Image.open(src_exp).convert('RGB')
d_exp = ImageDraw.Draw(im_exp)

d_exp.rectangle([0, 0, 1024, 26], fill=(0, 120, 50))
d_exp.text((12, 5), 'EXPECTED FIGMA V2: Clean Card Bottom Without Footer — All Metrics in Summary Card', fill='white', font=font_title)

# Callout 1: Clean card bottom
draw_callout(d_exp, [80, 580, 700, 680], '1. No Footer in Figma V2: Card terminates cleanly below last day row', 'green', text_above=True)

# Callout 2: Summary card single source of truth
draw_callout(d_exp, [720, 80, 955, 320], '2. Single Source of Truth: Total Weekly, Working Days & Days Off in Summary Card', 'green', text_above=False)

exp_out = os.path.join(out_dir, 'annotated_expected_clean_work_schedule_card_figma.png')
im_exp.save(exp_out)
print('Saved expected annotated:', exp_out)
