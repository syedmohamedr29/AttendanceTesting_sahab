# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

src_path = "C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795521233038_571bea9a.jpg"
dst_path = "UI Defects/screenshots/annotated/annotated_grace_period_delete_dead_click.png"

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
draw.text((20, 12), "UI-DEFECT-97 [CRITICAL BLOCKER]: Grace Period 'Delete' Function Not Calling API on Frontend", fill=(255, 255, 255), font=font_title)
draw.text((20, 38), "Live Portal sp.dev.zoolwork.com (Grace Period Policy List) vs Empty Network Request Log", fill=(254, 228, 226), font=font_reg)

# Visual Callouts on the image
# 1. Row action / three-dot menu on table row: x: 440-520, y: 460-540 (with banner_h offset)
draw.rectangle([(440, 460 + banner_h), (520, 545 + banner_h)], outline=(220, 38, 38), width=3)
draw.rectangle([(220, 485 + banner_h), (435, 530 + banner_h)], fill=(254, 243, 242), outline=(217, 45, 32), width=1)
draw.text((230, 490 + banner_h), "DEFECT: Delete Clicked", fill=(180, 35, 24), font=font_bold)
draw.text((230, 508 + banner_h), "Action menu / confirmation triggered", fill=(52, 64, 84), font=font_reg)
draw.line([(435, 505 + banner_h), (445, 505 + banner_h)], fill=(217, 45, 32), width=2)

# 2. Network tab in DevTools: x: 535-1010, y: 175-400
draw.rectangle([(535, 175 + banner_h), (1010, 400 + banner_h)], outline=(220, 38, 38), width=3)
draw.rectangle([(550, 130 + banner_h), (990, 170 + banner_h)], fill=(254, 243, 242), outline=(217, 45, 32), width=1)
draw.text((560, 135 + banner_h), "ZERO NETWORK ACTIVITY: Delete API Not Dispatched", fill=(180, 35, 24), font=font_bold)
draw.text((560, 153 + banner_h), "Frontend event handler fails to call DELETE /attpolicies endpoint", fill=(52, 64, 84), font=font_reg)

# Footer Summary Box
y_ftr = h + banner_h + 10
draw.rectangle([(15, y_ftr), (w - 15, y_ftr + footer_h - 20)], fill=(254, 243, 242), outline=(240, 68, 56), width=1)
draw.text((30, y_ftr + 10), "Audit Findings & Critical Functional Impact:", fill=(180, 35, 24), font=font_bold)
draw.text((35, y_ftr + 32), "1. Frontend Dead Action: Clicking 'Delete' for a Grace Period policy (via the row three-dot menu and confirmation modal) fails to dispatch any HTTP request to the backend. The DevTools Network tab remains completely empty.", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 52), "2. Complete Deletion Blocker: Administrators and QA testers are permanently unable to delete obsolete, test, or conflicting Grace Period policies from the live application.", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 72), "3. Cross-Module Systematic Defect: This identical frontend dead-click failure was previously identified on Break Policy (UI-DEFECT-87), confirming a systematic failure across the Policy management UI where modal confirmation actions are decoupled from the delete API service.", fill=(180, 35, 24), font=font_reg)
draw.text((35, y_ftr + 92), "4. Remediation Required: Bind the confirmation 'Delete' button onClick handler to dispatch 'DELETE /api/companies/{companyId}/attpolicies/{policyId}' with proper bearer authorization, and display a localized success toast upon completion.", fill=(180, 35, 24), font=font_reg)

canvas.save(dst_path, quality=95)
print(f"[CREATED] {dst_path} ({w}x{h+banner_h+footer_h})")
