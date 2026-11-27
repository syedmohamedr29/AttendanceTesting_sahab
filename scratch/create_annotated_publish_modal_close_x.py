# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

im_act = Image.open('UI Defects/screenshots/actual_publish_holidays_modal_close_x_icon.png').convert('RGB')
im_exp = Image.open('UI Defects/screenshots/expected_figma_publish_holidays_modal_no_close_x.png').convert('RGB')

# Let's crop or pad to consistent height
target_h = 360
# Scale or fit
ratio_act = target_h / im_act.height
act_w = int(im_act.width * ratio_act)
im_act_scaled = im_act.resize((act_w, target_h), Image.Resampling.LANCZOS)

ratio_exp = target_h / im_exp.height
exp_w = int(im_exp.width * ratio_exp)
im_exp_scaled = im_exp.resize((exp_w, target_h), Image.Resampling.LANCZOS)

gap = 30
header_h = 50
banner_h = 160
total_w = act_w + exp_w + gap + 40
total_h = header_h + target_h + banner_h + 30

canvas = Image.new('RGB', (total_w, total_h), (255, 255, 255))
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype('arialbd.ttf', 16)
    font_bold = ImageFont.truetype('arialbd.ttf', 14)
    font_reg = ImageFont.truetype('arial.ttf', 12)
except:
    font_title = font_bold = font_reg = ImageFont.load_default()

# Header bars
draw.rectangle((20, 10, 20 + act_w, 40), fill=(255, 235, 235), outline='red', width=1)
draw.text((30, 18), '❌ ACTUAL LIVE UI (Publish Dialog with "X" Close Button)', fill=(180, 0, 0), font=font_bold)

draw.rectangle((20 + act_w + gap, 10, total_w - 20, 40), fill=(235, 255, 235), outline='green', width=1)
draw.text((30 + act_w + gap, 18), '✅ FIGMA V2 SPECIFICATION (Clean Dialog Without "X" Button)', fill=(0, 120, 0), font=font_bold)

# Paste images
canvas.paste(im_act_scaled, (20, header_h))
canvas.paste(im_exp_scaled, (20 + act_w + gap, header_h))

# Draw border around each image
draw.rectangle((20, header_h, 20 + act_w, header_h + target_h), outline=(200, 200, 200), width=1)
draw.rectangle((20 + act_w + gap, header_h, total_w - 20, header_h + target_h), outline=(200, 200, 200), width=1)

# Highlight 'X' on actual image
# In original im1 (686, 320), 'X' was around x=530 to 570, y=55 to 90
# Scaled by ratio_act
scale_x = act_w / im_act.width
scale_y = target_h / im_act.height
x_box = (int(535 * scale_x) + 20, int(60 * scale_y) + header_h, int(575 * scale_x) + 20, int(95 * scale_y) + header_h)
draw.rectangle(x_box, outline='red', width=3)
draw.text((x_box[0] - 80, x_box[1] - 20), 'Extraneous "X" Icon', fill='red', font=font_bold)

# Green box on expected where X would have been
exp_x_box = (int(545 * (exp_w / im_exp.width)) + 20 + act_w + gap, int(110 * (target_h / im_exp.height)) + header_h, int(585 * (exp_w / im_exp.width)) + 20 + act_w + gap, int(145 * (target_h / im_exp.height)) + header_h)
draw.rectangle(exp_x_box, outline='green', width=2)
draw.text((exp_x_box[0] - 60, exp_x_box[1] - 20), 'No "X" Icon in Figma', fill=(0, 120, 0), font=font_bold)

# Callout banner at bottom
callout = (20, header_h + target_h + 15, total_w - 20, total_h - 15)
draw.rectangle(callout, fill=(255, 245, 245), outline='red', width=2)

draw.text((35, header_h + target_h + 25), '🔴 DEFECT UI-DEFECT-58: Extraneous "X" (Close Icon) Implemented in "Publish Holidays" Dialog Header', fill=(180, 0, 0), font=font_title)
draw.text((35, header_h + target_h + 55), '• Live Failure: The live confirmation modal renders a redundant "✕" close button in the top-right corner of the card.', fill=(40, 40, 40), font=font_reg)
draw.text((35, header_h + target_h + 75), '• Expected per Figma V2: The approved design specification (Node 9135-104238) omits the "✕" close icon entirely.', fill=(0, 120, 0), font=font_bold)
draw.text((35, header_h + target_h + 95), '• UX / Architectural Standard: Confirmation dialogs require explicit user intent ("Cancel" or "Confirm") to avoid ambiguous dismissal.', fill=(40, 40, 40), font=font_reg)
draw.text((35, header_h + target_h + 115), '• Recommended Fix: Remove the modal close icon from the confirmation dialog template (`modal-close` / `close-icon` button).', fill=(180, 0, 0), font=font_bold)

out_path = 'UI Defects/screenshots/annotated/annotated_actual_vs_expected_publish_holiday_close_x.png'
canvas.save(out_path)
print(f'Saved annotated comparison to {out_path} (Dimensions: {canvas.size})')
