# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

# Crop the relevant parts
# Actual live modal crop around the input row
im_actual = Image.open('UI Defects/screenshots/actual_add_holiday_row1_remove_icon.png')
# input row in actual: x=430 to 980, y=140 to 200
crop_actual = im_actual.crop((430, 130, 990, 205))

# Expected Figma row 1 crop
im_figma1 = Image.open('UI Defects/screenshots/expected_figma_add_holiday_row1_clean.png')
# in Figma 1: input row is around x=300 to 960, y=165 to 280
crop_figma1 = im_figma1.crop((300, 160, 960, 280))

# Expected Figma multiple rows crop
im_figma_multi = Image.open('UI Defects/screenshots/expected_figma_add_holiday_multiple_rows_remove_icon.png')
# multiple rows: x=50 to 860, y=160 to 470
crop_figma_multi = im_figma_multi.crop((55, 160, 860, 480))

# Create a master comparison canvas
# Let's make a clear annotated comparison image
w_total = 1000
h_total = 750
canvas = Image.new('RGB', (w_total, h_total), (255, 255, 255))
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype('arialbd.ttf', 16)
    font_bold = ImageFont.truetype('arialbd.ttf', 14)
    font_reg = ImageFont.truetype('arial.ttf', 12)
except:
    font_title = font_bold = font_reg = ImageFont.load_default()

# Header Banner
draw.rectangle((0, 0, w_total, 50), fill=(240, 244, 248))
draw.text((20, 15), 'UI-DEFECT-51: Remove Row Icon (⊖) Displayed on Initial / First Holiday Row (Figma Inconsistency)', fill=(10, 37, 64), font=font_title)

# Section 1: Actual Live UI
draw.rectangle((20, 65, 980, 230), outline=(220, 53, 69), width=2, fill=(255, 250, 250))
draw.text((35, 75), '🔴 ACTUAL LIVE UI (sp.dev.zoolwork.com) — Row 1 already displays Remove Icon ⊖', fill=(180, 0, 0), font=font_bold)
draw.text((35, 95), '• Defect: When modal opens with only 1 row, a remove button is present on the initial row.', fill=(60, 60, 60), font=font_reg)
# paste actual crop
crop_actual_resized = crop_actual.resize((700, int(crop_actual.height * 700 / crop_actual.width)))
canvas.paste(crop_actual_resized, (35, 125))

# Draw red circle on the actual remove icon
# remove icon in pasted crop is around x=645 to 685, y=135 to 175
draw.rectangle((670, 130, 725, 185), outline='red', width=3)
draw.text((735, 145), '← INCORRECT:\nRemove icon visible\non single/initial row', fill=(180, 0, 0), font=font_bold)

# Section 2: Expected Figma Design
draw.rectangle((20, 245, 980, 720), outline=(40, 167, 69), width=2, fill=(250, 255, 250))
draw.text((35, 255), '🟢 EXPECTED FIGMA SPECIFICATION (1 Holidays Creation - Node 9135-104238)', fill=(30, 126, 52), font=font_bold)
draw.text((35, 275), '• Figma Rule: Row 1 NEVER shows a remove icon. Remove icon ONLY appears on dynamically added rows (Row 2, 3, 4...).', fill=(40, 40, 40), font=font_reg)

# Sub-section A: Figma initial state (1 row)
draw.text((35, 305), 'Figma Initial State (1 Row) — No Remove Icon:', fill=(30, 100, 40), font=font_bold)
crop_f1_resized = crop_figma1.resize((500, int(crop_figma1.height * 500 / crop_figma1.width)))
canvas.paste(crop_f1_resized, (35, 325))
draw.text((545, 370), '← Row 1 has NO remove icon\n(Clean right margin)', fill=(30, 126, 52), font=font_bold)

# Sub-section B: Figma multi-row state
draw.text((35, 435), 'Figma Multi-Row State (4 Rows) — Remove Icon ONLY on added rows (Row 2, 3, 4):', fill=(30, 100, 40), font=font_bold)
crop_fmulti_resized = crop_figma_multi.resize((650, int(crop_figma_multi.height * 650 / crop_figma_multi.width)))
canvas.paste(crop_fmulti_resized, (35, 460))
draw.text((700, 520), '← Row 1: Blank (No ⊖)\n← Row 2: Has ⊖\n← Row 3: Has ⊖\n← Row 4: Has ⊖', fill=(30, 126, 52), font=font_bold)

out_file = 'UI Defects/screenshots/annotated/annotated_actual_vs_expected_holiday_remove_icon.png'
canvas.save(out_file)
print(f'Saved annotated comparison image to {out_file}')
