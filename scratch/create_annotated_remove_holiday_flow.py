# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

# Source paths
live_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795155892714_a631cd23.png"
figma_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795158286673_31e8b14c.png"

# Output path
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_remove_holiday_flow.png"
os.makedirs(os.path.dirname(out_path), exist_ok=True)

live_im = Image.open(live_img_path)
figma_im = Image.open(figma_img_path)

# Live crop of the modal table area
lw, lh = live_im.size
live_modal = live_im.crop((int(lw * 0.02), int(lh * 0.05), int(lw * 0.98), int(lh * 0.45)))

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
draw.rectangle([(0, 0), (1200, 50)], fill="#0747A6")
draw.text((20, 14), "UI-DEFECT-67: 'Remove Holiday' Confirmation Dialog & Feedback Toast Missing vs Figma V2", fill="#FFFFFF", font=font_title)

# Section 1: Actual Live UI
draw.rectangle([(20, 65), (1180, 420)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (1180, 100)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE BEHAVIOR (sp.dev.zoolwork.com) - Silent Row Removal Without Confirmation or Feedback", fill="#DE350B", font=font_section)

# Paste live modal
lm_w = 700
lm_h = int(live_modal.height * (lm_w / live_modal.width))
live_modal_resized = live_modal.resize((lm_w, lm_h), Image.Resampling.LANCZOS)
canvas.paste(live_modal_resized, (35, 115))

# Red highlight around remove button
draw.rectangle([(665, 185), (715, 230)], outline="#DE350B", width=3)
draw.text((500, 160), "SILENT DELETION ON CLICK", fill="#DE350B", font=font_bold)

# Annotations on live side
draw.rectangle([(760, 115), (1160, 405)], fill="#FFF0B3", outline="#FFAB00", width=2)
draw.text((775, 130), "DEFECT OBSERVATION (LIVE PORTAL):", fill="#BF2600", font=font_bold)
draw.text((775, 160), "1. No Confirmation Dialog on Row Removal", fill="#172B4D", font=font_bold)
draw.text((790, 180), "Clicking the '-' remove icon on any holiday row\neither removes the row silently with no confirmation,\nor provides no protection against accidental loss.", fill="#42526E", font=font_reg)

draw.text((775, 235), "2. Accidental Data Loss Risk", fill="#172B4D", font=font_bold)
draw.text((790, 255), "Administrators entering multi-day holidays can\naccidentally wipe out entire rows with a single misclick.\nNo undo mechanism or safeguard is provided.", fill="#42526E", font=font_reg)

draw.text((775, 310), "3. Missing Success Toast Feedback", fill="#172B4D", font=font_bold)
draw.text((790, 330), "The system provides NO visual confirmation toast:\n'Removed Successfully / Holidays removed successfully'\nafter a row is deleted.", fill="#42526E", font=font_reg)

# Section 2: Expected Figma V2 Specification
draw.rectangle([(20, 435), (1180, 930)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 435), (1180, 470)], fill="#E3FCEF")
draw.text((35, 444), "EXPECTED FIGMA V2 SPECIFICATION (1 Holidays Creation - Node 9135-104238: 'Remove Holiday')", fill="#006644", font=font_section)

# Paste Figma flow image
fg_w = 1140
fg_h = int(figma_im.height * (fg_w / figma_im.width))
figma_resized = figma_im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
canvas.paste(figma_resized, (30, 485))

# Description cards under Figma
draw.rectangle([(35, 785), (395, 915)], fill="#F4F5F7", outline="#C1C7D0", width=1)
draw.text((45, 795), "Step 1: Row Removal Trigger", fill="#0747A6", font=font_bold)
draw.text((45, 820), "User clicks '-' icon next to a holiday row\n(e.g. Founding Day, Eid al-Fitr).\nThe action triggers the verification flow.", fill="#172B4D", font=font_reg)

draw.rectangle([(415, 785), (775, 915)], fill="#F4F5F7", outline="#C1C7D0", width=1)
draw.text((425, 795), "Step 2: Dedicated Confirmation Modal", fill="#0747A6", font=font_bold)
draw.text((425, 820), "Dialog: 'Remove'\nBody: 'Are you sure you want to remove this\nholiday?'\nActions: [Cancel] and [Remove] (Destructive).", fill="#172B4D", font=font_reg)

draw.rectangle([(795, 785), (1165, 915)], fill="#F4F5F7", outline="#C1C7D0", width=1)
draw.text((805, 795), "Step 3: Feedback Toast Notification", fill="#0747A6", font=font_bold)
draw.text((805, 820), "Upon confirming removal:\n- Row is cleanly removed from table\n- Green toast: 'Removed Successfully /\nHolidays removed successfully' confirms action.", fill="#172B4D", font=font_reg)

canvas.save(out_path)
print("Saved annotated evidence to:", out_path)
