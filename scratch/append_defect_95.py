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
if "UI-DEFECT-95" in existing_ids:
    print("[WARN] UI-DEFECT-95 already exists, skipping insert.")
    exit(0)

defect_95 = {
  "id": "UI-DEFECT-95",
  "date": "24-Nov-2026",
  "sev": "P2 - HIGH",
  "color": "Yellow",
  "module": "Attendance Policy — Grace Period (Edit Flow Form Binding & Bilingual State)",
  "title": "Attendance Policy Edit Flow: Grace Period Policy Arabic Name ('name.ar') Fails to Pre-populate in Form Input Field, Risking Silent Data Loss on Save",
  "desc": "In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), editing an existing Grace Period policy demonstrates a severe frontend state-binding failure: 1. Field Binding Omission: While the English policy name ('name.en') correctly pre-populates into the 'Policy Name' input, the 'Arabic' input field remains completely blank. 2. Backend Verification: DevTools Network inspection proves that the policy payload successfully includes the bilingual Arabic string ('name': { 'en': 'Create Grace Period Policy', 'ar': 'إنشاء سياسة فترة السماح' }), verifying that the backend database stores the Arabic translation. 3. Silent Data Loss Hazard: If an administrator edits any other policy attribute (e.g. deviation minutes, deviation threshold, or deduction days) and submits the form via 'Save Changes', the empty Arabic input field serializes an empty string or null into the PATCH/PUT payload, silently overwriting and wiping out the existing Arabic translation in the database.",
  "actual_result": "1. In the 'Edit Grace Period Policy' modal, the Arabic policy name input field is completely blank upon opening.\n2. The loaded API entity contains a valid Arabic name ('name.ar': 'إنشاء سياسة فترة السماح'), but the UI fails to bind it to the form control.\n3. Saving policy changes sends an empty/null Arabic name, resulting in silent data loss of bilingual policy names.",
  "act_img": "annotated_grace_period_edit_arabic_not_prepopulated.png",
  "act_label": "Actual Portal: Empty Arabic Input Field in Edit Modal Despite Populated 'name.ar' in API Payload",
  "expected_result": "1. The 'Edit Grace Period Policy' modal must correctly pre-populate both 'name.en' and 'name.ar' from the loaded policy record.\n2. The Arabic input state must be initialized with 'policy.name?.ar || \"\"' on modal mount.\n3. Saving policy edits must preserve the existing Arabic translation unless explicitly cleared or modified by the administrator.",
  "exp_img": "figma_grace_period_policy_drawer.png",
  "exp_label": "Figma V2 Spec: Full Bilingual Pre-population and State Binding across Policy Edit Flows",
  "extra_act_img": None,
  "extra_exp_label": None
}

# Find index of V2-DEFECT-01 to insert before it
idx = len(defects)
for i, d in enumerate(defects):
    if d["id"].startswith("V2-DEFECT-"):
        idx = i
        break

defects.insert(idx, defect_95)

new_array_json = json.dumps(defects, indent=2, ensure_ascii=False)
new_content = content[:match.start(1)] + new_array_json + content[match.end(1):]

with open(path, "w", encoding="utf-8") as f:
    f.write(new_content)

print(f"[SUCCESS] Successfully inserted UI-DEFECT-95 into defects_full_data.py! Total count: {len(defects)}")
