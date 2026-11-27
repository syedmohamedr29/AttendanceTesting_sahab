import os
from PIL import Image, ImageDraw, ImageFont

src_img1 = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795068760439_926f8156.png'
src_img2 = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795068799280_c7c0836f.png'

out_dir = r'd:/Code/Attendance Testing/UI Defects/screenshots/annotated'
os.makedirs(out_dir, exist_ok=True)

try:
    font_title = ImageFont.truetype('arialbd.ttf', 13)
    font_bold = ImageFont.truetype('arialbd.ttf', 11)
    font_small = ImageFont.truetype('arial.ttf', 10)
except Exception:
    font_title = ImageFont.load_default()
    font_bold = ImageFont.load_default()
    font_small = ImageFont.load_default()

def draw_callout(draw, box, label, subtext, color='#EF4444', text_above=True, width=800, height=800):
    draw.rectangle(box, outline=color, width=3)
    tb = draw.textbbox((0, 0), label, font=font_bold)
    tw = tb[2] - tb[0]
    th = tb[3] - tb[1]
    
    box_w = max(tw + 20, 260)
    if text_above:
        ty1 = max(28, box[1] - 32)
        ty2 = box[1] - 2
        tx1 = box[0]
        tx2 = min(width - 5, box[0] + box_w)
    else:
        ty1 = box[3] + 2
        ty2 = min(height - 5, box[3] + 32)
        tx1 = box[0]
        tx2 = min(width - 5, box[0] + box_w)
        
    draw.rectangle([tx1, ty1, tx2, ty2], fill='#FEE2E2', outline=color, width=1)
    draw.text((tx1 + 5, ty1 + 3), label, fill='#B91C1C', font=font_bold)
    draw.text((tx1 + 5, ty1 + 16), subtext, fill='#7F1D1D', font=font_small)

# ----------------------------------------------------
# 1. ANNOTATE FULL PAYLOAD
# ----------------------------------------------------
im1 = Image.open(src_img1).convert('RGB')
im_w, im_h = im1.size
draw1 = ImageDraw.Draw(im1)

# Header banner
draw1.rectangle([0, 0, im_w, 26], fill='#DC2626')
draw1.text((10, 5), 'PAYLOAD DEFECT: Extraneous tenantName & String Serialized Enums', fill='#FFFFFF', font=font_title)

# Callout 1: tenantName
draw_callout(draw1, [15, 230, 280, 340], '1. Extraneous tenantName in Body', 'Tenant must NOT be in body; passed via __tenant header', text_above=True, width=im_w)

# Callout 2: dayEnum
draw_callout(draw1, [150, 530, 300, 560], '2. dayEnum as String ("Mon")', 'Must be serialized as integer enum (1..7), not string', text_above=True, width=im_w)

# Callout 3: recurrenceOfMonth
draw_callout(draw1, [150, 580, 370, 710], '3. recurrenceOfMonth String Array', 'Passing ["First", "Second"...]; Must be integers [1, 2, 3, 4, 5]', text_above=False, width=im_w)

out1 = os.path.join(out_dir, 'annotated_actual_payload_serialization_defects.png')
im1.save(out1)
print('Saved annotated payload 1:', out1)

# ----------------------------------------------------
# 2. ANNOTATE ZOOMED DETAIL
# ----------------------------------------------------
im2 = Image.open(src_img2).convert('RGB')
im_w, im_h = im2.size
draw2 = ImageDraw.Draw(im2)

draw2.rectangle([0, 0, im_w, 26], fill='#DC2626')
draw2.text((10, 5), 'ZOOM DETAIL: String Abbreviation & String Ordinal Arrays', fill='#FFFFFF', font=font_title)

draw_callout(draw2, [100, 120, 310, 160], 'dayEnum: "Mon" -> String Error', 'Expected integer: 1 (Sunday) or corresponding day int', text_above=True, width=im_w)
draw_callout(draw2, [100, 185, 360, 420], 'recurrenceOfMonth: ["First".."Fifth"]', 'Expected integer array: [1, 2, 3, 4, 5]', text_above=False, width=im_w)

out2 = os.path.join(out_dir, 'annotated_actual_payload_enums_zoomed.png')
im2.save(out2)
print('Saved annotated payload 2:', out2)
