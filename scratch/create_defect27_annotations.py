import os
from PIL import Image, ImageDraw, ImageFont

src_figma = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795069077015_be2b9629.jpg'
src_live = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795069156419_7a047622.png'

out_dir = r'd:/Code/Attendance Testing/UI Defects/screenshots/annotated'
os.makedirs(out_dir, exist_ok=True)

try:
    font_title = ImageFont.truetype('arialbd.ttf', 14)
    font_bold = ImageFont.truetype('arialbd.ttf', 11)
    font_small = ImageFont.truetype('arial.ttf', 10)
except Exception:
    font_title = ImageFont.load_default()
    font_bold = ImageFont.load_default()
    font_small = ImageFont.load_default()

def draw_callout(draw, box, label, subtext, color='#EF4444', text_above=True, width=1024, height=768):
    draw.rectangle(box, outline=color, width=3)
    tb = draw.textbbox((0, 0), label, font=font_bold)
    tw = tb[2] - tb[0]
    th = tb[3] - tb[1]
    
    box_w = max(tw + 20, 290)
    if text_above:
        ty1 = max(30, box[1] - 34)
        ty2 = box[1] - 2
        tx1 = max(10, box[0] - 20)
        tx2 = min(width - 10, tx1 + box_w)
    else:
        ty1 = box[3] + 2
        ty2 = min(height - 5, box[3] + 34)
        tx1 = max(10, box[0] - 20)
        tx2 = min(width - 10, tx1 + box_w)
        
    draw.rectangle([tx1, ty1, tx2, ty2], fill='#FEE2E2' if color == '#EF4444' else '#DCFCE7', outline=color, width=1)
    draw.text((tx1 + 6, ty1 + 3), label, fill='#B91C1C' if color == '#EF4444' else '#065F46', font=font_bold)
    draw.text((tx1 + 6, ty1 + 17), subtext, fill='#7F1D1D' if color == '#EF4444' else '#047857', font=font_small)

# ----------------------------------------------------
# 1. ANNOTATE ACTUAL (Live UI)
# ----------------------------------------------------
im_act = Image.open(src_live).convert('RGB')
w_act, h_act = im_act.size
draw_act = ImageDraw.Draw(im_act)

draw_act.rectangle([0, 0, w_act, 28], fill='#DC2626')
draw_act.text((15, 6), 'ACTUAL DEFECT: Inconsistent Toast Notification Title & Copy ("Success / Schedule created!")', fill='#FFFFFF', font=font_title)

# Toast is around x=690..950, y=90..190
draw_callout(draw_act, [690, 95, 955, 195], 'DEFECT: Generic Title & Inconsistent Terminology', 'Actual: "Success / Schedule created!" | Expected: "Shift created successfully"', color='#EF4444', text_above=False, width=w_act, height=h_act)

out_act = os.path.join(out_dir, 'annotated_actual_toast_message_inconsistency.png')
im_act.save(out_act)
print('Saved actual annotated:', out_act)

# ----------------------------------------------------
# 2. ANNOTATE EXPECTED (Figma V2)
# ----------------------------------------------------
im_exp = Image.open(src_figma).convert('RGB')
w_exp, h_exp = im_exp.size
draw_exp = ImageDraw.Draw(im_exp)

draw_exp.rectangle([0, 0, w_exp, 28], fill='#059669')
draw_exp.text((15, 6), 'EXPECTED FIGMA V2: Professional Toast Copy ("Shift created successfully / Shift has been created...")', fill='#FFFFFF', font=font_title)

# Toast is around x=670..945, y=70..165
draw_callout(draw_exp, [670, 75, 945, 165], 'FIGMA V2 SPECIFICATION: Consistent Shift Terminology', 'Title: "Shift created successfully" | Body: "Shift has been created successfully"', color='#10B981', text_above=False, width=w_exp, height=h_exp)

out_exp = os.path.join(out_dir, 'annotated_expected_toast_message_figma.png')
im_exp.save(out_exp)
print('Saved expected annotated:', out_exp)
