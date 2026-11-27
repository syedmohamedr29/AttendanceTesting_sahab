# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

im_act = Image.open('UI Defects/screenshots/actual_add_holiday_column_labeled_name.png')
im_exp = Image.open('UI Defects/screenshots/expected_figma_column_labeled_holiday_name.png')

# In Actual: table header area is around x=25 to 920, y=140 to 280
crop_act = im_act.crop((30, 140, 920, 275))

# In Figma: table header area is around x=305 to 965, y=160 to 285
crop_exp = im_exp.crop((305, 160, 965, 285))

w_canvas = 950
h_canvas = 560
canvas = Image.new('RGB', (w_canvas, h_canvas), (255, 255, 255))
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype('arialbd.ttf', 16)
    font_bold = ImageFont.truetype('arialbd.ttf', 14)
    font_reg = ImageFont.truetype('arial.ttf', 12)
except:
    font_title = font_bold = font_reg = ImageFont.load_default()

# Top Banner
draw.rectangle((0, 0, w_canvas, 45), fill=(240, 244, 248))
draw.text((20, 12), 'UI-DEFECT-52: Holiday Creation Modal Column Header Mislabeled as "Name" Instead of "Holiday Name"', fill=(10, 37, 64), font=font_title)

# Section 1: Actual Live UI
draw.rectangle((20, 60, 930, 230), outline=(220, 53, 69), width=2, fill=(255, 250, 250))
draw.text((35, 70), '🔴 ACTUAL LIVE UI (sp.dev.zoolwork.com) — Column header displays abbreviated "Name"', fill=(180, 0, 0), font=font_bold)
crop_act_resized = crop_act.resize((860, int(crop_act.height * 860 / crop_act.width)))
canvas.paste(crop_act_resized, (35, 95))

# Red box on header "Name" in actual
draw.rectangle((50, 100, 120, 130), outline='red', width=3)
draw.text((130, 105), '← Column header is generic "Name"', fill=(180, 0, 0), font=font_bold)

# Section 2: Expected Figma Specification
draw.rectangle((20, 250, 930, 420), outline=(40, 167, 69), width=2, fill=(250, 255, 250))
draw.text((35, 260), '🟢 EXPECTED FIGMA SPECIFICATION (1 Holidays Creation - Node 9135-104238)', fill=(30, 126, 52), font=font_bold)
crop_exp_resized = crop_exp.resize((860, int(crop_exp.height * 860 / crop_exp.width)))
canvas.paste(crop_exp_resized, (35, 285))

# Green box on header "Holiday Name" in Figma
draw.rectangle((50, 290, 170, 320), outline='green', width=3)
draw.text((180, 295), '← Column header is explicitly "Holiday Name"', fill=(30, 126, 52), font=font_bold)

# Section 3: Summary Box
draw.rectangle((20, 440, 930, 540), fill=(245, 247, 250), outline=(200, 205, 215), width=1)
draw.text((35, 450), 'Summary of Discrepancies:', fill=(20, 20, 20), font=font_bold)
draw.text((35, 475), '1. Column 1 Header: Live UI renders "Name" → Figma specifies "Holiday Name" (Full contextual label).', fill=(50, 50, 50), font=font_reg)
draw.text((35, 495), '2. Column 2 Dropdown Placeholder: Live UI displays "Holiday Type" → Figma specifies "Select Type".', fill=(50, 50, 50), font=font_reg)
draw.text((35, 515), '3. Input Placeholder: Live UI displays "Holiday Name" → Figma specifies "e.g. New year".', fill=(50, 50, 50), font=font_reg)

out_path = 'UI Defects/screenshots/annotated/annotated_actual_vs_expected_holiday_name_label.png'
canvas.save(out_path)
print(f'Saved annotated comparison to {out_path}')
