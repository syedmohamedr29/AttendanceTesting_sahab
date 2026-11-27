# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

src_path = "C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795520540271_6bedb3b9.jpg"
dst_path = "UI Defects/screenshots/annotated/annotated_grace_period_edit_1505_error.png"

img = Image.open(src_path).convert("RGB")
w, h = img.size

banner_h = 65
footer_h = 160
canvas = Image.new("RGB", (w, h + banner_h + footer_h), (255, 255, 255))
canvas.paste(img, (0, banner_h))

draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 19)
    font_bold = ImageFont.truetype("arialbd.ttf", 13)
    font_reg = ImageFont.truetype("arial.ttf", 12)
except Exception:
    font_title = font_bold = font_reg = ImageFont.load_default()

# Top Banner
draw.rectangle([(0, 0), (w, banner_h)], fill=(217, 45, 32))
draw.text((20, 12), "UI-DEFECT-96 [CRITICAL BLOCKER]: Grace Period Edit Flow Fails with 'Cit.Attendance:1505'", fill=(255, 255, 255), font=font_title)
draw.text((20, 38), "Live Portal sp.dev.zoolwork.com (Edit Grace Period Policy Modal) vs Backend API Error Response", fill=(254, 228, 226), font=font_reg)

# Visual Callouts on the image
# 1. Network request error row: x: 530-650, y: 210-235 (with banner_h offset)
draw.rectangle([(530, 210 + banner_h), (650, 235 + banner_h)], outline=(220, 38, 38), width=3)

# 2. Preview Error Response: x: 660-1010, y: 180-320
draw.rectangle([(660, 180 + banner_h), (1010, 320 + banner_h)], outline=(220, 38, 38), width=3)
draw.rectangle([(660, 130 + banner_h), (1010, 175 + banner_h)], fill=(254, 243, 242), outline=(217, 45, 32), width=1)
draw.text((670, 135 + banner_h), "API ERROR: Cit.Attendance:1505", fill=(180, 35, 24), font=font_bold)
draw.text((670, 153 + banner_h), "Another policy of this type already has exactly the same settings", fill=(52, 64, 84), font=font_reg)

# 3. Save Changes button stuck in modal: x: 420-520, y: 550-580
draw.rectangle([(420, 545 + banner_h), (525, 580 + banner_h)], outline=(220, 38, 38), width=3)
draw.rectangle([(160, 535 + banner_h), (410, 575 + banner_h)], fill=(254, 243, 242), outline=(217, 45, 32), width=1)
draw.text((170, 540 + banner_h), "UI BLOCKER: Save Changes Stuck", fill=(180, 35, 24), font=font_bold)
draw.text((170, 557 + banner_h), "Modal fails silently with zero user feedback", fill=(52, 64, 84), font=font_reg)
draw.line([(410, 560 + banner_h), (420, 560 + banner_h)], fill=(217, 45, 32), width=2)

# Footer Summary Box
y_ftr = h + banner_h + 10
draw.rectangle([(15, y_ftr), (w - 15, y_ftr + footer_h - 20)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
draw.text((30, y_ftr + 10), "Architectural Root Cause & Critical Impact Analysis:", fill=(180, 35, 24), font=font_bold)
draw.text((35, y_ftr + 32), "1. Uniqueness Validation Flaw: When submitting edits for an existing Grace Period policy, the backend uniqueness validator checks whether an active policy with identical settings exists, but fails to exclude the current policy ID being edited (policy.Id == currentId).", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 52), "2. Active Ledger Mutation Conflict: In the append-only ledger pattern, creating an updated ledger version fails because the previous ledger record remains active ('isActive: true'), immediately triggering validation error 'Cit.Attendance:1505'.", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 72), "3. Total Operational Blocker: Administrators are completely blocked from modifying, fine-tuning, or updating existing Grace Period policies. Any edit submission fails with an HTTP error and leaves the modal permanently stuck open.", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 92), "4. Zero Frontend Error Feedback: The frontend provides no toast notification, banner, or inline error highlighting explaining the API failure, completely trapping the administrator in a dead-end UI state.", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 112), "5. Required Fix: Update backend validator to exclude the record being edited ('WHERE id != currentId') and deactivate the previous ledger version ('isActive = false') atomically during edit.", fill=(180, 35, 24), font=font_reg)

canvas.save(dst_path, quality=95)
print(f"[CREATED] {dst_path} ({w}x{h+banner_h+footer_h})")
