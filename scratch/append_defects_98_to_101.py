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

# Check existing
existing_ids = set(d["id"] for d in defects)

new_defects = [
  {
    "id": "UI-DEFECT-98",
    "date": "24-Nov-2026",
    "sev": "P3 - MEDIUM",
    "color": "Blue",
    "module": "Attendance Policy — Overtime (Creation Toast Notification)",
    "title": "Overtime Policy: Creation Toast Notification Copy ('Success' vs 'Overtime Created Successfully'), Dynamic Name Interpolation, & Leading Icon Mismatch ('(!)' vs '(✓)')",
    "desc": "Upon submitting the Create Overtime Policy drawer/modal, the toast notification suffers from multiple discrepancies against Figma V2 specification (Node 500-53768): 1. Header Mismatch: Displays generic 'Success' instead of approved 'Overtime Created Successfully'. 2. Static Copy & Zero Dynamic Name Interpolation: Subtitle statically displays 'Overtime policy created' without interpolating the policy name ('<Policy Name> created successfully'), leaving administrators without confirmation of the policy created. 3. Leading Icon Mismatch: Employs an amber/red alert warning exclamation icon '(!)' instead of an green checkmark '(✓)' success icon. 4. Arabic RTL Failure: Toast messages remain in English in Arabic RTL mode instead of displaying 'تم إنشاء سياسة العمل الإضافي بنجاح'. Exact parity with UI-DEFECT-90 (Break) and UI-DEFECT-92 (Grace Period).",
    "actual_result": "1. Toast header displays generic 'Success'.\n2. Toast body displays static 'Overtime policy created' with zero dynamic policy name interpolation.\n3. Leading icon is an alert exclamation '(!)' instead of a checkmark circle '(✓)'.\n4. Toast remains in English when creating in Arabic RTL mode.",
    "act_img": "annotated_overtime_create_toast.png",
    "act_label": "Actual Portal: Overtime Creation Toast Notification ('Success' / 'Overtime policy created' with Exclamation Icon)",
    "expected_result": "1. Toast title must be 'Overtime Created Successfully'.\n2. Toast body must dynamically interpolate the policy name: '<Policy Name> created successfully' (e.g. 'Production OT created successfully').\n3. Leading icon must be a green checkmark circle '(✓)'.\n4. In Arabic RTL mode, display 'تم إنشاء سياسة العمل الإضافي بنجاح'.",
    "exp_img": "figma_overtime_policy_drawer.png",
    "exp_label": "Figma V2 Spec: Overtime Creation Toast Notification ('Overtime Created Successfully' with Green Checkmark)",
    "extra_act_img": None,
    "extra_exp_label": None
  },
  {
    "id": "UI-DEFECT-99",
    "date": "24-Nov-2026",
    "sev": "P1 - CRITICAL",
    "color": "Red",
    "module": "Attendance Policy — Overtime (Edit Flow Backend Blocker)",
    "title": "CRITICAL TESTING BLOCKER: Overtime Policy Edit Flow Fails with Error 'Cit.Attendance:1505' ('Another policy of this type already has exactly the same settings. Change at least one setting') — Backend Validator Fails to Exclude Current Policy ID, Permanently Blocking Policy Modifications",
    "desc": "In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Overtime'), editing an existing policy and clicking 'Save Changes' fails with HTTP 400 'Cit.Attendance:1505': 1. Backend Self-Collision: The backend uniqueness validator checks active overtime policies for duplicate settings without excluding the record's own ID ('Id != currentPolicyId'). 2. Save Blocked Without Multiplier Mutation: If an administrator edits the policy name, Arabic name, or description, or saves without altering multiplier numbers, the backend rejects the update with error 'The policy “...” already has exactly the same settings. Change at least one setting.'. 3. Modal Stuck Permanently: The drawer/modal remains stuck open with an error toast, completely preventing normal policy maintenance. Exact parity with UI-DEFECT-96 (Grace Period).",
    "actual_result": "1. Clicking 'Save Changes' triggers backend HTTP 400 error 'Cit.Attendance:1505': 'The policy “...” already has exactly the same settings. Change at least one setting.'.\n2. The edit modal remains permanently stuck open, blocking the user from saving.\n3. The backend uniqueness query self-collides against the active policy record being updated.",
    "act_img": "annotated_overtime_edit_1505_error.png",
    "act_label": "Actual Portal: Overtime Policy Edit Fails with 'Cit.Attendance:1505' Uniqueness Error Toast",
    "expected_result": "1. Modifying and saving an Overtime policy must successfully update MongoDB and return HTTP 200 OK.\n2. The uniqueness validator must exclude the current policy ID being updated: 'p.Id != currentPolicyId'.\n3. Upon saving, the drawer must close smoothly and display 'Overtime Edited Successfully' with dynamic name interpolation.",
    "exp_img": "figma_overtime_policy_drawer.png",
    "exp_label": "Figma V2 Spec: Seamless Policy Modification, Proper Ledger Updates, & Confirmation",
    "extra_act_img": None,
    "extra_exp_label": None
  },
  {
    "id": "UI-DEFECT-100",
    "date": "24-Nov-2026",
    "sev": "P1 - CRITICAL",
    "color": "Red",
    "module": "Attendance Policy — Overtime (Delete Flow Frontend Blocker)",
    "title": "CRITICAL TESTING BLOCKER: 'Delete' Action in Overtime Policy Row / Confirmation Modal is Completely Non-Functional — Frontend Fails to Dispatch DELETE API Call (Dead Click, 0 Network Activity), Permanently Blocking Policy Deletion",
    "desc": "In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Overtime'), attempting to delete a policy via the row three-dot kebab menu ('Delete') and confirmation dialog fails completely on the frontend: 1. Dead Click / Zero API Dispatch: Clicking the 'Delete' button in the confirmation modal produces 0 HTTP requests in DevTools Network tab. The frontend fails to dispatch any DELETE request to '/api/companies/{companyId}/attpolicies/{id}'. 2. Policy Remains Active: The policy is never deleted from MongoDB or removed from the reactive table state. 3. Systematic Across All Policy Tables: This defect mirrors the critical deletion dead-clicks identified in Break Policy (UI-DEFECT-87) and Grace Period Policy (UI-DEFECT-97), confirming a global frontend flaw across policy delete dialogs. 4. Total QA / Admin Blocker: Administrators cannot delete obsolete or invalid test Overtime policies.",
    "actual_result": "1. Confirming deletion produces 0 network requests in DevTools.\n2. The frontend fails to invoke the policy deletion mutation API.\n3. The Overtime policy remains permanently in the list, completely blocking administrators from deleting policies.",
    "act_img": "annotated_overtime_delete_dead_click.png",
    "act_label": "Actual Portal: Delete Action Triggered on Overtime Policy with Zero Network Requests Dispatched",
    "expected_result": "1. Confirming deletion must dispatch 'DELETE /api/companies/{companyId}/attpolicies/{id}'.\n2. Upon successful 200/204 response, the deleted policy must be removed from the table list.\n3. A localized success toast ('Overtime policy deleted successfully' / 'تم حذف سياسة العمل الإضافي بنجاح') must be displayed.",
    "exp_img": "figma_overtime_policy_drawer.png",
    "exp_label": "Figma V2 Spec: Responsive Policy Deletion, Active API Dispatch, & Feedback",
    "extra_act_img": None,
    "extra_exp_label": None
  },
  {
    "id": "UI-DEFECT-101",
    "date": "24-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Attendance Policy — Grace Period (Leave Deduction Optionality)",
    "title": "Grace Period Policy: Forced Mandatory Leave Type Deduction When User Does Not Wish to Deduct Leave (Missing 'Not Applicable' Option in Dropdown & Inflexible HR Workflow)",
    "desc": "In the Grace Period Policy creation and edit drawers, the 'Leave Type' dropdown forces the user to select an active leave type ('Annual Leave', 'Casual Leave', 'Sick Leave') with no option to select 'Not Applicable' or leave it empty: 1. Backend Schema Disconnect: In backend GracePeriodPolicyDto, GracePeriodLeaveDeductionType explicitly supports '0 = NotApplicable'. The backend was architected to allow optional leave deduction for companies that only track tardiness without deducting balances. 2. Frontend Mandate: The UI forces selecting a leave type even when 'Deduct 0 day(s)' is specified, persisting an invalid leave type linkage. 3. Saudi Labor Law & Compliance: Forcing leave deductions for tardiness without optionality risks illegal deductions from statutory Sick Leave (Article 117) or Annual Leave (Article 109). 4. Inflexible HR Workflow: Employers who manage attendance tardiness through payroll salary deductions or disciplinary warnings rather than deducting leave days are blocked from configuring a compliant Grace Period policy.",
    "actual_result": "1. UI forces mandatory selection of Leave Type ('Annual Leave', 'Casual Leave', 'Sick Leave').\n2. Dropdown omits 'Not Applicable' / 'None', preventing users from creating Grace Period policies without leave deduction.\n3. Even with 'Deduct 0 days', the UI requires picking a leave type.",
    "exp_img": "figma_grace_period_policy_drawer.png",
    "exp_label": "Figma V2 Spec: Optional Leave Deduction & Compliance-Safe Configuration",
    "act_img": "annotated_grace_period_leave_deduction_mandatory.png",
    "act_label": "Actual Portal: Forced Leave Type Selection with Deduct 0 Days and Missing 'Not Applicable' Option",
    "extra_act_img": None,
    "extra_exp_label": None
  }
]

# Find index before V2-DEFECT-01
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
