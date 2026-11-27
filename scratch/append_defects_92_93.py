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
if "UI-DEFECT-92" in existing_ids or "UI-DEFECT-93" in existing_ids:
    print("[WARN] UI-DEFECT-92 or UI-DEFECT-93 already exists, skipping insert.")
    exit(0)

defect_92 = {
  "id": "UI-DEFECT-92",
  "date": "24-Nov-2026",
  "sev": "P3 - MEDIUM",
  "color": "Blue",
  "module": "Attendance Policy — Grace Period (Creation Toast Notification)",
  "title": "Attendance Policy: Grace Period Creation Toast Notification Copy ('Success' vs 'Grace period Created Successfully'), Dynamic Name Interpolation, & Leading Icon Mismatch",
  "desc": "In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), creating a Grace Period policy triggers a toast notification with multiple design discrepancies vs approved Figma V2 (Node 500-53768): 1. Title Copy: Live toast displays generic static text 'Success'. Figma V2 specifies 'Grace period Created Successfully'. 2. Subtitle Copy & Name Interpolation: Live toast displays static text 'Grace period policy created' without dynamic interpolation of the newly created policy name. In Figma V2, the toast dynamically interpolates '<Policy Name> created successfully' (e.g. 'Production OT created successfully' / 'Production GP created successfully'). 3. Leading Icon: Live toast renders an exclamation mark '(!)' inside a circular warning badge rather than the approved semantic green dual-ring checkmark '(✓)'.",
  "actual_result": "1. Toast header displays generic static copy 'Success' instead of 'Grace period Created Successfully'.\n2. Toast body displays static text 'Grace period policy created' without dynamic interpolation of the newly created policy name.\n3. Leading icon renders as an alert exclamation '(!)' instead of semantic checkmark '(✓)'.",
  "act_img": "annotated_grace_period_create_toast.png",
  "act_label": "Actual Portal: Generic 'Success' Toast & (!) Icon",
  "expected_result": "1. Toast header must display 'Grace period Created Successfully' per approved Figma V2 design (Node 500-53768).\n2. Toast body must dynamically interpolate the configured policy name: '<Policy Name> created successfully'.\n3. Leading icon must render the dual-ring success checkmark '(✓)' (#12B76A).",
  "exp_img": "annotated_grace_period_create_toast.png",
  "exp_label": "Figma V2 Spec: 'Grace period Created Successfully' with Dynamic Policy Name & (✓) Icon",
  "extra_act_img": None,
  "extra_exp_label": None
}

defect_93 = {
  "id": "UI-DEFECT-93",
  "date": "24-Nov-2026",
  "sev": "P3 - MEDIUM",
  "color": "Blue",
  "module": "Attendance Policy — Grace Period (Edit Flow Toast Notification)",
  "title": "Attendance Policy Edit Flow: Grace Period Toast Notification Erroneously Displays 'Grace period policy created' Instead of 'Grace period Edited Successfully' with Dynamic Policy Name Interpolation",
  "desc": "In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), modifying an existing Grace Period policy triggers an erroneous toast notification: 1. Action Verb Mismatch: Saving changes to an existing Grace Period policy erroneously triggers the creation toast 'Grace period policy created' instead of the dedicated edit confirmation 'Grace period Edited Successfully'. 2. Subtitle Copy & Name Interpolation: Live toast displays static text without dynamic policy name interpolation. Figma V2 specifies '<Policy Name> edited successfully' (e.g. 'Production GP edited successfully'). 3. Icon Mismatch: Toast displays an alert exclamation mark '(!)' instead of the semantic success checkmark '(✓)'.",
  "actual_result": "1. Editing an existing Grace Period policy erroneously displays 'Grace period policy created' instead of 'Grace period Edited Successfully'.\n2. Header displays generic 'Success' rather than specific edit confirmation.\n3. Toast fails to dynamically interpolate the edited policy name.\n4. Leading icon displays alert exclamation mark '(!)' instead of semantic success checkmark '(✓)'.",
  "act_img": "annotated_grace_period_edit_toast.png",
  "act_label": "Actual Portal: Erroneous 'created' Copy Triggered on Edit Flow",
  "expected_result": "1. Toast header must display 'Grace period Edited Successfully' per approved Figma V2 design (Node 500-53768).\n2. Toast body must dynamically interpolate the edited policy name: '<Policy Name> edited successfully'.\n3. Leading icon must render semantic success checkmark '(✓)'.",
  "exp_img": "annotated_grace_period_edit_toast.png",
  "exp_label": "Figma V2 Spec: 'Grace period Edited Successfully' with Dynamic Policy Name & (✓) Icon",
  "extra_act_img": None,
  "extra_exp_label": None
}

# Find index of V2-DEFECT-01 to insert before it
idx = len(defects)
for i, d in enumerate(defects):
    if d["id"].startswith("V2-DEFECT-"):
        idx = i
        break

defects.insert(idx, defect_92)
defects.insert(idx + 1, defect_93)

new_array_json = json.dumps(defects, indent=2, ensure_ascii=False)
new_content = content[:match.start(1)] + new_array_json + content[match.end(1):]

with open(path, "w", encoding="utf-8") as f:
    f.write(new_content)

print(f"[SUCCESS] Successfully inserted UI-DEFECT-92 and UI-DEFECT-93 into defects_full_data.py! Total count: {len(defects)}")
