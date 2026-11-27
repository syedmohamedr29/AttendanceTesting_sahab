# -*- coding: utf-8 -*-
"""
Generates annotated screenshots for:
1. UI-DEFECT-102: Overtime Policy Duplicate Active Records in Ledger on Edit (P1 - CRITICAL)
2. UI-DEFECT-103: Overtime Policy Unlocalized English in Arabic RTL Mode (P2 - HIGH)
3. UI-DEFECT-104: Overtime Policy Buffer Duration Missing Inline Validation (P2 - HIGH)
"""

import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated"
os.makedirs(OUT_DIR, exist_ok=True)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_section = ImageFont.truetype("arialbd.ttf", 15)
    font_bold = ImageFont.truetype("arialbd.ttf", 12)
    font_reg = ImageFont.truetype("arial.ttf", 11)
except Exception:
    font_title = font_section = font_bold = font_reg = ImageFont.load_default()

# -------------------------------------------------------------
# 1. UI-DEFECT-102: OVERTIME LEDGER DUPLICATE ACTIVE RECORDS
# -------------------------------------------------------------
def make_overtime_ledger():
    out_path = os.path.join(OUT_DIR, "annotated_overtime_ledger_duplicate_active.png")
    act_path = "scratch/overtime_audit_results/verified_overtime_arabic_table.png"
    im_act = Image.open(act_path)

    canvas = Image.new("RGB", (1400, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    draw.rectangle([(0, 0), (1400, 50)], fill="#DE350B")
    draw.text((20, 14), "UI-DEFECT-102: Overtime Policy Backend Ledger Fails to Deactivate Previous Record on Edit (Duplicate Active Policies)", fill="#FFFFFF", font=font_title)

    # Main image
    draw.rectangle([(20, 65), (1380, 580)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (1380, 105)], fill="#FFEBE6")
    draw.text((35, 74), "ACTUAL SCREENSHOT: Overtime Table Showing 3 Colliding Active Records for the Same Policy", fill="#DE350B", font=font_section)

    act_w = 800
    act_h = int(im_act.height * (act_w / im_act.width))
    canvas.paste(im_act.resize((act_w, act_h), Image.Resampling.LANCZOS), (35, 115))

    # Right annotations
    draw.rectangle([(860, 115), (1360, 560)], fill="#FFEBE6", outline="#FFBDAD", width=2)
    draw.text((880, 130), "CRITICAL ARCHITECTURAL FLAW", fill="#DE350B", font=font_section)
    notes = [
        "1. Missing Ledger Deactivation: When modifying an",
        "   Overtime policy setting (e.g. 1.5x -> 2.0x -> 2.5x),",
        "   the backend creates a new document but fails to set",
        "   'isActive: false' on the previous record in MongoDB.",
        "",
        "2. Multiple Active Policies: GET /api/companies/.../attpolicies",
        "   returns ALL versions as active (isActive: true).",
        "   The UI table displays 3 rows with identical names:",
        "   • Overtime Audit 3697 (Working day: 1.5x)",
        "   • Overtime Audit 3697 (Working day: 2x)",
        "   • Overtime Audit 3697 (Working day: 2.5x)",
        "",
        "3. High Impact on Payroll & Shifts: Having conflicting",
        "   active overtime policies causes non-deterministic",
        "   overtime rate calculation in payroll.",
        "",
        "4. Exact Parity: Replicates UI-DEFECT-85 on Break Policy."
    ]
    ny = 170
    for line in notes:
        draw.text((880, ny), line, fill="#172B4D", font=font_reg)
        ny += 22

    # Bottom Analysis Box
    draw.rectangle([(20, 600), (1380, 920)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 600), (1380, 640)], fill="#091E42")
    draw.text((35, 610), "TECHNICAL ROOT CAUSE & EXPECTED RESOLUTION", fill="#FFFFFF", font=font_section)

    details = [
        "• Root Cause: Policy edit mutation executes an INSERT rather than an UPDATE, or omits: updateMany({ CompanyId: cid, Id: oldId }, { $set: { IsActive: false } }).",
        "• API Evidence: Endpoint 'GET /api/companies/{companyId}/attpolicies?state=active&type=overtime' returns 3 active records for same policy name.",
        "• Expected Result: Editing a policy must either update the record in-place, or atomically deactivate the prior ledger record ('isActive: false').",
        "• Table State: The Overtime table must only render exactly ONE active entry per policy."
    ]
    dy = 660
    for d in details:
        draw.text((40, dy), d, fill="#091E42", font=font_bold if "•" in d else font_reg)
        dy += 35

    canvas.save(out_path)
    print(f"Saved: {out_path}")

# -------------------------------------------------------------
# 2. UI-DEFECT-103: OVERTIME UNLOCALIZED ARABIC RTL MODE
# -------------------------------------------------------------
def make_overtime_unlocalized_arabic():
    out_path = os.path.join(OUT_DIR, "annotated_overtime_unlocalized_arabic.png")
    act_path = "scratch/overtime_audit_results/verified_overtime_arabic_table.png"
    im_act = Image.open(act_path)

    canvas = Image.new("RGB", (1400, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    draw.rectangle([(0, 0), (1400, 50)], fill="#FF8B00")
    draw.text((20, 14), "UI-DEFECT-103: Overtime Policy: Table Badges, Rule Labels, Card Header, & Toasts Unlocalized in Arabic RTL Mode", fill="#FFFFFF", font=font_title)

    draw.rectangle([(20, 65), (1380, 580)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (1380, 105)], fill="#FFF0B3")
    draw.text((35, 74), "ACTUAL SCREENSHOT: Overtime Table in Arabic RTL Mode Containing Hardcoded English Strings", fill="#172B4D", font=font_section)

    act_w = 800
    act_h = int(im_act.height * (act_w / im_act.width))
    canvas.paste(im_act.resize((act_w, act_h), Image.Resampling.LANCZOS), (35, 115))

    # Right annotations
    draw.rectangle([(860, 115), (1360, 560)], fill="#FFF0B3", outline="#FFE380", width=2)
    draw.text((880, 130), "UNLOCALIZED STRINGS IN ARABIC VIEW", fill="#172B4D", font=font_section)
    notes = [
        "1. Table Rule String: 'All Extra Time' renders in English",
        "   instead of Arabic 'جميع الساعات الإضافية'.",
        "",
        "2. Multiplier Badge: 'Working day: 1.5x' renders in",
        "   English instead of Arabic 'يوم عمل: 1.5x'.",
        "",
        "3. Card Header: 'Overtime Policy list' renders in English",
        "   instead of Arabic 'قائمة سياسات العمل الإضافي'.",
        "",
        "4. Operational Toasts: Create and Edit toasts display in",
        "   English ('Success' / 'Overtime policy created') instead",
        "   of Arabic 'تم إنشاء سياسة العمل الإضافي بنجاح'.",
        "",
        "5. Exact Parity: Matches UI-DEFECT-83 (Break) and",
        "   UI-DEFECT-94 (Grace Period)."
    ]
    ny = 170
    for line in notes:
        draw.text((880, ny), line, fill="#172B4D", font=font_reg)
        ny += 22

    # Bottom Analysis Box
    draw.rectangle([(20, 600), (1380, 920)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 600), (1380, 640)], fill="#091E42")
    draw.text((35, 610), "EXPECTED ARABIC LOCALIZATION SPECIFICATION", fill="#FFFFFF", font=font_section)

    details = [
        "• All UI strings across the Overtime module must be localized via Angular i18n / transloco when document dir='rtl'.",
        "• Table rule cell must display: 'جميع الساعات الإضافية' for All Extra Hours, 'قبل بدء الوردية' for Before Shift Starts.",
        "• Multiplier badge must display: 'يوم عمل: 1.5x', 'يوم راحة: 2x', 'عطلة رسمية: 2.5x'.",
        "• Toast notifications must display localized title and body: 'تم إنشاء سياسة العمل الإضافي بنجاح' / 'تم تعديل سياسة العمل الإضافي بنجاح'."
    ]
    dy = 660
    for d in details:
        draw.text((40, dy), d, fill="#091E42", font=font_bold if "•" in d else font_reg)
        dy += 35

    canvas.save(out_path)
    print(f"Saved: {out_path}")

# -------------------------------------------------------------
# 3. UI-DEFECT-104: BUFFER DURATION MISSING INLINE VALIDATION
# -------------------------------------------------------------
def make_overtime_buffer_validation():
    out_path = os.path.join(OUT_DIR, "annotated_overtime_buffer_validation.png")
    act_path = "scratch/overtime_audit/04_overtime_create_toast.png"
    im_act = Image.open(act_path)

    canvas = Image.new("RGB", (1400, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    draw.rectangle([(0, 0), (1400, 50)], fill="#FF8B00")
    draw.text((20, 14), "UI-DEFECT-104: Overtime Policy: Buffer Time Checkbox Triggers Error Toast with Zero Inline Field Highlighting", fill="#FFFFFF", font=font_title)

    draw.rectangle([(20, 65), (1380, 580)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (1380, 105)], fill="#FFEBE6")
    draw.text((35, 74), "ACTUAL SCREENSHOT: Toast Displays 'Please enter a valid buffer duration' with Zero Form Field Highlighting", fill="#DE350B", font=font_section)

    act_w = 800
    act_h = int(im_act.height * (act_w / im_act.width))
    canvas.paste(im_act.resize((act_w, act_h), Image.Resampling.LANCZOS), (35, 115))

    # Right annotations
    draw.rectangle([(860, 115), (1360, 560)], fill="#FFF0B3", outline="#FFE380", width=2)
    draw.text((880, 130), "VALIDATION DISCREPANCY DETAILS", fill="#172B4D", font=font_section)
    notes = [
        "1. Toast Error Without Field Indicator: Checking",
        "   'Set a buffer time before overtime starts' and clicking",
        "   Create produces toast: 'Please enter a valid buffer duration'.",
        "",
        "2. Zero Inline Visual Feedback: The buffer time input field",
        "   lacks red border highlighting (.ng-invalid.ng-dirty), and",
        "   has no inline error message below the input.",
        "",
        "3. Poor Usability: Users must guess which field is invalid,",
        "   especially since the drawer contains multiple controls.",
        "",
        "4. Exact Parity with UI-DEFECT-75 (Global Policy Modals:",
        "   Silent Validation Failure & Missing Inline Highlighting)."
    ]
    ny = 170
    for line in notes:
        draw.text((880, ny), line, fill="#172B4D", font=font_reg)
        ny += 22

    # Bottom Analysis Box
    draw.rectangle([(20, 600), (1380, 920)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 600), (1380, 640)], fill="#091E42")
    draw.text((35, 610), "EXPECTED INLINE VALIDATION SPECIFICATION", fill="#FFFFFF", font=font_section)

    details = [
        "• Required Behavior: When buffer time is enabled and submission occurs with empty or invalid buffer duration:",
        "  1. The input container must receive red border highlighting: 'border-color: #D92D20'.",
        "  2. An inline error label must be displayed immediately beneath the input: 'Buffer duration is required'.",
        "  3. In Arabic mode, the inline label must display: 'مدة التخزين المؤقت مطلوبة'.",
        "  4. Form submission must be prevented on client-side before dispatching invalid requests."
    ]
    dy = 660
    for d in details:
        draw.text((40, dy), d, fill="#091E42", font=font_bold if "•" in d else font_reg)
        dy += 35

    canvas.save(out_path)
    print(f"Saved: {out_path}")

if __name__ == "__main__":
    make_overtime_ledger()
    make_overtime_unlocalized_arabic()
    make_overtime_buffer_validation()
