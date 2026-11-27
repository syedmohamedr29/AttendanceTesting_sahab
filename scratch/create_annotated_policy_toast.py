# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

act_path = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795517093521_3449b230.png"
exp_path = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795517100145_1e26b1b1.png"
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_vs_expected_policy_toast.png"

im_act = Image.open(act_path)
im_exp = Image.open(exp_path)

canvas = Image.new("RGB", (1400, 1020), color="#F4F5F7")
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_section = ImageFont.truetype("arialbd.ttf", 15)
    font_bold = ImageFont.truetype("arialbd.ttf", 12)
    font_reg = ImageFont.truetype("arial.ttf", 11)
except Exception:
    font_title = font_section = font_bold = font_reg = ImageFont.load_default()

# Header Banner
draw.rectangle([(0, 0), (1400, 50)], fill="#DE350B")
draw.text((20, 14), "UI-DEFECT-81: Policy Creation Toast Notification Copy, Dynamic Name Interpolation, & Icon Mismatch vs Figma V2", fill="#FFFFFF", font=font_title)

# --- TOP LEFT: ACTUAL LIVE PORTAL FULL VIEW ---
draw.rectangle([(20, 65), (690, 480)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (690, 105)], fill="#FFEBE6")
draw.text((35, 74), "ACTUAL LIVE PORTAL (sp.dev.zoolwork.com)", fill="#DE350B", font=font_section)

act_target_w = 640
act_target_h = int(im_act.height * (act_target_w / im_act.width))
canvas.paste(im_act.resize((act_target_w, act_target_h), Image.Resampling.LANCZOS), (35, 115))

# Red outline on toast in actual full view
draw.rectangle([(485, 140), (665, 195)], outline="#DE350B", width=2)
draw.text((365, 145), "GENERIC TOAST -->", fill="#DE350B", font=font_bold)


# --- TOP RIGHT: EXPECTED FIGMA V2 FULL VIEW ---
draw.rectangle([(710, 65), (1380, 480)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(710, 65), (1380, 105)], fill="#E3FCEF")
draw.text((725, 74), "EXPECTED FIGMA DESIGN (V2_Scheduler & Policy - Node 500-53768)", fill="#006644", font=font_section)

exp_target_w = 640
exp_target_h = int(im_exp.height * (exp_target_w / im_exp.width))
canvas.paste(im_exp.resize((exp_target_w, exp_target_h), Image.Resampling.LANCZOS), (725, 115))

# Green outline on toast in figma full view
draw.rectangle([(1130, 135), (1310, 195)], outline="#006644", width=2)
draw.text((980, 145), "DYNAMIC TOAST -->", fill="#006644", font=font_bold)


# --- MIDDLE PANEL: ENLARGED SIDE-BY-SIDE TOAST COMPARISON ---
draw.rectangle([(20, 495), (690, 780)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 495), (690, 530)], fill="#FFEBE6")
draw.text((35, 504), "ACTUAL LIVE TOAST (ENLARGED DETAIL)", fill="#DE350B", font=font_section)

# Crop actual toast
w1, h1 = im_act.size
t1 = im_act.crop((int(w1 * 0.71), int(h1 * 0.10), int(w1 * 0.99), int(h1 * 0.22)))
t1_w = 560
t1_h = int(t1.height * (t1_w / t1.width))
canvas.paste(t1.resize((t1_w, t1_h), Image.Resampling.LANCZOS), (35, 545))

# Callouts on Actual
draw.rectangle([(35, 680), (675, 765)], fill="#FFEBE6", outline="#DE350B", width=2)
draw.text((50, 690), "DEFECTIVE ATTRIBUTES IN LIVE UI:", fill="#BF2600", font=font_bold)
draw.text((50, 710), "1. Title: Generic static text 'Success' (lacks module context)", fill="#172B4D", font=font_bold)
draw.text((50, 725), "2. Message: Hardcoded static sentence 'Break policy created'", fill="#172B4D", font=font_bold)
draw.text((50, 740), "3. Icon: Exclamation circle (!) instead of success checkmark (✓)", fill="#172B4D", font=font_bold)


draw.rectangle([(710, 495), (1380, 780)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(710, 495), (1380, 530)], fill="#E3FCEF")
draw.text((725, 504), "EXPECTED FIGMA V2 TOAST (ENLARGED DETAIL)", fill="#006644", font=font_section)

# Crop expected toast
w2, h2 = im_exp.size
t2 = im_exp.crop((int(w2 * 0.68), int(h2 * 0.06), int(w2 * 0.95), int(h2 * 0.18)))
t2_w = 560
t2_h = int(t2.height * (t2_w / t2.width))
canvas.paste(t2.resize((t2_w, t2_h), Image.Resampling.LANCZOS), (725, 545))

# Callouts on Expected
draw.rectangle([(725, 680), (1365, 765)], fill="#E3FCEF", outline="#006644", width=2)
draw.text((740, 690), "FIGMA V2 APPROVED DESIGN SPECIFICATION:", fill="#006644", font=font_bold)
draw.text((740, 710), "1. Title: Contextual heading 'Break Created Successfully'", fill="#172B4D", font=font_bold)
draw.text((740, 725), "2. Message: Dynamic interpolation: '{Policy Name} created successfully'", fill="#172B4D", font=font_bold)
draw.text((740, 740), "3. Icon: Professional green circular checkmark (✓)", fill="#172B4D", font=font_bold)


# --- BOTTOM SUMMARY CARD ---
draw.rectangle([(20, 795), (1380, 1005)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 795), (1380, 825)], fill="#F4F5F7")
draw.text((35, 803), "TOAST NOTIFICATION SPECIFICATION AUDIT & RECTIFICATION MATRIX", fill="#172B4D", font=font_bold)

# Column 1
draw.text((35, 835), "1. Toast Title Discrepancy", fill="#172B4D", font=font_bold)
draw.text((50, 852), "- Actual: Generic 'Success'.", fill="#DE350B", font=font_reg)
draw.text((50, 867), "- Expected: Module-specific Title Case: 'Break Created Successfully' (or Overtime / Grace Period).", fill="#006644", font=font_reg)

draw.text((35, 895), "2. Dynamic Policy Name Interpolation Missing", fill="#172B4D", font=font_bold)
draw.text((50, 912), "- Actual: Static hardcoded sentence 'Break policy created' ignoring the user's entered policy name.", fill="#DE350B", font=font_reg)
draw.text((50, 927), "- Expected: Injects entered name: 'Production break created successfully' per Figma specification.", fill="#006644", font=font_reg)

# Column 2
draw.text((725, 835), "3. Leading Icon Mismatch", fill="#172B4D", font=font_bold)
draw.text((740, 852), "- Actual: Exclamation mark inside circle (!), conveying warning or informational alert.", fill="#DE350B", font=font_reg)
draw.text((740, 867), "- Expected: Clean green checkmark inside circle (✓) denoting positive completion.", fill="#006644", font=font_reg)

draw.text((725, 895), "4. Global Policy Application (Overtime, Grace Period, Break)", fill="#172B4D", font=font_bold)
draw.text((740, 912), "- Standardize across all Attendance Policy tabs: Overtime, Grace Period, and Break.", fill="#0747A6", font=font_reg)
draw.text((740, 927), "- Pattern: Title = '{PolicyType} Created Successfully' | Body = '{policy_name} created successfully'.", fill="#0747A6", font=font_reg)

canvas.save(out_path)
print("Saved policy toast annotated screenshot:", out_path)
