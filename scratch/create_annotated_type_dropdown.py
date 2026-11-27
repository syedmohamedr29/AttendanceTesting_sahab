# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

im_act = Image.open('UI Defects/screenshots/actual_holiday_type_dropdown_placeholder.png')
im_exp = Image.open('UI Defects/screenshots/expected_figma_select_type_placeholder.png')

# Crop dropdown area in Actual: x=430 to 980, y=140 to 280
crop_act = im_act.crop((430, 140, 980, 275))

# Crop dropdown area in Figma: x=270 to 930, y=160 to 285
crop_exp = im_exp.crop((270, 160, 930, 285))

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

# Header
draw.rectangle((0, 0, w_canvas, 45), fill=(240, 244, 248))
draw.text((20, 12), 'UI-DEFECT-53: Holiday Type Dropdown Shows Incorrect Placeholder ("Holiday Type" vs Figma "Select Type")', fill=(10, 37, 64), font=font_title)

# Section 1: Actual Live UI
draw.rectangle((20, 60, 930, 230), outline=(220, 53, 69), width=2, fill=(255, 250, 250))
draw.text((35, 70), '🔴 ACTUAL LIVE UI (sp.dev.zoolwork.com) — Dropdown displays "Holiday Type"', fill=(180, 0, 0), font=font_bold)
crop_act_resized = crop_act.resize((860, int(crop_act.height * 860 / crop_act.width)))
canvas.paste(crop_act_resized, (35, 95))

# Red box around "Holiday Type" dropdown
draw.rectangle((220, 125, 410, 175), outline='red', width=3)
draw.text((425, 140), '← Dropdown placeholder is "Holiday Type"', fill=(180, 0, 0), font=font_bold)

# Section 2: Expected Figma Specification
draw.rectangle((20, 250, 930, 420), outline=(40, 167, 69), width=2, fill=(250, 255, 250))
draw.text((35, 260), '🟢 EXPECTED FIGMA SPECIFICATION (1 Holidays Creation - Node 9135-104238)', fill=(30, 126, 52), font=font_bold)
crop_exp_resized = crop_exp.resize((860, int(crop_exp.height * 860 / crop_exp.width)))
canvas.paste(crop_exp_resized, (35, 285))

# Green box around "Select Type" dropdown
draw.rectangle((220, 315, 410, 365), outline='green', width=3)
draw.text((425, 330), '← Dropdown placeholder is "Select Type"', fill=(30, 126, 52), font=font_bold)

# Section 3: Summary Box
draw.rectangle((20, 440, 930, 540), fill=(245, 247, 250), outline=(200, 205, 215), width=1)
draw.text((35, 450), 'Defect Breakdown & Impact:', fill=(20, 20, 20), font=font_bold)
draw.text((35, 475), '• Design Discrepancy: Figma specifies "Select Type" as the unselected prompt, whereas Live UI uses "Holiday Type".', fill=(50, 50, 50), font=font_reg)
draw.text((35, 495), '• UX Principle: Action-oriented prompts ("Select...") clearly instruct users to choose an option, whereas repeating "Holiday Type" appears static.', fill=(50, 50, 50), font=font_reg)
draw.text((35, 515), '• Design System Consistency: Matches the standard "Select [Entity]" prompt used across all other Sahab Payroll dropdown controls.', fill=(50, 50, 50), font=font_reg)

out_path = 'UI Defects/screenshots/annotated/annotated_actual_vs_expected_type_dropdown_placeholder.png'
canvas.save(out_path)
print(f'Saved annotated comparison to {out_path}')
