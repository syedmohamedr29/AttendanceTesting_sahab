# -*- coding: utf-8 -*-
"""
Generates annotated evidence screenshots for:
1. UI-DEFECT-98: Overtime Policy Create Toast Mismatch
2. UI-DEFECT-99: Overtime Policy Edit Uniqueness 1505 Blocker
3. UI-DEFECT-100: Overtime Policy Delete Dead Click
4. UI-DEFECT-101: Grace Period Leave Deduction Mandatory / Missing 'Not Applicable'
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
# 1. UI-DEFECT-98: OVERTIME CREATE TOAST MISMATCH
# -------------------------------------------------------------
def make_overtime_create_toast():
    out_path = os.path.join(OUT_DIR, "annotated_overtime_create_toast.png")
    act_path = "scratch/overtime_audit_results/03_create_overtime_toast.png"
    exp_path = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795517100145_1e26b1b1.png"

    im_act = Image.open(act_path)
    im_exp = Image.open(exp_path)

    canvas = Image.new("RGB", (1400, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    # Banner
    draw.rectangle([(0, 0), (1400, 50)], fill="#DE350B")
    draw.text((20, 14), "UI-DEFECT-98: Overtime Policy Creation Toast Notification Copy, Dynamic Name Interpolation, & Icon Mismatch", fill="#FFFFFF", font=font_title)

    # Left: Actual
    draw.rectangle([(20, 65), (690, 480)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (690, 105)], fill="#FFEBE6")
    draw.text((35, 74), "ACTUAL LIVE PORTAL (sp.dev.zoolwork.com)", fill="#DE350B", font=font_section)
    act_w = 640
    act_h = int(im_act.height * (act_w / im_act.width))
    canvas.paste(im_act.resize((act_w, act_h), Image.Resampling.LANCZOS), (35, 115))
    draw.rectangle([(485, 125), (665, 185)], outline="#DE350B", width=2)
    draw.text((360, 135), "GENERIC TOAST -->", fill="#DE350B", font=font_bold)

    # Right: Expected Figma V2
    draw.rectangle([(710, 65), (1380, 480)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(710, 65), (1380, 105)], fill="#E3FCEF")
    draw.text((725, 74), "EXPECTED FIGMA DESIGN (V2_Scheduler & Policy - Node 500-53768)", fill="#006644", font=font_section)
    exp_w = 640
    exp_h = int(im_exp.height * (exp_w / im_exp.width))
    canvas.paste(im_exp.resize((exp_w, exp_h), Image.Resampling.LANCZOS), (725, 115))
    draw.rectangle([(1130, 125), (1310, 185)], outline="#006644", width=2)
    draw.text((980, 135), "DYNAMIC TOAST -->", fill="#006644", font=font_bold)

    # Bottom Callout Box
    draw.rectangle([(20, 500), (1380, 920)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 500), (1380, 540)], fill="#091E42")
    draw.text((35, 510), "EXHAUSTIVE DISCREPANCY COMPARISON MATRIX", fill="#FFFFFF", font=font_section)

    matrix = [
        ("Design Element", "Actual Live Portal Build", "Expected Figma V2 Specification", "Defect Severity / Impact"),
        ("Toast Title", "Generic 'Success'", "'Overtime Created Successfully'", "Misalignment with feature name"),
        ("Toast Subtitle", "Static 'Overtime policy created'", "Dynamic '<Policy Name> created successfully'", "Zero confirmation of policy identity"),
        ("Leading Icon", "Alert / Exclamation (!) warning icon", "Checkmark (✓) green success circle icon", "Confuses success with alert warning"),
        ("Container Styling", "Generic PrimeNG toast banner", "Custom green pill card (#E3FCEF outline)", "Inconsistent with modern V2 design system"),
        ("RTL Localization", "Displays in English even in Arabic mode", "Must render 'تم إنشاء سياسة العمل الإضافي بنجاح'", "Violates bilingual mandate for KSA")
    ]
    y = 560
    for i, row in enumerate(matrix):
        bg = "#F4F5F7" if i % 2 == 1 else "#FFFFFF"
        if i == 0: bg = "#EBECF0"
        draw.rectangle([(30, y), (1370, y + 45)], fill=bg, outline="#DFE1E6", width=1)
        draw.text((40, y + 14), row[0], fill="#091E42" if i > 0 else "#172B4D", font=font_bold if i == 0 else font_reg)
        draw.text((250, y + 14), row[1], fill="#DE350B" if i > 0 else "#172B4D", font=font_bold if i > 0 and i == 0 else font_reg)
        draw.text((620, y + 14), row[2], fill="#006644" if i > 0 else "#172B4D", font=font_bold if i > 0 and i == 0 else font_reg)
        draw.text((1050, y + 14), row[3], fill="#FF8B00" if i > 0 else "#172B4D", font=font_bold if i == 0 else font_reg)
        y += 50

    canvas.save(out_path)
    print(f"Saved: {out_path}")

# -------------------------------------------------------------
# 2. UI-DEFECT-99: OVERTIME EDIT 1505 ERROR
# -------------------------------------------------------------
def make_overtime_edit_1505():
    out_path = os.path.join(OUT_DIR, "annotated_overtime_edit_1505_error.png")
    act_path = "scratch/overtime_audit_results/07_edit_after_save_toast.png"
    im_act = Image.open(act_path)

    canvas = Image.new("RGB", (1400, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    draw.rectangle([(0, 0), (1400, 50)], fill="#DE350B")
    draw.text((20, 14), "UI-DEFECT-99: Overtime Policy Edit Fails with Cit.Attendance:1505 Uniqueness Error (Self-Conflict Blocker)", fill="#FFFFFF", font=font_title)

    # Main view
    draw.rectangle([(20, 65), (1380, 580)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (1380, 105)], fill="#FFEBE6")
    draw.text((35, 74), "ACTUAL SCREENSHOT: Overtime Edit Form Stuck Open with Cit.Attendance:1505 Duplicate Error Toast", fill="#DE350B", font=font_section)

    act_w = 800
    act_h = int(im_act.height * (act_w / im_act.width))
    canvas.paste(im_act.resize((act_w, act_h), Image.Resampling.LANCZOS), (35, 115))

    # Right annotations
    draw.rectangle([(860, 115), (1360, 560)], fill="#FFF0B3", outline="#FFE380", width=2)
    draw.text((880, 130), "ROOT CAUSE & IMPACT BREAKDOWN", fill="#172B4D", font=font_section)
    notes = [
        "1. Backend Self-Conflict: When editing an active policy,",
        "   the uniqueness validator checks: 'Does any active policy",
        "   have these settings?'. It fails to exclude the ID being",
        "   edited (Id != currentPolicyId).",
        "",
        "2. Save Operation Blocked: If the user changes only the",
        "   policy name, Arabic name, or description, or clicks",
        "   'Save Changes' without changing multipliers, the backend",
        "   rejects the update with Cit.Attendance:1505.",
        "",
        "3. Modal Stuck Permanently: The drawer/modal remains stuck",
        "   open, requiring manual dismissal or forcing arbitrary changes.",
        "",
        "4. Exact Parity with Grace Period: Matches UI-DEFECT-96 on",
        "   Grace Period Policy, confirming systematic validator bug."
    ]
    ny = 170
    for line in notes:
        draw.text((880, ny), line, fill="#172B4D", font=font_reg)
        ny += 22

    # Bottom Analysis Box
    draw.rectangle([(20, 600), (1380, 920)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 600), (1380, 640)], fill="#091E42")
    draw.text((35, 610), "TECHNICAL DEFECT DETAILS & RECOMMENDED RESOLUTION", fill="#FFFFFF", font=font_section)

    details = [
        "• Error Response: HTTP 400 Bad Request | Code: Cit.Attendance:1505 | 'The policy already has exactly the same settings. Change at least one setting.'",
        "• Validator Logic Flaw: policies.Any(p => p.CompanyId == cid && p.IsActive && p.Type == Overtime && p.Settings == newSettings && p.Id != currentPolicyId)",
        "• Missing Clause: The predicate omitted 'p.Id != currentPolicyId', causing the policy to self-collide against its own database record in MongoDB.",
        "• Expected Behavior: Modifying an existing policy and saving must successfully update the policy record and return 200 OK with success toast."
    ]
    dy = 660
    for d in details:
        draw.text((40, dy), d, fill="#091E42", font=font_bold if "•" in d else font_reg)
        dy += 35

    canvas.save(out_path)
    print(f"Saved: {out_path}")

# -------------------------------------------------------------
# 3. UI-DEFECT-100: OVERTIME DELETE DEAD CLICK
# -------------------------------------------------------------
def make_overtime_delete_dead_click():
    out_path = os.path.join(OUT_DIR, "annotated_overtime_delete_dead_click.png")
    act_path = "scratch/overtime_audit_results/step_delete_modal.png"
    im_act = Image.open(act_path)

    canvas = Image.new("RGB", (1400, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    draw.rectangle([(0, 0), (1400, 50)], fill="#DE350B")
    draw.text((20, 14), "UI-DEFECT-100: Overtime Policy Delete Action in Row / Dialog is Completely Non-Functional (Dead Click, 0 API Calls)", fill="#FFFFFF", font=font_title)

    draw.rectangle([(20, 65), (1380, 580)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (1380, 105)], fill="#FFEBE6")
    draw.text((35, 74), "ACTUAL SCREENSHOT: Delete Dialog Confirm Button Triggered with Zero Network Requests Dispatched", fill="#DE350B", font=font_section)

    act_w = 800
    act_h = int(im_act.height * (act_w / im_act.width))
    canvas.paste(im_act.resize((act_w, act_h), Image.Resampling.LANCZOS), (35, 115))

    # Right annotations
    draw.rectangle([(860, 115), (1360, 560)], fill="#FFEBE6", outline="#FFBDAD", width=2)
    draw.text((880, 130), "DEAD CLICK AUDIT PROOF", fill="#DE350B", font=font_section)
    notes = [
        "1. Zero Network Requests: Clicking 'Delete' in the",
        "   confirmation modal produces 0 HTTP requests in DevTools.",
        "   The frontend event handler completely fails to invoke the",
        "   DELETE mutation endpoint.",
        "",
        "2. Policy Remains Active: The Overtime policy is never",
        "   deleted or archived; it persists permanently in the table.",
        "",
        "3. Systematic Frontend Flaw: This is the 3rd policy module",
        "   exhibiting identical dead-click deletion behavior:",
        "   • Break Policy Delete Dead Click (UI-DEFECT-87)",
        "   • Grace Period Delete Dead Click (UI-DEFECT-97)",
        "   • Overtime Policy Delete Dead Click (UI-DEFECT-100)",
        "",
        "4. Total QA / Admin Blocker: Obsolete or invalid test",
        "   overtime policies can never be removed by users."
    ]
    ny = 170
    for line in notes:
        draw.text((880, ny), line, fill="#172B4D", font=font_reg)
        ny += 22

    # Bottom Analysis Box
    draw.rectangle([(20, 600), (1380, 920)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 600), (1380, 640)], fill="#091E42")
    draw.text((35, 610), "EXPECTED DELETION FLOW SPECIFICATION", fill="#FFFFFF", font=font_section)

    details = [
        "• Required API Call: DELETE /api/companies/{companyId}/attpolicies/{id}",
        "• State Management: Upon receiving HTTP 200/204 response, the UI must remove the deleted row from the reactive table state.",
        "• Success Feedback: Display localized green success toast: 'Overtime policy deleted successfully' / 'تم حذف سياسة العمل الإضافي بنجاح'.",
        "• Dialog Design: Align confirmation modal with Figma V2 design system, replacing unbranded secondary styles."
    ]
    dy = 660
    for d in details:
        draw.text((40, dy), d, fill="#091E42", font=font_bold if "•" in d else font_reg)
        dy += 35

    canvas.save(out_path)
    print(f"Saved: {out_path}")

# -------------------------------------------------------------
# 4. UI-DEFECT-101: GRACE PERIOD LEAVE DEDUCTION MANDATORY
# -------------------------------------------------------------
def make_grace_period_leave_mandatory():
    out_path = os.path.join(OUT_DIR, "annotated_grace_period_leave_deduction_mandatory.png")
    user_img1 = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795520122014_dd8e25cb.png"
    user_img2 = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795521233038_571bea9a.jpg"

    im1 = Image.open(user_img1)
    im2 = Image.open(user_img2)

    canvas = Image.new("RGB", (1400, 950), color="#F4F5F7")
    draw = ImageDraw.Draw(canvas)

    draw.rectangle([(0, 0), (1400, 50)], fill="#FF8B00")
    draw.text((20, 14), "UI-DEFECT-101: Grace Period Policy: Forced Mandatory Leave Type Deduction When User Does Not Wish to Deduct Leave", fill="#FFFFFF", font=font_title)

    # Left: User Upload 1
    draw.rectangle([(20, 65), (690, 560)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 65), (690, 105)], fill="#FFF0B3")
    draw.text((35, 74), "USER EVIDENCE 1: Forced Leave Type Selection with Deduct 0 Days", fill="#172B4D", font=font_section)
    w1 = 640
    h1 = int(im1.height * (w1 / im1.width))
    if h1 > 440:
        h1 = 440
        w1 = int(im1.width * (h1 / im1.height))
    canvas.paste(im1.resize((w1, h1), Image.Resampling.LANCZOS), (35, 115))

    # Right: User Upload 2
    draw.rectangle([(710, 65), (1380, 560)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(710, 65), (1380, 105)], fill="#FFEBE6")
    draw.text((725, 74), "USER EVIDENCE 2: Edit Flow Stuck with Mandated Casual Leave & 1505 Error", fill="#DE350B", font=font_section)
    w2 = 640
    h2 = int(im2.height * (w2 / im2.width))
    if h2 > 440:
        h2 = 440
        w2 = int(im2.width * (h2 / im2.height))
    canvas.paste(im2.resize((w2, h2), Image.Resampling.LANCZOS), (725, 115))

    # Bottom Analysis Box
    draw.rectangle([(20, 580), (1380, 920)], fill="#FFFFFF", outline="#DFE1E6", width=1)
    draw.rectangle([(20, 580), (1380, 620)], fill="#091E42")
    draw.text((35, 590), "ROOT CAUSE ANALYSIS: BACKEND SCHEMA VS FRONTEND MANDATE", fill="#FFFFFF", font=font_section)

    points = [
        "1. Backend Design Supports Optionality: In GracePeriodPolicyDto, GracePeriodLeaveDeductionType explicitly includes '0 = NotApplicable'.",
        "   The backend architected leave deduction to be optional for companies that only want tardiness deviation tracking without deducting balances.",
        "2. Frontend Forces Mandatory Selection: The UI dropdown only presents ['Annual Leave', 'Casual Leave', 'Sick Leave'] with no 'Not Applicable' or 'None' option.",
        "   Even when an admin configures 'Deduct 0 day(s)', the UI forces them to select an active leave type, creating confusing and invalid HR records.",
        "3. Legal & Compliance Risk (Saudi Labor Law): Deducting attendance tardiness from Sick Leave (Article 117) or Annual Leave (Article 109) violates statutory labor standards.",
        "4. Recommended Fix: Add 'Not Applicable' (value 0) to the Leave Type dropdown, or make the leave deduction section toggleable via a checkbox ('Deduct from leave balance')."
    ]
    py = 635
    for p in points:
        draw.text((35, py), p, fill="#091E42", font=font_bold if p.startswith(("1.", "2.", "3.", "4.")) else font_reg)
        py += 40

    canvas.save(out_path)
    print(f"Saved: {out_path}")

if __name__ == "__main__":
    make_overtime_create_toast()
    make_overtime_edit_1505()
    make_overtime_delete_dead_click()
    make_grace_period_leave_mandatory()
