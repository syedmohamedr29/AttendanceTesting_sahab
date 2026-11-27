# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

im1 = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795518420577_192a52d4.jpg")
im2 = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795518426865_80a532e1.jpg")

# Both images are 1024x640
# In im2: crop table with modal and Network tab (y: 200 to 620, x: 10 to 1015)
crop_main = im2.crop((10, 200, 1015, 620))

target_w = 980
h_main = int(crop_main.height * (target_w / crop_main.width))
crop_main = crop_main.resize((target_w, h_main), Image.Resampling.LANCZOS)

pad = 20
hdr_h = 75
canvas_w = target_w + 2 * pad
canvas_h = pad + hdr_h + h_main + 195 + pad

canvas = Image.new("RGB", (canvas_w, canvas_h), (255, 255, 255))
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_sub = ImageFont.truetype("arial.ttf", 13)
    font_sec = ImageFont.truetype("arialbd.ttf", 15)
    font_callout = ImageFont.truetype("arialbd.ttf", 12)
    font_box = ImageFont.truetype("arialbd.ttf", 11)
except:
    font_title = font_sub = font_sec = font_callout = font_box = ImageFont.load_default()

# Header banner
draw.rectangle([(pad, pad), (canvas_w - pad, pad + hdr_h - 10)], fill=(254, 243, 242), outline=(240, 68, 56), width=2)
draw.text((pad + 15, pad + 10), "UI-DEFECT-87 (CRITICAL): 'Delete' Button in Confirmation Modal is Dead Click", fill=(180, 35, 24), font=font_title)
draw.text((pad + 15, pad + 38), "Live Portal sp.dev.zoolwork.com/attendance/Configuration/policy - Zero API Requests Dispatched", fill=(180, 35, 24), font=font_sub)

y_cursor = pad + hdr_h

# Main section
draw.rectangle([(pad, y_cursor), (canvas_w - pad, y_cursor + 24)], fill=(254, 243, 242))
draw.text((pad + 10, y_cursor + 4), "EVIDENCE: Clicking 'Delete' in Modal Fails to Trigger API Call (Network Tab Remains at 4/9 Requests, No Activity)", fill=(180, 35, 24), font=font_sec)
y_cursor += 28

canvas.paste(crop_main, (pad, y_cursor))

# Highlight Delete button in modal (crop_main: dialog is on left side, button is around x: 360 to 425, y: 330 to 370 in crop)
# Let's locate the Delete button in crop_main
btn_x1, btn_y1, btn_x2, btn_y2 = pad + 355, y_cursor + 325, pad + 430, y_cursor + 375
draw.rectangle([(btn_x1, btn_y1), (btn_x2, btn_y2)], outline=(220, 38, 38), width=3)

# Highlight Network tab request count (bottom left of DevTools: x: 520 to 650, y: 380 to 410)
net_x1, net_y1, net_x2, net_y2 = pad + 515, y_cursor + 385, pad + 700, y_cursor + 415
draw.rectangle([(net_x1, net_y1), (net_x2, net_y2)], outline=(220, 38, 38), width=3)

# Highlight Network requests list (showing no new delete request)
draw.rectangle([(pad + 515, y_cursor + 130), (pad + 650, y_cursor + 250)], outline=(220, 38, 38), width=2)

y_cursor += h_main + 15

# Summary Callout Card
draw.rectangle([(pad, y_cursor), (canvas_w - pad, canvas_h - pad)], fill=(255, 245, 245), outline=(220, 38, 38), width=2)
draw.text((pad + 15, y_cursor + 10), "Critical Defect Summary & Root Cause Analysis:", fill=(180, 35, 24), font=font_sec)

items = [
    "1. Dead Click / Event Handler Omission: When the user confirms deletion by clicking 'Delete' in the confirmation modal, the click event is completely unhandled or blocked.",
    "2. Zero API Traffic: No DELETE, PATCH, or POST request is dispatched to the backend (DevTools Network panel remains unchanged at 4/9 requests with 0 pending requests).",
    "3. No User Feedback or Spinner: The modal does not enter a loading state, does not close, and provides zero error feedback, leaving the user on a frozen dialog.",
    "4. Prior Error Context: Previous network requests returned {error: {code: 'Cit.Attendance:1505'}}, indicating backend constraint failures on duplicate active ledgers.",
    "5. CRITICAL TESTING BLOCKER: Administrators and QA cannot delete or remove any Attendance Policy, permanently blocking policy lifecycle testing."
]

y_txt = y_cursor + 35
for item in items:
    draw.text((pad + 20, y_txt), item, fill=(180, 35, 24), font=font_box)
    y_txt += 22

out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_delete_button_dead_click_blocker.png"
canvas.save(out_path, quality=95)
print("Successfully generated annotated evidence at:", out_path)
