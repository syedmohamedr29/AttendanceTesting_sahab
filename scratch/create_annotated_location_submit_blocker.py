# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

# Source paths
live_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795165495410_c9950ec8.png"
figma_img_path = r"scratch/figma_loc_add_holiday_row.png"

# Output path
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_location_submit_blocker.png"
os.makedirs(os.path.dirname(out_path), exist_ok=True)

live_im = Image.open(live_img_path)
figma_im = Image.open(figma_img_path)

lw, lh = live_im.size
# Top part of modal: header + input fields (y from 8% to 40%)
live_modal_top = live_im.crop((int(lw * 0.41), int(lh * 0.08), int(lw * 1.0), int(lh * 0.40)))
# Bottom part of modal: buttons (y from 88% to 100%)
live_modal_bottom = live_im.crop((int(lw * 0.75), int(lh * 0.88), int(lw * 1.0), int(lh * 1.0)))

# Target canvas: 1200 x 950
canvas = Image.new("RGB", (1200, 950), color="#F4F5F7")
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_section = ImageFont.truetype("arialbd.ttf", 16)
    font_bold = ImageFont.truetype("arialbd.ttf", 13)
    font_reg = ImageFont.truetype("arial.ttf", 12)
except Exception:
    font_title = font_section = font_bold = font_reg = ImageFont.load_default()

# Header banner
draw.rectangle([(0, 0), (1200, 50)], fill="#DE350B")
draw.text((20, 14), "UI-DEFECT-71: CRITICAL BLOCKER - Inability to Add Holidays to Customized Location Calendar", fill="#FFFFFF", font=font_title)

# Section 1: Actual Live UI
draw.rectangle([(20, 65), (1180, 500)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (1180, 100)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE BEHAVIOR (sp.dev.zoolwork.com) - 'Submit' Button Unresponsive / Dead Click", fill="#DE350B", font=font_section)

# Paste live modal top
lmt_w = 680
lmt_h = int(live_modal_top.height * (lmt_w / live_modal_top.width))
live_top_resized = live_modal_top.resize((lmt_w, lmt_h), Image.Resampling.LANCZOS)
canvas.paste(live_top_resized, (35, 115))

# Paste live modal bottom (Submit button)
lmb_w = 340
lmb_h = int(live_modal_bottom.height * (lmb_w / live_modal_bottom.width))
live_bottom_resized = live_modal_bottom.resize((lmb_w, lmb_h), Image.Resampling.LANCZOS)
canvas.paste(live_bottom_resized, (375, 115 + lmt_h + 15))

# Red callout box pointing to Submit button
draw.rectangle([(45, 115 + lmt_h + 15), (355, 115 + lmt_h + lmb_h + 15)], fill="#FFEBE6", outline="#DE350B", width=2)
draw.text((55, 115 + lmt_h + 25), "CRITICAL BLOCKER:", fill="#BF2600", font=font_bold)
draw.text((55, 115 + lmt_h + 45), "Clicking 'Submit' does nothing.\nModal does not submit or close.\nQA completely blocked from\ntesting Location Holiday flows.", fill="#DE350B", font=font_bold)

# Annotations on live right side
draw.rectangle([(750, 110), (1160, 485)], fill="#FFEBE6", outline="#DE350B", width=2)
draw.text((765, 125), "CRITICAL DEFECT ANALYSIS (P1):", fill="#BF2600", font=font_bold)

draw.text((765, 155), "1. 'Submit' Button Completely Dead / Unresponsive", fill="#172B4D", font=font_bold)
draw.text((780, 175), "On customized location calendars ('Customized by Location'),\nclicking 'Submit' in 'Add Holidays - 2026' produces\nzero action. The modal does not save or close.", fill="#42526E", font=font_reg)

draw.text((765, 230), "2. Silent Validation & Unhandled Error", fill="#172B4D", font=font_bold)
draw.text((780, 250), "- If inputs are unfilled, button appears active but is dead.\n- No red validation error messages or field highlights appear.\n- Frontend fails to dispatch PATCH or handle payload.", fill="#42526E", font=font_reg)

draw.text((765, 310), "3. QA & Enterprise Feature Blocked", fill="#172B4D", font=font_bold)
draw.text((780, 330), "Administrators and QA are completely blocked from:\n- Adding location-specific holidays\n- Testing subsequent Location Edit flows\n- Verifying location schedule independence", fill="#42526E", font=font_reg)

draw.text((765, 400), "Target URL:", fill="#172B4D", font=font_bold)
draw.text((780, 420), "/attendance/Configuration/holidays/{calendarId}\nCompany: Attendance 12", fill="#0747A6", font=font_reg)

# Section 2: Expected Figma V2 Specification
draw.rectangle([(20, 515), (1180, 930)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 515), (1180, 550)], fill="#E3FCEF")
draw.text((35, 524), "EXPECTED FIGMA V2 SPECIFICATION (2 Holidays Creation (Location) - Node 9135-104238: Add Holiday Flow)", fill="#006644", font=font_section)

# Paste Figma crop
fc_w = 1140
fc_h = int(figma_im.height * (fc_w / figma_im.width))
figma_resized = figma_im.resize((fc_w, fc_h), Image.Resampling.LANCZOS)
canvas.paste(figma_resized, (30, 560))

# Description cards under Figma
draw.rectangle([(35, 790), (580, 915)], fill="#F4F5F7", outline="#C1C7D0", width=1)
draw.text((45, 800), "Expected Submission & Persistence", fill="#0747A6", font=font_bold)
draw.text((45, 825), "Clicking 'Submit' must validate fields, send PATCH request to\n/api/companies/{companyId}/holidaylist/{id}/{year}?locationId=...\nand persist location-specific holidays.", fill="#172B4D", font=font_reg)

draw.rectangle([(600, 790), (1165, 915)], fill="#F4F5F7", outline="#C1C7D0", width=1)
draw.text((610, 800), "Expected Success Feedback (Figma V2)", fill="#0747A6", font=font_bold)
draw.text((610, 825), "Modal must close and trigger green toast notification:\n'Added Successfully / Holidays added successfully'\nNew holiday immediately appears in the location table.", fill="#172B4D", font=font_reg)

canvas.save(out_path)
print("Saved clean annotated evidence to:", out_path)
