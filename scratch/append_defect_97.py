# -*- coding: utf-8 -*-
import re
import json

path = "scratch/defects_full_data.py"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

match = re.search(r"DEFECTS_DATA\s*=\s*(\[.*?\])\s*(?:\n\n|\Z)", content, re.DOTALL)
if not match:
    print("[ERROR] DEFECTS_DATA array not found!")
    exit(1)

defects = json.loads(match.group(1))

# Check if already present
existing_ids = [d["id"] for d in defects]
if "UI-DEFECT-97" in existing_ids:
    print("[WARN] UI-DEFECT-97 already exists, skipping insert.")
    exit(0)

defect_97 = {
  "id": "UI-DEFECT-97",
  "date": "24-Nov-2026",
  "sev": "P1 - CRITICAL",
  "color": "Red",
  "module": "Attendance Policy — Grace Period (Delete Flow Frontend Blocker)",
  "title": "CRITICAL TESTING BLOCKER: 'Delete' Action in Grace Period Policy Row / Modal is Completely Non-Functional — Frontend Fails to Dispatch DELETE API Call, Permanently Blocking Policy Deletion",
  "desc": "In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Grace Period'), attempting to delete a policy via the row three-dot kebab menu ('Delete') and confirmation dialog fails completely on the frontend: 1. Dead Click / Zero API Dispatch: Clicking the 'Delete' confirmation button produces no network request in DevTools Network tab. The frontend fails to invoke the deletion mutation API, leaving the policy unchanged in the table. 2. Systematic Across Policy Tables: This defect mirrors the critical deletion failure identified in Break Policy (UI-DEFECT-87), demonstrating a systematic frontend disconnect where delete dialog action buttons are not hooked to the attendance policy delete API service. 3. Total Functional Blocker: QA and administrators cannot delete or remove obsolete, duplicate, or test Grace Period policies, permanently cluttering active policies.",
  "actual_result": "1. Clicking 'Delete' for a Grace Period policy fails to dispatch any HTTP request to the backend.\n2. The DevTools Network tab displays zero requests upon confirming deletion.\n3. The policy remains permanently in the list, completely blocking administrators from deleting Grace Period policies.",
  "act_img": "annotated_grace_period_delete_dead_click.png",
  "act_label": "Actual Portal: Delete Action Triggered on Grace Period Policy with Zero Network Requests Dispatched",
  "expected_result": "1. Confirming deletion must dispatch 'DELETE /api/companies/{companyId}/attpolicies/{id}'.\n2. Upon successful 200/204 response, the deleted policy must be removed from the table list.\n3. A localized success toast ('Grace period deleted successfully' / 'تم حذف سياسة فترة السماح بنجاح') must be displayed.",
  "exp_img": "figma_grace_period_policy_drawer.png",
  "exp_label": "Figma V2 Spec: Responsive Policy Deletion, Active API Dispatch, & Feedback",
  "extra_act_img": None,
  "extra_exp_label": None
}

# Find index of V2-DEFECT-01 to insert before it
idx = len(defects)
for i, d in enumerate(defects):
    if d["id"].startswith("V2-DEFECT-"):
        idx = i
        break

defects.insert(idx, defect_97)

new_array_json = json.dumps(defects, indent=2, ensure_ascii=False)
new_content = content[:match.start(1)] + new_array_json + content[match.end(1):]

with open(path, "w", encoding="utf-8") as f:
    f.write(new_content)

print(f"[SUCCESS] Successfully inserted UI-DEFECT-97 into defects_full_data.py! Total count: {len(defects)}")
