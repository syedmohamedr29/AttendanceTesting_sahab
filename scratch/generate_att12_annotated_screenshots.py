# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs("UI Defects/screenshots/annotated", exist_ok=True)
os.makedirs("UI Defects/screenshots/attendance_12", exist_ok=True)

# 1. Copy key Attendance 12 screenshots to UI Defects/screenshots/attendance_12/
pairs = [
    ("scratch/att12_fixed_ready.png", "UI Defects/screenshots/attendance_12/att12_fixed_ready.png"),
    ("scratch/att12_fixed_submitted.png", "UI Defects/screenshots/attendance_12/att12_fixed_submitted.png"),
    ("scratch/att12_flexi_ready.png", "UI Defects/screenshots/attendance_12/att12_flexi_ready.png"),
    ("scratch/att12_split_ready.png", "UI Defects/screenshots/attendance_12/att12_split_ready.png"),
    ("scratch/templates_tab_live.png", "UI Defects/screenshots/attendance_12/att12_templates_tab_live.png"),
    ("scratch/fixed_edit_screen.png", "UI Defects/screenshots/attendance_12/att12_fixed_edit_screen.png"),
    ("scratch/company_ws_filled.png", "UI Defects/screenshots/attendance_12/att12_company_ws_filled.png"),
]

for src, dst in pairs:
    if os.path.exists(src):
        img = Image.open(src)
        img.save(dst)
        print(f"Copied {src} -> {dst}")

# 2. Generate Red-line Annotated Screenshots
# A. Split Shift Disabled Submit Defect
if os.path.exists("scratch/att12_split_ready.png"):
    img = Image.open("scratch/att12_split_ready.png").convert("RGB")
    draw = ImageDraw.Draw(img)
    w, h = img.size
    
    # Red rectangle around disabled Add Shift button at bottom right
    # Add Shift button is at bottom right: x around 1400..1550, y around 1000..1150
    draw.rectangle([w - 300, h - 120, w - 40, h - 30], outline="red", width=6)
    
    # Red rectangle around split time intervals
    draw.rectangle([50, 450, w - 450, 750], outline="red", width=5)
    
    img.save("UI Defects/screenshots/annotated/annotated_actual_split_disabled_submit.png")
    print("Saved annotated_actual_split_disabled_submit.png")

# B. Empty Calendar Copy Mismatch (Actual Attachment 1 vs Expected Attachment 2)
# User uploaded:
# media_1794991605295_63908c58.png (Actual)
# media_1794991614091_92b314de.png (Expected Figma)
actual_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1794991605295_63908c58.png"
expected_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1794991614091_92b314de.png"

if os.path.exists(actual_path) and os.path.exists(expected_path):
    act_img = Image.open(actual_path).convert("RGB")
    exp_img = Image.open(expected_path).convert("RGB")
    
    # Draw red rectangle on actual around copy and button
    act_draw = ImageDraw.Draw(act_img)
    aw, ah = act_img.size
    act_draw.rectangle([int(aw * 0.15), int(ah * 0.55), int(aw * 0.42), int(ah * 0.85)], outline="red", width=6)
    act_draw.rectangle([int(aw * 0.62), int(ah * 0.55), int(aw * 0.88), int(ah * 0.85)], outline="red", width=6)
    
    # Draw green rectangle on expected around copy and button
    exp_draw = ImageDraw.Draw(exp_img)
    ew, eh = exp_img.size
    exp_draw.rectangle([int(ew * 0.35), int(eh * 0.40), int(ew * 0.65), int(eh * 0.60)], outline="green", width=6)
    
    act_img.save("UI Defects/screenshots/annotated/annotated_actual_empty_calendar_copy.png")
    exp_img.save("UI Defects/screenshots/annotated/annotated_expected_empty_calendar_copy.png")
    print("Saved annotated empty calendar copy images!")

# C. Pre-populated Edit Mode Verification
if os.path.exists("scratch/fixed_edit_screen.png"):
    img = Image.open("scratch/fixed_edit_screen.png").convert("RGB")
    draw = ImageDraw.Draw(img)
    w, h = img.size
    
    # Highlight pre-populated name and disabled code
    draw.rectangle([50, 200, 600, 360], outline="green", width=5) # Name & Code
    draw.rectangle([50, 420, w - 450, 850], outline="green", width=5) # Working times
    draw.rectangle([w - 420, 200, w - 50, 650], outline="blue", width=5) # Summary card
    
    img.save("UI Defects/screenshots/annotated/annotated_actual_fixed_prepopulated_edit.png")
    print("Saved annotated_actual_fixed_prepopulated_edit.png")

# D. Live Templates List on Attendance 12
if os.path.exists("scratch/templates_tab_live.png"):
    img = Image.open("scratch/templates_tab_live.png").convert("RGB")
    draw = ImageDraw.Draw(img)
    w, h = img.size
    
    # Highlight Company Default section
    draw.rectangle([40, 250, w - 40, 420], outline="blue", width=5)
    # Highlight Attendance 12 HQ section with created Fixed & Flexible templates
    draw.rectangle([40, 430, w - 40, 750], outline="green", width=5)
    
    img.save("UI Defects/screenshots/annotated/annotated_actual_att12_templates_live.png")
    print("Saved annotated_actual_att12_templates_live.png")
