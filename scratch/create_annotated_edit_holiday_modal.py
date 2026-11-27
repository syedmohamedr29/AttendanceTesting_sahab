# -*- coding: utf-8 -*-
import shutil
from PIL import Image, ImageDraw, ImageFont

# Copy user uploaded images
shutil.copyfile('C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795155356600_ef6041df.png', 'UI Defects/screenshots/actual_edit_holiday_modal_missing_english_name.png')
shutil.copyfile('C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795155346470_e1b8eb6f.png', 'UI Defects/screenshots/expected_figma_edit_holiday_modal.png')
print('Copied images to UI Defects/screenshots!')

# Open and scale for side-by-side comparison
im_act = Image.open('UI Defects/screenshots/actual_edit_holiday_modal_missing_english_name.png').convert('RGB')
im_exp = Image.open('UI Defects/screenshots/expected_figma_edit_holiday_modal.png').convert('RGB')

# Let's crop to the modal card
# In im_act (911, 657), modal is around x=60..620, y=55..510
crop_act = im_act.crop((55, 50, 625, 510))

# In im_exp (747, 522), modal is around x=45..640, y=40..465
crop_exp = im_exp.crop((40, 35, 645, 470))

# Resize to consistent height
target_h = 450
ratio_act = target_h / crop_act.height
act_w = int(crop_act.width * ratio_act)
crop_act_scaled = crop_act.resize((act_w, target_h), Image.Resampling.LANCZOS)

ratio_exp = target_h / crop_exp.height
exp_w = int(crop_exp.width * ratio_exp)
crop_exp_scaled = crop_exp.resize((exp_w, target_h), Image.Resampling.LANCZOS)

gap = 30
header_h = 45
banner_h = 200
pad = 20
total_w = act_w + exp_w + gap + 2 * pad
total_h = pad + header_h + target_h + pad + banner_h + pad

canvas = Image.new('RGB', (total_w, total_h), (255, 255, 255))
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype('arialbd.ttf', 16)
    font_bold = ImageFont.truetype('arialbd.ttf', 13)
    font_reg = ImageFont.truetype('arial.ttf', 12)
except:
    font_title = font_bold = font_reg = ImageFont.load_default()

# Headers
draw.rectangle((pad, pad, pad + act_w, pad + header_h), fill=(255, 235, 235), outline='red', width=1)
draw.text((pad + 15, pad + 12), '❌ ACTUAL LIVE UI (CRITICAL BLOCKER: English Name Field Missing)', fill=(180, 0, 0), font=font_bold)

draw.rectangle((pad + act_w + gap, pad, total_w - pad, pad + header_h), fill=(235, 255, 235), outline='green', width=1)
draw.text((pad + act_w + gap + 15, pad + 12), '✅ FIGMA V2 SPECIFICATION (Dual English & Arabic Fields)', fill=(0, 120, 0), font=font_bold)

# Paste cropped modals
y_modal = pad + header_h
canvas.paste(crop_act_scaled, (pad, y_modal))
canvas.paste(crop_exp_scaled, (pad + act_w + gap, y_modal))

draw.rectangle((pad, y_modal, pad + act_w, y_modal + target_h), outline=(200, 200, 200), width=1)
draw.rectangle((pad + act_w + gap, y_modal, total_w - pad, y_modal + target_h), outline=(200, 200, 200), width=1)

# Red highlight box on actual where English Name is MISSING!
# In crop_act (570, 460), top row next to sun icon is around x=100..500, y=60..120
scale_act_x = act_w / crop_act.width
scale_act_y = target_h / crop_act.height
missing_box = (int(90 * scale_act_x) + pad, int(65 * scale_act_y) + y_modal, int(520 * scale_act_x) + pad, int(115 * scale_act_y) + y_modal)
draw.rectangle(missing_box, outline='red', width=3)
draw.text((missing_box[0] + 15, missing_box[1] + 15), '🚨 CRITICAL BLOCKER: English Name Field OMITTED / NOT RENDERED', fill='red', font=font_bold)

# Green highlight box on Figma showing English Name field
scale_exp_x = exp_w / crop_exp.width
scale_exp_y = target_h / crop_exp.height
exp_box = (int(95 * scale_exp_x) + pad + act_w + gap, int(70 * scale_exp_y) + y_modal, int(520 * scale_exp_x) + pad + act_w + gap, int(120 * scale_exp_y) + y_modal)
draw.rectangle(exp_box, outline='green', width=3)
draw.text((exp_box[0] + 15, exp_box[1] + 15), '✅ English Name Input: "Founding Day"', fill=(0, 120, 0), font=font_bold)

# Callout banner at bottom
y_callout = y_modal + target_h + pad
callout = (pad, y_callout, total_w - pad, y_callout + banner_h)
draw.rectangle(callout, fill=(255, 245, 245), outline='red', width=2)

draw.text((pad + 20, y_callout + 12), '🔴 DEFECT UI-DEFECT-60 / CRIT-DEFECT-04: Edit Holiday Modal Completely Omits English Name Input Field (CRITICAL TESTING BLOCKER)', fill=(180, 0, 0), font=font_title)
draw.text((pad + 20, y_callout + 42), '• Live Failure: In the "Edit Holiday" modal, the English Holiday Name text input field is entirely absent next to the sun icon.', fill=(40, 40, 40), font=font_reg)
draw.text((pad + 20, y_callout + 64), '• Blocked Testing Impact: QA and users CANNOT test or execute the Edit Holiday workflow because English name cannot be viewed or edited.', fill=(180, 0, 0), font=font_bold)
draw.text((pad + 20, y_callout + 86), '• Expected per Figma V2: Modal must provide dual name fields: Row 1 = English Name ("Founding Day"), Row 2 = Arabic Name with "Arabic" badge ("الإسكان").', fill=(0, 120, 0), font=font_bold)
draw.text((pad + 20, y_callout + 108), '• Additional Discrepancies: Dropdown renders "Public Holiday" instead of Figma "Public"; Date inputs use text format with inner calendar icon instead of DD/MM/YYYY.', fill=(40, 40, 40), font=font_reg)
draw.text((pad + 20, y_callout + 130), '• Root Cause: Angular modal template omits the `<input>` control for `holidayName.en` in Edit mode, rendering only the secondary Arabic field.', fill=(40, 40, 40), font=font_reg)
draw.text((pad + 20, y_callout + 152), '• Required Fix: Restore English Holiday Name input field above Arabic Name field and bind `[(ngModel)]="holiday.name.en"`.', fill=(180, 0, 0), font=font_bold)

out_path = 'UI Defects/screenshots/annotated/annotated_actual_vs_expected_edit_holiday_modal.png'
canvas.save(out_path)
print(f'Saved annotated comparison to {out_path} (Dimensions: {canvas.size})')
