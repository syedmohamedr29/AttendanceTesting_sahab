# -*- coding: utf-8 -*-
import shutil
from PIL import Image, ImageDraw, ImageFont

# Copy user images
shutil.copyfile('C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795155442284_fd2eaf64.png', 'UI Defects/screenshots/actual_delete_holiday_toast_success_message.png')
shutil.copyfile('C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795155447896_40376161.png', 'UI Defects/screenshots/expected_figma_delete_holiday_toast_message.png')
print('Copied images to UI Defects/screenshots!')

im_act = Image.open('UI Defects/screenshots/actual_delete_holiday_toast_success_message.png').convert('RGB')
im_exp = Image.open('UI Defects/screenshots/expected_figma_delete_holiday_toast_message.png').convert('RGB')

# Let's crop the toast region
# In im_act (1024, 617), toast is in top-right: x=700..1010, y=90..230
crop_act = im_act.crop((710, 95, 1010, 225))

# In im_exp (1024, 627), toast is in top-right: x=650..970, y=55..185
crop_exp = im_exp.crop((660, 60, 960, 190))

# Create side-by-side comparison
target_w = 460
target_h = 170

crop_act_scaled = crop_act.resize((target_w, target_h), Image.Resampling.LANCZOS)
crop_exp_scaled = crop_exp.resize((target_w, target_h), Image.Resampling.LANCZOS)

pad = 20
gap = 30
header_h = 45
banner_h = 175
total_w = target_w * 2 + gap + 2 * pad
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
draw.rectangle((pad, pad, pad + target_w, pad + header_h), fill=(255, 235, 235), outline='red', width=1)
draw.text((pad + 15, pad + 12), '❌ ACTUAL LIVE UI (Generic "Success" / "Holiday List has been deleted...")', fill=(180, 0, 0), font=font_bold)

draw.rectangle((pad + target_w + gap, pad, total_w - pad, pad + header_h), fill=(235, 255, 235), outline='green', width=1)
draw.text((pad + target_w + gap + 15, pad + 12), '✅ FIGMA V2 SPECIFICATION ("Deleted Successfully" / "Holidays deleted...")', fill=(0, 120, 0), font=font_bold)

# Paste cropped toasts
y_toast = pad + header_h
canvas.paste(crop_act_scaled, (pad, y_toast))
canvas.paste(crop_exp_scaled, (pad + target_w + gap, y_toast))

draw.rectangle((pad, y_toast, pad + target_w, y_toast + target_h), outline=(200, 200, 200), width=1)
draw.rectangle((pad + target_w + gap, y_toast, total_w - pad, y_toast + target_h), outline=(200, 200, 200), width=1)

# Highlight text on actual
draw.rectangle((pad + 50, y_toast + 25, pad + target_w - 30, y_toast + target_h - 25), outline='red', width=2)

# Highlight text on expected
draw.rectangle((pad + target_w + gap + 40, y_toast + 20, total_w - pad - 20, y_toast + target_h - 20), outline='green', width=2)

# Callout banner at bottom
y_callout = y_toast + target_h + pad
callout = (pad, y_callout, total_w - pad, y_callout + banner_h)
draw.rectangle(callout, fill=(255, 245, 245), outline='red', width=2)

draw.text((pad + 20, y_callout + 12), '🔴 DEFECT UI-DEFECT-61: Holiday Deletion Toast Notification Title & Copy Mismatch against Figma V2', fill=(180, 0, 0), font=font_title)
draw.text((pad + 20, y_callout + 42), '• Live Failure: Upon deleting a holiday, the toast displays: Title = "Success", Body = "Holiday List has been deleted successfully".', fill=(40, 40, 40), font=font_reg)
draw.text((pad + 20, y_callout + 64), '• Expected per Figma V2: Approved design (Node 9135-104238) specifies: Title = "Deleted Successfully", Body = "Holidays deleted successfully".', fill=(0, 120, 0), font=font_bold)
draw.text((pad + 20, y_callout + 86), '• Semantic & UX Impact: The live message "Holiday List has been deleted successfully" alarms users by implying the entire annual Holiday List was deleted.', fill=(180, 0, 0), font=font_reg)
draw.text((pad + 20, y_callout + 108), '• Design System Inconsistency: Deviates from Figma V2 toast conventions where action status verbs ("Added Successfully", "Deleted Successfully") are used.', fill=(40, 40, 40), font=font_reg)
draw.text((pad + 20, y_callout + 130), '• Recommended Fix: Update the deletion toast notification service call: `toast.success("Holidays deleted successfully", "Deleted Successfully")`.', fill=(180, 0, 0), font=font_bold)

out_path = 'UI Defects/screenshots/annotated/annotated_actual_vs_expected_delete_holiday_toast.png'
canvas.save(out_path)
print(f'Saved annotated comparison to {out_path} (Dimensions: {canvas.size})')
