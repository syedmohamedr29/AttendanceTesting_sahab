# -*- coding: utf-8 -*-
import json
import re

path = "scratch/defects_full_data.py"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

match = re.search(r"DEFECTS_DATA\s*=\s*(\[.*?\])\s*(?:\n\n|\Z)", content, re.DOTALL)
if not match:
    print("[ERROR] DEFECTS_DATA array not found!")
    exit(1)

defects = json.loads(match.group(1))
existing_ids = set(d["id"] for d in defects)

new_defects = [
  {
    "id": "UI-DEFECT-102",
    "date": "25-Nov-2026",
    "sev": "P1 - CRITICAL",
    "color": "Red",
    "module": "Attendance Policy — Overtime (Ledger Deactivation Failure)",
    "title": "CRITICAL ARCHITECTURAL / API BLOCKER: Overtime Policy Backend Ledger Fails to Deactivate Previous Record on Edit ('isActive' Remains True), Creating Duplicate Active Policies in Table and Ledger",
    "desc": "In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Overtime'), editing an existing policy setting and saving causes the backend to insert a new document while failing to set 'isActive: false' on the previous policy version: 1. Multiple Active Policies: 'GET /api/companies/{companyId}/attpolicies?state=active&type=overtime' returns multiple documents with 'isActive: true' for the same policy identity. 2. Duplicate Table Rows: The live Overtime landing page table renders 3 active rows simultaneously with identical policy names ('Overtime Audit 3697') with differing multipliers ('Working day: 1.5x', 'Working day: 2x', 'Working day: 2.5x'). 3. Payroll Calculation Corruption: Conflicting active overtime policies in the same company create non-deterministic overtime wage calculations in payroll shifts. Exact parity with UI-DEFECT-85 (Break Policy).",
    "actual_result": "1. Modifying and saving an Overtime policy leaves prior policy versions with 'isActive: true'.\n2. 'GET /attpolicies?state=active&type=overtime' returns multiple active records for the same policy.\n3. The Overtime table displays duplicate active rows for the same policy name.",
    "act_img": "annotated_overtime_ledger_duplicate_active.png",
    "act_label": "Actual Portal: Overtime Table Showing 3 Active Duplicate Rows for the Same Policy",
    "expected_result": "1. Policy modification must update MongoDB in-place or atomically set 'isActive: false' on the prior policy document.\n2. Only exactly ONE active overtime policy per configured type may exist in the active ledger.\n3. The Overtime table must display exactly one row per policy.",
    "exp_img": "figma_overtime_policy_drawer.png",
    "exp_label": "Figma V2 Spec: Clean Single Active Policy Ledger State",
    "extra_act_img": None,
    "extra_exp_label": None
  },
  {
    "id": "UI-DEFECT-103",
    "date": "25-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Attendance Policy — Overtime (Arabic RTL Localization)",
    "title": "Overtime Policy: Table Rule Labels ('All Extra Time'), Multiplier Badges ('Working day: 1.5x'), Card Header, & Toasts Completely Unlocalized in Arabic RTL Mode",
    "desc": "When accessing the Overtime Policy module in Arabic RTL mode (/attendance/Configuration/policy, Tab 'العمل الإضافي'), key UI elements remain in English: 1. Table Rule Labels: Table cells display hardcoded English 'All Extra Time' instead of Arabic 'جميع الساعات الإضافية'. 2. Multiplier Badges: Table displays English 'Working day: 1.5x' / 'Working day: 2x' instead of Arabic 'يوم عمل: 1.5x'. 3. Card Header: Title displays English 'Overtime Policy list' instead of Arabic 'قائمة سياسات العمل الإضافي'. 4. Operational Toaster Messages: Create and Edit toast notifications render in English ('Success' / 'Overtime policy created') instead of Arabic ('تم إنشاء سياسة العمل الإضافي بنجاح'). Exact parity with UI-DEFECT-83 (Break) and UI-DEFECT-94 (Grace Period).",
    "actual_result": "1. Table rule cell renders in English: 'All Extra Time'.\n2. Multiplier badges render in English: 'Working day: 1.5x'.\n3. Card header renders in English: 'Overtime Policy list'.\n4. Operation toasts render in English instead of Arabic.",
    "act_img": "annotated_overtime_unlocalized_arabic.png",
    "act_label": "Actual Portal: Overtime Table in Arabic Mode Displaying Hardcoded English Strings",
    "expected_result": "1. Table rule cell must display localized Arabic string: 'جميع الساعات الإضافية'.\n2. Multiplier badges must display: 'يوم عمل: 1.5x', 'يوم راحة: 2x', 'عطلة رسمية: 2.5x'.\n3. Card header must display: 'قائمة سياسات العمل الإضافي'.\n4. Toast notifications must display localized Arabic text: 'تم إنشاء سياسة العمل الإضافي بنجاح'.",
    "exp_img": "figma_overtime_policy_drawer.png",
    "exp_label": "Figma V2 Spec: Complete Arabic Localization across Overtime Module",
    "extra_act_img": None,
    "extra_exp_label": None
  },
  {
    "id": "UI-DEFECT-104",
    "date": "25-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Attendance Policy — Overtime (Buffer Duration Validation)",
    "title": "Overtime Policy: Buffer Time Checkbox Triggers Error Toast with Zero Inline Field Highlighting & Missing Inline Error Feedback",
    "desc": "In the Create/Edit Overtime Policy drawer, checking 'Set a buffer time before overtime starts.' enables buffer duration. Submitting the form without specifying a duration displays a floating toast 'Error: Please enter a valid buffer duration', but completely fails to provide inline visual validation: 1. Zero Field Highlighting: The buffer duration input field container is not styled with red border error highlighting (.ng-invalid.ng-dirty). 2. Missing Inline Error Label: No inline text message ('Buffer duration is required') appears beneath the input. 3. Usability Violation: Users in a complex multi-field drawer must guess which field caused the submission block. Exact parity with UI-DEFECT-75 (Global Policy Modals: Silent Validation Failure & Missing Inline Highlighting).",
    "actual_result": "1. Submitting with enabled buffer time and empty duration triggers toast 'Please enter a valid buffer duration'.\n2. The input field displays zero red border highlighting or error state.\n3. Zero inline error label is displayed beneath the field.",
    "act_img": "annotated_overtime_buffer_validation.png",
    "act_label": "Actual Portal: Buffer Time Error Toast with Zero Inline Field Highlighting",
    "expected_result": "1. When buffer duration is invalid, the input must receive red border error styling ('border-color: #D92D20').\n2. An inline error label must be displayed beneath the input: 'Buffer duration is required' / 'مدة التخزين المؤقت مطلوبة'.\n3. Client-side form validation must prevent submission before triggering API errors.",
    "exp_img": "figma_overtime_policy_drawer.png",
    "exp_label": "Figma V2 Spec: Clear Inline Field Validation & User Guidance",
    "extra_act_img": None,
    "extra_exp_label": None
  }
]

idx = len(defects)
for i, d in enumerate(defects):
    if d["id"].startswith("V2-DEFECT-"):
        idx = i
        break

added_count = 0
for nd in new_defects:
    if nd["id"] not in existing_ids:
        defects.insert(idx, nd)
        idx += 1
        existing_ids.add(nd["id"])
        added_count += 1
        print(f"Added {nd['id']}: {nd['title']}")
    else:
        print(f"Skipping {nd['id']} (already exists)")

print(f"Total defects now: {len(defects)} (Added {added_count})")

new_array_json = json.dumps(defects, indent=2, ensure_ascii=False)
new_content = content[:match.start(1)] + new_array_json + content[match.end(1):]

with open(path, "w", encoding="utf-8") as f:
    f.write(new_content)

print("Saved updated defects_full_data.py!")
