# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

# Source paths
live_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795153757498_54a8074c.png"
figma_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795158268211_fc1c2b70.png"

# Output path
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_past_days_tooltip.png"
os.makedirs(os.path.dirname(out_path), exist_ok=True)

live_im = Image.open(live_img_path)
figma_im = Image.open(figma_img_path)

# Live crop of table row
lw, lh = live_im.size
live_row = live_im.crop((int(lw * 0.05), int(lh * 0.46), int(lw * 0.98), int(lh * 0.68)))

# Figma crop of table row and tooltip
fw, fh = figma_im.size
figma_screen = figma_im.crop((int(fw * 0.49), int(fh * 0.05), int(fw * 0.95), int(fh * 0.85)))

# Target canvas: 1200 x 920
canvas = Image.new("RGB", (1200, 920), color="#F4F5F7")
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
draw.text((20, 14), "UI-DEFECT-66: Missing Informative Tooltip on Disabled Past Holiday Action Menu vs Figma V2", fill="#FFFFFF", font=font_title)

# Section 1: Actual Live UI
draw.rectangle([(20, 65), (1180, 410)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (1180, 100)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE BEHAVIOR (sp.dev.zoolwork.com) - Disabled Menu Without Tooltip / Guidance", fill="#DE350B", font=font_section)

# Paste live row
lr_w = 700
lr_h = int(live_row.height * (lr_w / live_row.width))
live_row_resized = live_row.resize((lr_w, lr_h), Image.Resampling.LANCZOS)
canvas.paste(live_row_resized, (35, 150))

# Red highlight around disabled kebab on live row
draw.rectangle([(680, 220), (718, 255)], outline="#DE350B", width=3)

# Red tooltip badge showing MISSING TOOLTIP
draw.rectangle([(510, 175), (715, 212)], fill="#DE350B", outline="#BF2600")
draw.text((520, 185), "❌ MISSING HOVER TOOLTIP", fill="#FFFFFF", font=font_bold)
# Pointer down from badge to kebab
draw.polygon([(690, 212), (705, 212), (697, 220)], fill="#DE350B")

# Annotations on live side
draw.rectangle([(760, 115), (1160, 395)], fill="#FFF0B3", outline="#FFAB00", width=2)
draw.text((775, 130), "DEFECT OBSERVATION (LIVE PORTAL):", fill="#BF2600", font=font_bold)
draw.text((775, 160), "1. Action Menu ('⋮') Disabled Without Info", fill="#172B4D", font=font_bold)
draw.text((790, 180), "On past holidays (e.g. '02 Nov - 05 Nov 2026'),\nthe kebab menu button is rendered disabled,\nbut hovering or clicking produces NO feedback.", fill="#42526E", font=font_reg)

draw.text((775, 230), "2. Zero User Guidance / UX Friction", fill="#172B4D", font=font_bold)
draw.text((790, 250), "Admins cannot discern if the control is broken,\nbuggy, or intentionally restricted by policy.\nNo HTML 'title' or tooltip component exists.", fill="#42526E", font=font_reg)

draw.text((775, 300), "3. Missing Info Popover Component", fill="#172B4D", font=font_bold)
draw.text((790, 320), "The required design system tooltip:\n'Only future holidays can be edited or deleted.'\nis completely omitted from development.", fill="#42526E", font=font_reg)

# Section 2: Expected Figma V2 Specification
draw.rectangle([(20, 425), (1180, 900)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 425), (1180, 460)], fill="#E3FCEF")
draw.text((35, 434), "EXPECTED FIGMA V2 SPECIFICATION (1 Holidays Creation - Node 9135-104238: 'Can't Edit & Delete Past days')", fill="#006644", font=font_section)

# Paste Figma screen
fs_w = 700
fs_h = int(figma_screen.height * (fs_w / figma_screen.width))
figma_resized = figma_screen.resize((fs_w, fs_h), Image.Resampling.LANCZOS)
canvas.paste(figma_resized, (35, 475))

# Annotations on Figma side
draw.rectangle([(760, 475), (1160, 885)], fill="#E3FCEF", outline="#006644", width=2)
draw.text((775, 490), "FIGMA V2 DESIGN SYSTEM SPECIFICATION:", fill="#006644", font=font_bold)

draw.text((775, 520), "1. Contextual Hover Tooltip Mandated", fill="#172B4D", font=font_bold)
draw.text((790, 540), "When hovering over disabled '⋮' on past dates\n(e.g. Founding Day - 22 Feb 2026), the UI must\ndisplay a dark tooltip anchored above the icon.", fill="#172B4D", font=font_reg)

draw.text((775, 595), "2. Exact Tooltip Copy Specification", fill="#172B4D", font=font_bold)
draw.rectangle([(790, 620), (1140, 655)], fill="#172B4D")
draw.text((800, 630), "Only future holidays can be edited or deleted.", fill="#FFFFFF", font=font_bold)

draw.text((775, 680), "3. Tooltip Styling & Accessibility Specs", fill="#172B4D", font=font_bold)
draw.text((790, 700), "- Background: Dark Charcoal / Navy (#172B4D)\n- Text: White (#FFFFFF), 12px/13px regular\n- Border Radius: 4px with downward arrow pointer\n- Trigger: Hover / Focus with instant display\n- ARIA: aria-describedby for accessibility", fill="#42526E", font=font_reg)

canvas.save(out_path)
print("Saved clean annotated evidence to:", out_path)
