import os
from PIL import Image, ImageDraw, ImageFont

src_img = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795067641373_558127a2.png'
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
d_act.text((12, 5), 'ACTUAL BUG: Unimplemented \"Preview\" Button Rendered in Work Schedule Header', fill='white', font=font_title)

# Callout 1: Preview button
draw_callout(d_act, [635, 250, 765, 360], 'DEFECT: \"Preview\" button is unimplemented & not in Figma V2 (Must be hidden)', 'red', text_above=True)

act_out = os.path.join(out_dir, 'annotated_actual_unimplemented_preview_button.png')
im_act.save(act_out)
print('Saved actual annotated:', act_out)

# 2. EXPECTED SPECIFICATION SCREENSHOT
im_exp = Image.open(src_img).convert('RGB')
d_exp = ImageDraw.Draw(im_exp)

# Erase the red circle and Preview button with clean card background
# The card background is #FFFFFF
d_exp.rectangle([620, 240, 775, 370], fill=(255, 255, 255))

d_exp.rectangle([0, 0, 1024, 26], fill=(0, 120, 50))
d_exp.text((12, 5), 'EXPECTED BEHAVIOR: Clean Work Schedule Header with \"Preview\" Button Completely Hidden', fill='white', font=font_title)

# Callout 1: Clean header
draw_callout(d_exp, [620, 260, 735, 320], 'EXPECTED: \"Preview\" Button Hidden (*ngIf=\"false\" / Removed as per Figma V2)', 'green', text_above=True)

exp_out = os.path.join(out_dir, 'annotated_expected_hidden_preview_button.png')
im_exp.save(exp_out)
print('Saved expected annotated:', exp_out)
