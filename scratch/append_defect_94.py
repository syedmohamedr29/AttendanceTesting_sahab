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
if "UI-DEFECT-94" in existing_ids:
    print("[WARN] UI-DEFECT-94 already exists, skipping insert.")
    exit(0)

defect_94 = {
  "id": "UI-DEFECT-94",
  "date": "24-Nov-2026",
  "sev": "P2 - HIGH",
  "color": "Yellow",
  "module": "Attendance Policy — Grace Period (Arabic Localization & RTL)",
  "title": "Grace Period Policy: Landing Page Table Headers, Column Headers, Units, and All Action Toaster Messages (Create, Edit, Delete) Completely Unlocalized in Arabic Mode",
  "desc": "When switching the portal to Arabic RTL mode at sp.dev.zoolwork.com/attendance/Configuration/policy (Tab 'فترة السماح'), the Grace Period landing page table, column headers, units, and all operational feedback notifications fail Arabic localization: 1. Table Card Header: Displays raw English 'Grace period Policy list' instead of Arabic ('قائمة سياسة فترة السماح'). 2. Table Column Headers: 4 out of 5 columns display in raw English: 'Late Check-in allowed', 'Early Check-out allowed', 'Deviations applicable', and 'Deduct days - leave balance from' (only 'الاسم' is localized). 3. Units & Data Badges: Duration badges render in English with reversed RTL word order ('mins 30', 'mins 15', 'days 0') instead of localized Arabic ('30 دقيقة', '0 يوم'). 4. Action Toaster Feedback: Triggering Create, Edit, or Delete actions displays English toasts ('Success', 'Grace period policy created', 'Grace period Edited Successfully', 'Grace period deleted successfully') without Arabic translation ('تم إنشاء سياسة فترة السماح بنجاح', 'تم تعديل سياسة فترة السماح بنجاح', 'تم حذف سياسة فترة السماح بنجاح'). 5. Delete Dialog: Confirmation modal copy remains in English.",
  "actual_result": "1. Table card header renders in English 'Grace period Policy list' in Arabic RTL mode.\n2. Four table column headers remain in English ('Late Check-in allowed', 'Early Check-out allowed', 'Deviations applicable', 'Deduct days - leave balance from').\n3. Duration and deduction units display in English with inverted RTL word order ('mins 30', 'days 0').\n4. All operational toaster feedback notifications (Create, Edit, Delete) trigger in English with zero Arabic translation.\n5. Delete confirmation modal displays unlocalized English text.",
  "act_img": "annotated_grace_period_unlocalized_arabic.png",
  "act_label": "Actual Portal: Unlocalized Table Card Header, Column Headers, Units, & Toasts in Arabic Mode",
  "expected_result": "1. Table card header must render localized Arabic 'قائمة سياسة فترة السماح' per approved Figma V2 (Node 500-53768 & Node 3702-97230).\n2. All column headers must be fully localized into Arabic (e.g. 'السماح بتسجيل الدخول المتأخر', 'السماح بتسجيل الخروج المبكر', 'الانحرافات المطبقة', 'خصم الأيام من رصيد الإجازة').\n3. Units must display in proper Arabic RTL format (e.g. '30 دقيقة', '0 يوم').\n4. All action feedback toasts must display in grammatically correct Arabic with dynamic policy name interpolation ('تم إنشاء سياسة [اسم السياسة] بنجاح', 'تم تعديل سياسة [اسم السياسة] بنجاح', 'تم حذف سياسة [اسم السياسة] بنجاح').",
  "exp_img": "figma_grace_period_policy_drawer.png",
  "exp_label": "Figma V2 Spec: Comprehensive Arabic RTL Localization across Grace Period Policies & Feedback",
  "extra_act_img": None,
  "extra_exp_label": None
}

# Find index of V2-DEFECT-01 to insert before it
idx = len(defects)
for i, d in enumerate(defects):
    if d["id"].startswith("V2-DEFECT-"):
        idx = i
        break

defects.insert(idx, defect_94)

new_array_json = json.dumps(defects, indent=2, ensure_ascii=False)
new_content = content[:match.start(1)] + new_array_json + content[match.end(1):]

with open(path, "w", encoding="utf-8") as f:
    f.write(new_content)

print(f"[SUCCESS] Successfully inserted UI-DEFECT-94 into defects_full_data.py! Total count: {len(defects)}")
