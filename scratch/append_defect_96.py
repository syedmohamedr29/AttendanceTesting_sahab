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
if "UI-DEFECT-96" in existing_ids:
    print("[WARN] UI-DEFECT-96 already exists, skipping insert.")
    exit(0)

defect_96 = {
  "id": "UI-DEFECT-96",
  "date": "24-Nov-2026",
  "sev": "P1 - CRITICAL",
  "color": "Red",
  "module": "Attendance Policy — Grace Period (API Contract & Edit Mutation Blocker)",
  "title": "CRITICAL TESTING BLOCKER: Grace Period Policy Edit Flow Fails with Error 'Cit.Attendance:1505' ('Another policy already has exactly the same settings'), Blocking Policy Modifications",
  "desc": "In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), clicking 'Save Changes' in the 'Edit Grace Period Policy' modal fails with a fatal HTTP API error and leaves the modal permanently stuck open: 1. Duplicate Settings Validation Error: The backend rejects the edit request with error code 'Cit.Attendance:1505' and message 'Another policy of this type already has exactly the same settings. The policy \"Create Grace Period Policy\" (4863ee68-ae85-4e4...) already exists with these settings'. 2. Root Cause: The backend uniqueness validation logic compares the submitted policy settings against all active policies without excluding the ID of the policy currently being edited ('WHERE id != currentPolicyId'), OR because the edit mutation methodology creates a new ledger entry while the previous ledger record remains active ('isActive: true'), generating an immediate duplicate collision against itself. 3. Total Testing & Administrative Blocker: Administrators are completely unable to update, fine-tune, or correct existing Grace Period policies. 4. Zero Frontend Error Feedback: The frontend completely ignores the API rejection, failing to display any error banner, inline field notification, or toast message, leaving the user trapped on the modal.",
  "actual_result": "1. Clicking 'Save Changes' in the Edit Grace Period Policy modal dispatches an API request that immediately fails with error 'Cit.Attendance:1505'.\n2. Backend rejects the request claiming another policy already has the exact same settings, erroneously matching the existing record being edited.\n3. The modal remains stuck open, the button is non-functional, and zero error feedback is rendered on the UI.\n4. Complete administrative inability to edit or update existing Grace Period policies.",
  "act_img": "annotated_grace_period_edit_1505_error.png",
  "act_label": "Actual Portal: Edit Grace Period Policy API Fails with Error Cit.Attendance:1505 and Modal Stuck Open",
  "expected_result": "1. Editing a Grace Period policy must successfully update and save policy parameters via PATCH/PUT API.\n2. Backend uniqueness validation must exclude the current policy ID being updated ('Id != currentId').\n3. Previous ledger versions must be deactivated ('isActive = false') atomically when creating new ledger entries.\n4. Frontend must display a clear, localized success toast upon save ('Grace period Edited Successfully') or an explicit error banner if the API rejects the request.",
  "exp_img": "figma_grace_period_policy_drawer.png",
  "exp_label": "Figma V2 Spec: Seamless Grace Period Policy Modification, Persistence, and Feedback",
  "extra_act_img": None,
  "extra_exp_label": None
}

# Find index of V2-DEFECT-01 to insert before it
idx = len(defects)
for i, d in enumerate(defects):
    if d["id"].startswith("V2-DEFECT-"):
        idx = i
        break

defects.insert(idx, defect_96)

new_array_json = json.dumps(defects, indent=2, ensure_ascii=False)
new_content = content[:match.start(1)] + new_array_json + content[match.end(1):]

with open(path, "w", encoding="utf-8") as f:
    f.write(new_content)

print(f"[SUCCESS] Successfully inserted UI-DEFECT-96 into defects_full_data.py! Total count: {len(defects)}")
