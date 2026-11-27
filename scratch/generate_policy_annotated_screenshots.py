# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated"
os.makedirs(OUT_DIR, exist_ok=True)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_section = ImageFont.truetype("arialbd.ttf", 16)
    font_bold = ImageFont.truetype("arialbd.ttf", 13)
    font_reg = ImageFont.truetype("arial.ttf", 12)
    font_small = ImageFont.truetype("arial.ttf", 11)
except Exception:
    font_title = font_section = font_bold = font_reg = font_small = ImageFont.load_default()

# -------------------------------------------------------------
# 1. UI-DEFECT-72: Overtime Policy
# -------------------------------------------------------------
def make_defect_72():
    live_im = Image.open(r"scratch/portal_policy/actual_overtime_modal_open.png")
    figma_im = Image.open(r"scratch/figma_policy/grid/ot_1_empty_and_create.png")

    lw, lh = live_im.size
    live_drawer = live_im.crop((int(lw * 0.52), 0, lw, lh))

    fw, fh = figma_im.size
    figma_drawer = figma_im.crop((int(fw * 0.65), int(fh * 0.05), int(fw * 0.98), int(fh * 0.95)))

    canvas = Image.new("RGB", (1200, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    # Header
    draw.rectangle([(0, 0), (1200, 50)], fill="#0747A6")
    draw.text((20, 14), "UI-DEFECT-72: Overtime Policy - Calculation Formula Discrepancy & Radio Label Redundancy", fill="#FFFFFF", font=font_title)

    # Actual Side (Left)
    draw.rectangle([(20, 65), (590, 930)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (590, 105)], fill="#FFEBE6")
    draw.text((35, 74), "ACTUAL LIVE UI (sp.dev.zoolwork.com)", fill="#DE350B", font=font_section)

    ld_w = 540
    ld_h = int(live_drawer.height * (ld_w / live_drawer.width))
    if ld_h > 520:
        ld_h = 520
        ld_w = int(live_drawer.width * (ld_h / live_drawer.height))
    canvas.paste(live_drawer.resize((ld_w, ld_h), Image.Resampling.LANCZOS), (35, 115))

    # Actual callout
    draw.rectangle([(35, 655), (575, 915)], fill="#FFF0B3", outline="#FFAB00", width=2)
    draw.text((45, 665), "DEFECTS IDENTIFIED IN LIVE UI:", fill="#BF2600", font=font_bold)
    draw.text((45, 690), "1. Calculation Multipliers Implemented as Free Text Inputs", fill="#172B4D", font=font_bold)
    draw.text((55, 710), "Working day, Day off, and Holiday are text inputs prefilled with '1.5'\nand static 'x' tag instead of dropdown selectors.", fill="#42526E", font=font_reg)
    draw.text((45, 750), "2. Redundant Duplicate Bold Prefixes in Radio Options", fill="#172B4D", font=font_bold)
    draw.text((55, 770), "Live UI injects 'All Extra Hrs: All Extra Hours Worked', 'Before Shift\nStarts: Before Shift Starts', repeating the label twice.", fill="#42526E", font=font_reg)
    draw.text((45, 815), "3. Capitalization & Typography Mismatch", fill="#172B4D", font=font_bold)
    draw.text((55, 835), "Live renders 'Day off' (lowercase) instead of 'Day Off'.", fill="#42526E", font=font_reg)

    # Expected Side (Right)
    draw.rectangle([(610, 65), (1180, 930)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(610, 65), (1180, 105)], fill="#E3FCEF")
    draw.text((625, 74), "EXPECTED FIGMA V2 SPECIFICATION (Node 500-53768)", fill="#006644", font=font_section)

    fd_w = 540
    fd_h = int(figma_drawer.height * (fd_w / figma_drawer.width))
    if fd_h > 520:
        fd_h = 520
        fd_w = int(figma_drawer.width * (fd_h / figma_drawer.height))
    canvas.paste(figma_drawer.resize((fd_w, fd_h), Image.Resampling.LANCZOS), (625, 115))

    # Expected callout
    draw.rectangle([(625, 655), (1165, 915)], fill="#E3FCEF", outline="#006644", width=2)
    draw.text((635, 665), "FIGMA V2 APPROVED DESIGN SPECIFICATION:", fill="#006644", font=font_bold)
    draw.text((635, 690), "1. Calculation Multipliers are Dropdown Selectors", fill="#172B4D", font=font_bold)
    draw.text((645, 710), "Figma specifies rate multiplier DROPDOWNS ('Select v' offering\n'1x', '1.5x', '2x') to restrict user to valid company rates.", fill="#42526E", font=font_reg)
    draw.text((635, 750), "2. Clean, Concise Radio Labels Without Redundancy", fill="#172B4D", font=font_bold)
    draw.text((645, 770), "Single sentences: 'All Extra Hours Worked', 'Before Shift Starts',\n'After Shift Ends', 'Both (Before & After Shift)'.", fill="#42526E", font=font_reg)
    draw.text((635, 815), "3. Consistent Title Casing", fill="#172B4D", font=font_bold)
    draw.text((645, 835), "Working day, Day Off (capitalized 'Off'), and Holiday.", fill="#42526E", font=font_reg)

    out_file = os.path.join(OUT_DIR, "annotated_actual_vs_expected_overtime_policy.png")
    canvas.save(out_file)
    print("Saved:", out_file)


# -------------------------------------------------------------
# 2. UI-DEFECT-73: Grace Period Policy
# -------------------------------------------------------------
def make_defect_73():
    live_im = Image.open(r"scratch/portal_policy/actual_grace_modal_open.png")
    figma_im = Image.open(r"scratch/figma_policy/details/grace_drawer_full.png")

    lw, lh = live_im.size
    live_drawer = live_im.crop((int(lw * 0.52), 0, lw, lh))

    fw, fh = figma_im.size
    figma_drawer = figma_im.crop((0, int(fh * 0.05), int(fw * 0.40), int(fh * 0.95)))

    canvas = Image.new("RGB", (1200, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    # Header
    draw.rectangle([(0, 0), (1200, 50)], fill="#0747A6")
    draw.text((20, 14), "UI-DEFECT-73: Grace Period Policy - Form Control Mismatch & Missing '+ Add Leave' Multi-Tier Flow", fill="#FFFFFF", font=font_title)

    # Actual Side (Left)
    draw.rectangle([(20, 65), (590, 930)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (590, 105)], fill="#FFEBE6")
    draw.text((35, 74), "ACTUAL LIVE UI (sp.dev.zoolwork.com)", fill="#DE350B", font=font_section)

    ld_w = 540
    ld_h = int(live_drawer.height * (ld_w / live_drawer.width))
    if ld_h > 520:
        ld_h = 520
        ld_w = int(live_drawer.width * (ld_h / live_drawer.height))
    canvas.paste(live_drawer.resize((ld_w, ld_h), Image.Resampling.LANCZOS), (35, 115))

    # Actual callout
    draw.rectangle([(35, 655), (575, 915)], fill="#FFF0B3", outline="#FFAB00", width=2)
    draw.text((45, 665), "DEFECTS IDENTIFIED IN LIVE UI:", fill="#BF2600", font=font_bold)
    draw.text((45, 690), "1. Deviation Inputs Implemented as Dropdowns Instead of Inputs", fill="#172B4D", font=font_bold)
    draw.text((55, 710), "Late check-in & Early check-out are dropdown selects ('Select v')\ninstead of flexible numeric text inputs with 'Mins' suffix.", fill="#42526E", font=font_reg)
    draw.text((45, 750), "2. Complete Omission of '+ Add Leave' Button", fill="#172B4D", font=font_bold)
    draw.text((55, 770), "Live UI provides only a single static leave deduction row. Admins\ncannot add multiple sequential leave balance deductions.", fill="#42526E", font=font_reg)
    draw.text((45, 815), "3. Hardcoded Defaults", fill="#172B4D", font=font_bold)
    draw.text((55, 835), "Times per defaults to 'Weekly' and Deduct defaults to '0'.", fill="#42526E", font=font_reg)

    # Expected Side (Right)
    draw.rectangle([(610, 65), (1180, 930)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(610, 65), (1180, 105)], fill="#E3FCEF")
    draw.text((625, 74), "EXPECTED FIGMA V2 SPECIFICATION (Node 500-53768)", fill="#006644", font=font_section)

    fd_w = 540
    fd_h = int(figma_drawer.height * (fd_w / figma_drawer.width))
    if fd_h > 520:
        fd_h = 520
        fd_w = int(figma_drawer.width * (fd_h / figma_drawer.height))
    canvas.paste(figma_drawer.resize((fd_w, fd_h), Image.Resampling.LANCZOS), (625, 115))

    # Expected callout
    draw.rectangle([(625, 655), (1165, 915)], fill="#E3FCEF", outline="#006644", width=2)
    draw.text((635, 665), "FIGMA V2 APPROVED DESIGN SPECIFICATION:", fill="#006644", font=font_bold)
    draw.text((635, 690), "1. Deviation Thresholds are Numeric Text Inputs", fill="#172B4D", font=font_bold)
    draw.text((645, 710), "Late check-in and Early check-out have text inputs with placeholder\n'[ e.g. 15 ] Mins' for flexible threshold entry.", fill="#42526E", font=font_reg)
    draw.text((635, 750), "2. '+ Add Leave' Multi-Tier Balance Allocation", fill="#172B4D", font=font_bold)
    draw.text((645, 770), "Allows adding multiple leave balance deductions (e.g. 1st Annual Leave,\n2nd Casual Leave) before falling back to unpaid Absent.", fill="#42526E", font=font_reg)
    draw.text((635, 815), "3. Frequency Dropdown Selector", fill="#172B4D", font=font_bold)
    draw.text((645, 835), "'times per' is a clean dropdown offering Weekly, Bi-Weekly, Monthly.", fill="#42526E", font=font_reg)

    out_file = os.path.join(OUT_DIR, "annotated_actual_vs_expected_grace_period_policy.png")
    canvas.save(out_file)
    print("Saved:", out_file)


# -------------------------------------------------------------
# 3. UI-DEFECT-74: Break Policy
# -------------------------------------------------------------
def make_defect_74():
    live_im = Image.open(r"scratch/portal_policy/actual_break_modal_open.png")
    figma_im = Image.open(r"scratch/figma_policy/break_rows/break_row1_create.png")

    lw, lh = live_im.size
    live_drawer = live_im.crop((int(lw * 0.52), 0, lw, lh))

    fw, fh = figma_im.size
    figma_drawer = figma_im.crop((1700, 50, 2550, 1550))

    canvas = Image.new("RGB", (1200, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    # Header
    draw.rectangle([(0, 0), (1200, 50)], fill="#0747A6")
    draw.text((20, 14), "UI-DEFECT-74: Break Policy - Duration Control Mismatch, Premature Delete Icon, & Missing Placeholder", fill="#FFFFFF", font=font_title)

    # Actual Side (Left)
    draw.rectangle([(20, 65), (590, 930)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (590, 105)], fill="#FFEBE6")
    draw.text((35, 74), "ACTUAL LIVE UI (sp.dev.zoolwork.com)", fill="#DE350B", font=font_section)

    ld_w = 540
    ld_h = int(live_drawer.height * (ld_w / live_drawer.width))
    if ld_h > 520:
        ld_h = 520
        ld_w = int(live_drawer.width * (ld_h / live_drawer.height))
    canvas.paste(live_drawer.resize((ld_w, ld_h), Image.Resampling.LANCZOS), (35, 115))

    # Actual callout
    draw.rectangle([(35, 655), (575, 915)], fill="#FFF0B3", outline="#FFAB00", width=2)
    draw.text((45, 665), "DEFECTS IDENTIFIED IN LIVE UI:", fill="#BF2600", font=font_bold)
    draw.text((45, 690), "1. Break Duration Restricted to Rigid Dropdown Presets", fill="#172B4D", font=font_bold)
    draw.text((55, 710), "Live portal forces a dropdown ('30 Mins v') with 15-minute intervals,\npreventing custom durations like 10, 20, 25 mins.", fill="#42526E", font=font_reg)
    draw.text((45, 750), "2. Premature Disabled Delete Row Icon (-) on Row 1", fill="#172B4D", font=font_bold)
    draw.text((55, 770), "Live UI renders a disabled '-' icon on the first single row.\nRow 1 is mandatory and should not display any delete icon.", fill="#42526E", font=font_reg)
    draw.text((45, 815), "3. Missing Arabic Name Placeholder", fill="#172B4D", font=font_bold)
    draw.text((55, 835), "Arabic input field in the drawer has no placeholder text.", fill="#42526E", font=font_reg)

    # Expected Side (Right)
    draw.rectangle([(610, 65), (1180, 930)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(610, 65), (1180, 105)], fill="#E3FCEF")
    draw.text((625, 74), "EXPECTED FIGMA V2 SPECIFICATION (Node 500-53768)", fill="#006644", font=font_section)

    fd_w = 540
    fd_h = int(figma_drawer.height * (fd_w / figma_drawer.width))
    if fd_h > 520:
        fd_h = 520
        fd_w = int(figma_drawer.width * (fd_h / figma_drawer.height))
    canvas.paste(figma_drawer.resize((fd_w, fd_h), Image.Resampling.LANCZOS), (625, 115))

    # Expected callout
    draw.rectangle([(625, 655), (1165, 915)], fill="#E3FCEF", outline="#006644", width=2)
    draw.text((635, 665), "FIGMA V2 APPROVED DESIGN SPECIFICATION:", fill="#006644", font=font_bold)
    draw.text((635, 690), "1. Break Duration is a Numeric Input with 'mins' Suffix", fill="#172B4D", font=font_bold)
    draw.text((645, 710), "Figma specifies numeric text input '[ e.g. 30 ] mins', supporting any\ncustom duration required by company policy.", fill="#42526E", font=font_reg)
    draw.text((635, 750), "2. Row 1 Has NO Delete Icon", fill="#172B4D", font=font_bold)
    draw.text((645, 770), "Delete icon (-) only appears on Row 2+ when multiple breaks exist,\nas confirmed in Figma Row 2 Break specifications.", fill="#42526E", font=font_reg)
    draw.text((635, 815), "3. Arabic Placeholder Specified", fill="#172B4D", font=font_bold)
    draw.text((645, 835), "Arabic break name field features placeholder 'الإسكان'.", fill="#42526E", font=font_reg)

    out_file = os.path.join(OUT_DIR, "annotated_actual_vs_expected_break_policy.png")
    canvas.save(out_file)
    print("Saved:", out_file)


# -------------------------------------------------------------
# 4. UI-DEFECT-75: Global Policy Modals Silent Validation
# -------------------------------------------------------------
def make_defect_75():
    live_im_ot = Image.open(r"scratch/portal_policy/actual_overtime_modal_validation.png")
    live_im_br = Image.open(r"scratch/portal_policy/actual_break_modal_validation.png")

    lw, lh = live_im_ot.size
    ot_crop = live_im_ot.crop((int(lw * 0.45), 0, lw, int(lh * 0.65)))
    br_crop = live_im_br.crop((int(lw * 0.45), 0, lw, int(lh * 0.65)))

    canvas = Image.new("RGB", (1200, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    # Header
    draw.rectangle([(0, 0), (1200, 50)], fill="#DE350B")
    draw.text((20, 14), "UI-DEFECT-75: Global Policy Modals - Silent Validation Failure & Missing Inline Field Error Highlighting", fill="#FFFFFF", font=font_title)

    # Actual Overtime Validation (Left)
    draw.rectangle([(20, 65), (590, 520)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (590, 105)], fill="#FFEBE6")
    draw.text((35, 74), "OVERTIME MODAL VALIDATION ATTEMPT", fill="#DE350B", font=font_section)

    ot_w = 540
    ot_h = int(ot_crop.height * (ot_w / ot_crop.width))
    if ot_h > 400:
        ot_h = 400
        ot_w = int(ot_crop.width * (ot_h / ot_crop.height))
    canvas.paste(ot_crop.resize((ot_w, ot_h), Image.Resampling.LANCZOS), (35, 115))

    # Actual Break Validation (Right)
    draw.rectangle([(610, 65), (1180, 520)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(610, 65), (1180, 105)], fill="#FFEBE6")
    draw.text((625, 74), "BREAK MODAL VALIDATION ATTEMPT", fill="#DE350B", font=font_section)

    br_w = 540
    br_h = int(br_crop.height * (br_w / br_crop.width))
    if br_h > 400:
        br_h = 400
        br_w = int(br_crop.width * (br_h / br_crop.height))
    canvas.paste(br_crop.resize((br_w, br_h), Image.Resampling.LANCZOS), (625, 115))

    # Bottom Detailed Analysis Card
    draw.rectangle([(20, 540), (1180, 930)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 540), (1180, 580)], fill="#FFEBE6")
    draw.text((35, 550), "COMPREHENSIVE DEFECT ROOT CAUSE & BEHAVIORAL ANALYSIS", fill="#DE350B", font=font_section)

    draw.rectangle([(35, 595), (1165, 915)], fill="#FFF0B3", outline="#FFAB00", width=2)
    draw.text((50, 610), "CORE DEFECT BREAKDOWN ACROSS ALL 3 POLICY CREATION DRAWERS:", fill="#BF2600", font=font_bold)

    draw.text((50, 640), "1. Zero Inline Visual Feedback on Required Fields", fill="#172B4D", font=font_bold)
    draw.text((65, 660), "When user clicks 'Create' without entering 'Policy Name', ONLY a transient top-right floating toast appears.\nThe Policy Name input field receives NO red outline, NO border color change, and NO inline helper error message.", fill="#42526E", font=font_reg)

    draw.text((50, 710), "2. Silent Validation Failure on Sub-Rules & Calculation Formula", fill="#172B4D", font=font_bold)
    draw.text((65, 730), "If sub-rules (e.g. calculation formula multiplier, deviation criteria, or leave allocation) are unconfigured,\nclicking 'Create' produces ZERO action: no toast notification appears, no inline errors show, and no network request\nis dispatched. The UI appears frozen / dead-clicked.", fill="#42526E", font=font_reg)

    draw.text((50, 795), "3. Violation of Enterprise Design & Accessibility Guidelines", fill="#172B4D", font=font_bold)
    draw.text((65, 815), "Users relying on form indicators cannot identify which specific fields blocked form submission.\nExpected: Persistent red field border (#DE350B) with inline text 'Policy Name is required' and field-level validation.", fill="#42526E", font=font_reg)

    out_file = os.path.join(OUT_DIR, "annotated_actual_vs_expected_policy_silent_validation.png")
    canvas.save(out_file)
    print("Saved:", out_file)


# -------------------------------------------------------------
# 5. UI-DEFECT-76: Policy List Table Card Header CTA Mislabeled
# -------------------------------------------------------------
def make_defect_76():
    live_im = Image.open(r"scratch/portal_policy/actual_overtime_landing.png")
    figma_im = Image.open(r"scratch/figma_policy/grid/ot_1_empty_and_create.png")

    lw, lh = live_im.size
    live_header = live_im.crop((int(lw * 0.15), int(lh * 0.15), int(lw * 0.95), int(lh * 0.55)))

    fw, fh = figma_im.size
    figma_header = figma_im.crop((int(fw * 0.35), int(fh * 0.10), int(fw * 0.65), int(fh * 0.50)))

    canvas = Image.new("RGB", (1200, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    # Header
    draw.rectangle([(0, 0), (1200, 50)], fill="#0747A6")
    draw.text((20, 14), "UI-DEFECT-76: Policy List Table Card Header CTA Mislabeled & Capitalization Inconsistency", fill="#FFFFFF", font=font_title)

    # Actual Side (Left)
    draw.rectangle([(20, 65), (590, 550)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (590, 105)], fill="#FFEBE6")
    draw.text((35, 74), "ACTUAL LIVE UI (sp.dev.zoolwork.com)", fill="#DE350B", font=font_section)

    lh_w = 540
    lh_h = int(live_header.height * (lh_w / live_header.width))
    if lh_h > 420:
        lh_h = 420
        lh_w = int(live_header.width * (lh_h / live_header.height))
    canvas.paste(live_header.resize((lh_w, lh_h), Image.Resampling.LANCZOS), (35, 115))

    # Expected Side (Right)
    draw.rectangle([(610, 65), (1180, 550)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(610, 65), (1180, 105)], fill="#E3FCEF")
    draw.text((625, 74), "EXPECTED FIGMA V2 SPECIFICATION (Node 500-53768)", fill="#006644", font=font_section)

    fh_w = 540
    fh_h = int(figma_header.height * (fh_w / figma_header.width))
    if fh_h > 420:
        fh_h = 420
        fh_w = int(figma_header.width * (fh_h / figma_header.height))
    canvas.paste(figma_header.resize((fh_w, fh_h), Image.Resampling.LANCZOS), (625, 115))

    # Bottom Detailed Analysis Card
    draw.rectangle([(20, 570), (1180, 930)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 570), (1180, 610)], fill="#EAE6FF")
    draw.text((35, 580), "DEFECT ANALYSIS & SPECIFICATION MISMATCH", fill="#403294", font=font_section)

    draw.rectangle([(35, 625), (1165, 915)], fill="#F4F5F7", outline="#DFE1E6", width=2)
    draw.text((50, 640), "KEY FINDINGS:", fill="#172B4D", font=font_bold)

    draw.text((50, 670), "1. Primary Action Button Mislabeled as 'Create' Instead of 'Create Policy'", fill="#172B4D", font=font_bold)
    draw.text((65, 690), "In the live portal across Overtime, Grace Period, and Break policy tables, the primary CTA button\nis labeled simply 'Create'. In approved Figma V2, it is explicitly labeled 'Create Policy'.", fill="#42526E", font=font_reg)

    draw.text((50, 740), "2. Capitalization Discrepancy Across Tab Headers in Figma Specification", fill="#172B4D", font=font_bold)
    draw.text((65, 760), "Figma V2 displays inconsistent title casing across tabs:\n- Overtime: 'Overtime Policy list'\n- Grace Period: 'Grace period Policy list'\n- Break: 'Break Policy List'\nRecommendation: Standardize title casing across all policy headers to Title Case: 'Overtime Policy List'.", fill="#42526E", font=font_reg)

    out_file = os.path.join(OUT_DIR, "annotated_actual_vs_expected_policy_table_cta.png")
    canvas.save(out_file)
    print("Saved:", out_file)


if __name__ == "__main__":
    make_defect_72()
    make_defect_73()
    make_defect_74()
    make_defect_75()
    make_defect_76()
    print("All 5 policy annotated screenshots generated successfully!")
