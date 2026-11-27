import os
from PIL import Image, ImageDraw, ImageFont

actual_src = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795066592418_fe91a3ce.png'
figma_src = r'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795066598890_21e4cdbe.png'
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

# 1. ACTUAL LIVE UI ANNOTATION
im1 = Image.open(actual_src).convert('RGB')
d1 = ImageDraw.Draw(im1)

d1.rectangle([0, 0, 1024, 26], fill=(180, 0, 0))
d1.text((12, 5), 'ACTUAL LIVE UI: Work Schedule · Fixed (Multiple Component & Spec Mismatches)', fill='white', font=font_title)

# Callout 1: Preview button
draw_callout(d1, [865, 35, 960, 85], '1. Extraneous Preview Button (Not in Figma V2)', 'red', text_above=False)

# Callout 2: Missing calendar icon
draw_callout(d1, [155, 150, 335, 220], '2. Missing Calendar Icon in Recurrence Dropdown', 'red', text_above=True)

# Callout 3: Hardcoded 12:00 AM defaults
draw_callout(d1, [345, 150, 635, 220], '3. Defaults to 12:00 AM (Expected placeholder --:-- --)', 'red', text_above=True)

# Callout 4: Duration 0h 00m
draw_callout(d1, [880, 160, 955, 210], '4. Shows 0h 00m (Expected clean dash -)', 'red', text_above=True)

# Callout 5: Day order & weekend
draw_callout(d1, [45, 150, 135, 530], '5. Western Week (Mon-start, Sat/Sun off)', 'red', text_above=False)

# Callout 6: Redundant footer bar
draw_callout(d1, [25, 570, 590, 620], '6. Redundant Footer Bar (Duplicates Summary Card, Not in Figma)', 'red', text_above=True)

act_out = os.path.join(out_dir, 'annotated_actual_work_schedule_fixed.png')
im1.save(act_out)
print('Saved:', act_out)

# 2. EXPECTED FIGMA V2 ANNOTATION
im2 = Image.open(figma_src).convert('RGB')
d2 = ImageDraw.Draw(im2)

d2.rectangle([0, 0, 1024, 26], fill=(0, 120, 50))
d2.text((12, 5), 'EXPECTED FIGMA V2: Work Schedule · Fixed (Clean Layout & GCC Aligned)', fill='white', font=font_title)

# Callout 1: Clean header (no preview button)
draw_callout(d2, [600, 75, 715, 120], '1. Clean Header (No Preview Button)', 'green', text_above=True)

# Callout 2: Dropdown with calendar icon
draw_callout(d2, [150, 185, 300, 240], '2. Calendar Prefix Icon Present [Every Week]', 'green', text_above=True)

# Callout 3: Clean placeholder --:-- --
draw_callout(d2, [330, 185, 580, 240], '3. Empty Time Placeholder [--:-- -- to --:-- --]', 'green', text_above=True)

# Callout 4: Clean dash placeholder
draw_callout(d2, [660, 190, 705, 235], '4. Clean Dash [-] for Unset Duration', 'green', text_above=True)

# Callout 5: GCC Work Week
draw_callout(d2, [65, 185, 140, 540], '5. GCC Week (Sun-start, Fri/Sat Weekly Off)', 'green', text_above=False)

# Callout 6: No footer bar
draw_callout(d2, [40, 560, 700, 615], '6. Clean Card Bottom (No Duplicate Metrics Footer)', 'green', text_above=True)

fig_out = os.path.join(out_dir, 'annotated_expected_work_schedule_fixed.png')
im2.save(fig_out)
print('Saved:', fig_out)
