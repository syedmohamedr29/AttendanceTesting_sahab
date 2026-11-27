# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

img1 = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795518232611_f5e8153a.jpg")
img2 = Image.open(r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795518334784_006b8dcd.jpg")

# Both images are 1024 wide
# Let's crop relevant portions:
# From img1: table and network preview (y: 200 to 580, x: 10 to 1015)
crop1 = img1.crop((10, 200, 1015, 580))

# From img2: edit drawer and red failed break network requests (y: 100 to 580, x: 140 to 1015)
crop2 = img2.crop((140, 100, 1015, 580))

target_w = 980
h1 = int(crop1.height * (target_w / crop1.width))
crop1 = crop1.resize((target_w, h1), Image.Resampling.LANCZOS)

h2 = int(crop2.height * (target_w / crop2.width))
crop2 = crop2.resize((target_w, h2), Image.Resampling.LANCZOS)

pad = 20
hdr_h = 70
canvas_w = target_w + 2 * pad
canvas_h = pad + hdr_h + h1 + 35 + h2 + 195 + pad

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
draw.text((pad + 15, pad + 10), "UI-DEFECT-85 (CRITICAL): Backend Policy Ledger Fails to Deactivate Previous Record", fill=(180, 35, 24), font=font_title)
draw.text((pad + 15, pad + 38), "Edit Flow Leaves Old Ledger isActive=true -> Duplicate Active Policies & Deletion HTTP API Errors", fill=(180, 35, 24), font=font_sub)

y_cursor = pad + hdr_h

# Section 1
draw.rectangle([(pad, y_cursor), (canvas_w - pad, y_cursor + 24)], fill=(254, 243, 242))
draw.text((pad + 10, y_cursor + 4), "EVIDENCE 1: Table Displays Duplicate Active 'Break policy' Rows & Network Payload Confirms Both isActive=true", fill=(180, 35, 24), font=font_sec)
y_cursor += 28

canvas.paste(crop1, (pad, y_cursor))

# Highlight table duplicates on left (crop1)
draw.rectangle([(pad + 10, y_cursor + 60), (pad + 110, y_cursor + 175)], outline=(220, 38, 38), width=3)
# Highlight network payload on right (crop1)
draw.rectangle([(pad + 660, y_cursor + 40), (pad + 975, y_cursor + 350)], outline=(220, 38, 38), width=3)

y_cursor += h1 + 10

# Section 2
draw.rectangle([(pad, y_cursor), (canvas_w - pad, y_cursor + 24)], fill=(254, 243, 242))
draw.text((pad + 10, y_cursor + 4), "EVIDENCE 2: Failed Network Calls (HTTP Error /break) & Unhandled Ambiguity on Policy Removal", fill=(180, 35, 24), font=font_sec)
y_cursor += 28

canvas.paste(crop2, (pad, y_cursor))

# Highlight failed network requests in crop2 (red break requests are on right side)
draw.rectangle([(pad + 520, y_cursor + 180), (pad + 750, y_cursor + 250)], outline=(220, 38, 38), width=3)

y_cursor += h2 + 10

# Summary Callout Card
draw.rectangle([(pad, y_cursor), (canvas_w - pad, canvas_h - pad)], fill=(255, 245, 245), outline=(220, 38, 38), width=2)
draw.text((pad + 15, y_cursor + 10), "Architectural Root Cause & Failure Mechanism Breakdown:", fill=(180, 35, 24), font=font_sec)

items = [
    "1. Ledger Mutation Flaw: When saving changes on an existing policy, backend executes a CREATE methodology instead of an in-place UPDATE/PATCH.",
    "2. Missing Deactivation: The existing/historical policy ledger record is NOT set to 'isActive: false' and remains 'isActive: true' alongside the new record.",
    "3. Duplicate Entities in GET /attpolicies?state=active: Active query returns BOTH the 45-min old policy and 90-min new policy, duplicating table rows.",
    "4. Policy Removal Blocker: When attempting to remove/deactivate the policy, backend fails with HTTP error (red /break calls in DevTools Network tab).",
    "5. Testing & Payroll Blocker: Contradictory active policy ledgers prevent QA verification, break deletion flow, and corrupt shift break calculations."
]

y_txt = y_cursor + 35
for item in items:
    draw.text((pad + 20, y_txt), item, fill=(180, 35, 24), font=font_box)
    y_txt += 22

out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_api_policy_ledger_isactive_duplicate_bug.png"
canvas.save(out_path, quality=95)
print("Successfully generated annotated evidence at:", out_path)
