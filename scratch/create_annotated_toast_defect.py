# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

im_act = Image.open('UI Defects/screenshots/actual_holiday_toast_success_message.png')
im_exp = Image.open('UI Defects/screenshots/expected_figma_holiday_toast_message.png')

# In Actual: toast is at top right: around x=720 to 985, y=95 to 210
crop_act = im_act.crop((715, 95, 985, 215))

# In Figma: toast is at top right: around x=695 to 965, y=50 to 155
crop_exp = im_exp.crop((695, 50, 965, 155))

w_canvas = 950
h_canvas = 520
canvas = Image.new('RGB', (w_canvas, h_canvas), (255, 255, 255))
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype('arialbd.ttf', 16)
    font_bold = ImageFont.truetype('arialbd.ttf', 14)
    font_reg = ImageFont.truetype('arial.ttf', 12)
except:
    font_title = font_bold = font_reg = ImageFont.load_default()

# Header Banner
draw.rectangle((0, 0, w_canvas, 45), fill=(240, 244, 248))
draw.text((20, 12), 'UI-DEFECT-56: Holiday Creation Toast Notification Title & Message Mismatch vs Figma V2', fill=(10, 37, 64), font=font_title)

# Section 1: Actual Live UI
draw.rectangle((20, 60, 930, 210), outline=(220, 53, 69), width=2, fill=(255, 250, 250))
draw.text((35, 70), '🔴 ACTUAL LIVE UI (sp.dev.zoolwork.com) — Generic Toast "Success / Holiday List has been added successfully"', fill=(180, 0, 0), font=font_bold)
crop_act_resized = crop_act.resize((350, int(crop_act.height * 350 / crop_act.width)))
canvas.paste(crop_act_resized, (35, 95))

draw.rectangle((35, 95, 35 + crop_act_resized.width, 95 + crop_act_resized.height), outline='red', width=2)
draw.text((405, 105), '• Toast Title: "Success" (Generic alert heading)\n• Toast Body: "Holiday List has been added successfully"\n  (Grammatically awkward: single list vs adding multiple holidays)', fill=(180, 0, 0), font=font_bold)

# Section 2: Expected Figma Specification
draw.rectangle((20, 230, 930, 380), outline=(40, 167, 69), width=2, fill=(250, 255, 250))
draw.text((35, 240), '🟢 EXPECTED FIGMA SPECIFICATION (1 Holidays Creation - Node 9135-104238)', fill=(30, 126, 52), font=font_bold)
crop_exp_resized = crop_exp.resize((350, int(crop_exp.height * 350 / crop_exp.width)))
canvas.paste(crop_exp_resized, (35, 265))

draw.rectangle((35, 265, 35 + crop_exp_resized.width, 265 + crop_exp_resized.height), outline='green', width=2)
draw.text((405, 275), '• Toast Title: "Added Successfully" (Action-oriented design standard)\n• Toast Body: "Holidays added successfully"\n  (Accurate plural entity: confirms holidays were added to the calendar)', fill=(30, 126, 52), font=font_bold)

# Section 3: Summary Box
draw.rectangle((20, 400, 930, 500), fill=(245, 247, 250), outline=(200, 205, 215), width=1)
draw.text((35, 410), 'Developer Remediation (Toast Service Call):', fill=(20, 20, 20), font=font_bold)
draw.text((35, 435), 'Change:  this.toastService.success("Success", "Holiday List has been added successfully");', fill=(180, 0, 0), font=font_reg)
draw.text((35, 460), 'To:      this.toastService.success("Added Successfully", "Holidays added successfully");', fill=(30, 126, 52), font=font_bold)

out_path = 'UI Defects/screenshots/annotated/annotated_actual_vs_expected_holiday_toast.png'
canvas.save(out_path)
print(f'Saved annotated toast comparison to {out_path}')
