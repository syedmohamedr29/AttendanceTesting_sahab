# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

im_act = Image.open('UI Defects/screenshots/actual_holiday_list_add_holiday_button_filled.png').convert('RGB')
im_exp = Image.open('UI Defects/screenshots/expected_figma_holiday_list_add_holiday_button_link.png').convert('RGB')

# Let's crop to the relevant header card region for high focus and readability
# In im_act: header card is around y=200..330, x=0..1024
crop_act = im_act.crop((10, 210, 1014, 330))

# In im_exp: header card is around y=300..400, x=0..1024
# Let's inspect where the card header is in im_exp
# im_exp is (1024, 612). The table card starts with "Holiday List" and "+ Add Holiday"
crop_exp = im_exp.crop((10, 280, 1014, 400))

# Let's stack them vertically or place side-by-side
# Since crops are (1004, 120), stacking vertically with headers and a callout card at bottom is super clear!
header_h = 40
crop_h = 130
banner_h = 170
pad = 20
w = 1040
total_h = pad + header_h + crop_h + pad + header_h + crop_h + pad + banner_h + pad

canvas = Image.new('RGB', (w, total_h), (255, 255, 255))
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype('arialbd.ttf', 16)
    font_bold = ImageFont.truetype('arialbd.ttf', 14)
    font_reg = ImageFont.truetype('arial.ttf', 12)
except:
    font_title = font_bold = font_reg = ImageFont.load_default()

# Section 1: Actual Live UI
y1 = pad
draw.rectangle((pad, y1, w - pad, y1 + header_h), fill=(255, 235, 235), outline='red', width=1)
draw.text((pad + 15, y1 + 10), '❌ ACTUAL LIVE UI: Primary Solid Blue Filled Button (Solid #0066cc Background + White Text)', fill=(180, 0, 0), font=font_bold)

crop_act_resized = crop_act.resize((w - 2 * pad, crop_h), Image.Resampling.LANCZOS)
canvas.paste(crop_act_resized, (pad, y1 + header_h))
draw.rectangle((pad, y1 + header_h, w - pad, y1 + header_h + crop_h), outline=(200, 200, 200), width=1)

# Highlight solid button on actual
# In crop_act (1004, 120), button is around x=830..970, y=20..80
scale_x = (w - 2 * pad) / crop_act.width
scale_y = crop_h / crop_act.height
act_btn_box = (int(840 * scale_x) + pad, int(25 * scale_y) + y1 + header_h, int(980 * scale_x) + pad, int(85 * scale_y) + y1 + header_h)
draw.rectangle(act_btn_box, outline='red', width=3)
draw.text((act_btn_box[0] - 180, act_btn_box[1] + 15), 'Incorrect Solid Fill ➔', fill='red', font=font_bold)

# Section 2: Figma Specification
y2 = y1 + header_h + crop_h + pad
draw.rectangle((pad, y2, w - pad, y2 + header_h), fill=(235, 255, 235), outline='green', width=1)
draw.text((pad + 15, y2 + 10), '✅ FIGMA V2 SPECIFICATION: Text / Ghost Link Action (+ Add Holiday in Blue Text on Transparent Background)', fill=(0, 120, 0), font=font_bold)

crop_exp_resized = crop_exp.resize((w - 2 * pad, crop_h), Image.Resampling.LANCZOS)
canvas.paste(crop_exp_resized, (pad, y2 + header_h))
draw.rectangle((pad, y2 + header_h, w - pad, y2 + header_h + crop_h), outline=(200, 200, 200), width=1)

# Highlight link button on expected
exp_btn_box = (int(865 * scale_x) + pad, int(35 * scale_y) + y2 + header_h, int(990 * scale_x) + pad, int(85 * scale_y) + y2 + header_h)
draw.rectangle(exp_btn_box, outline='green', width=3)
draw.text((exp_btn_box[0] - 170, exp_btn_box[1] + 15), 'Figma Text Link ➔', fill=(0, 120, 0), font=font_bold)

# Callout banner at bottom
y3 = y2 + header_h + crop_h + pad
callout = (pad, y3, w - pad, y3 + banner_h)
draw.rectangle(callout, fill=(255, 245, 245), outline='red', width=2)

draw.text((pad + 20, y3 + 15), '🔴 DEFECT UI-DEFECT-59: Table Card "+ Add Holiday" Button Incorrectly Styled as Primary Solid Fill Instead of Figma Ghost Link', fill=(180, 0, 0), font=font_title)
draw.text((pad + 20, y3 + 45), '• Live Failure: The "+ Add Holiday" action in the table card header is rendered as a prominent solid blue button (`btn-primary`).', fill=(40, 40, 40), font=font_reg)
draw.text((pad + 20, y3 + 68), '• Figma V2 Specification: Per Figma Node 9135-104238, card-level creation actions must use the link/ghost button style (transparent background, blue text).', fill=(0, 120, 0), font=font_bold)
draw.text((pad + 20, y3 + 91), '• Visual Hierarchy Impact: Solid blue button competes with the page-level primary "Publish" CTA button above it, violating UI design system hierarchy.', fill=(40, 40, 40), font=font_reg)
draw.text((pad + 20, y3 + 114), '• Expected Design Pattern: Top-level page actions = Solid Primary Button; Inner table / card header actions = Text Link / Ghost Button (+ Action).', fill=(40, 40, 40), font=font_reg)
draw.text((pad + 20, y3 + 137), '• Recommended Fix: Update button CSS to `btn-link` or transparent background with blue text `#0747A6` and hover underline.', fill=(180, 0, 0), font=font_bold)

out_path = 'UI Defects/screenshots/annotated/annotated_actual_vs_expected_add_holiday_button_style.png'
canvas.save(out_path)
print(f'Saved annotated comparison to {out_path} (Dimensions: {canvas.size})')
