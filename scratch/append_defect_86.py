# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_defect = {
    "id": "UI-DEFECT-86",
    "date": "24-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Attendance Policy — Global (Delete Policy Confirmation Modal Design & Localization)",
    "title": "Delete Policy Confirmation Modal Design Discrepancies (Orange CTA vs Destructive Red, Punctuation Spacing) & Complete Omission of Arabic Localization",
    "desc": "When triggering policy deletion from the three-dot action menu across Attendance Policy tabs (Break, Overtime, Grace Period) at sp.dev.zoolwork.com/attendance/Configuration/policy, the confirmation dialog displays critical design token and localization discrepancies: 1. Destructive Button Color Inconsistency: The 'Delete' primary action CTA is styled with an orange background (#FA6400 / #FDAD43), violating Figma V2 design guidelines where irreversible destructive deletions strictly use Destructive Red (#D92D20 / #F04438). This creates an internal visual clash with the modal's red trash can icon badge (#D92D20). 2. Complete Omission of Arabic Localization: In Arabic mode, the modal remains 100% hardcoded in English (Title 'Delete Policy', body 'Are you sure you want to delete Break policy ?', and buttons 'Cancel' / 'Delete') and fails to flip to RTL orientation. 3. Typography & Punctuation Errors: The body sentence contains an ungrammatical space before the question mark ('Break policy ?' instead of 'Break policy?'). 4. Modal Header Casing & Context: Modal displays generic title 'Delete Policy' instead of module-specific title 'Delete Break Policy' (or Overtime / Grace Period).",
    "actual_result": "1. 'Delete' CTA button is styled in Orange (#FA6400) instead of Figma's Destructive Red (#D92D20).\n2. Modal remains entirely in English in Arabic locale (Title, body text, and buttons), with zero RTL layout mirroring.\n3. Body copy has an erroneous space before the question mark: 'Are you sure you want to delete Break policy ?'.\n4. Modal title is generic 'Delete Policy' rather than module-specific 'Delete Break Policy'.",
    "expected_result": "1. Primary destructive 'Delete' button must use Figma V2 Destructive Red token (#D92D20 / #F04438) matching the red icon badge.\n2. In Arabic mode, all text must be localized: Title 'حذف السياسة' (or 'حذف سياسة الاستراحة'), body 'هل أنت متأكد من رغبتك في حذف \"{policy_name}\"؟', and buttons 'إلغاء' / 'حذف' with mirrored RTL layout.\n3. Punctuation spacing must be corrected with no space before the question mark.\n4. Modal title must be module-specific Title Case: 'Delete Break Policy' (or Overtime / Grace Period).",
    "act_img": "annotated_actual_vs_expected_delete_policy_modal.png",
    "act_label": "Actual Portal: Orange Delete Button (#FA6400), Space Before '?', and Completely Unlocalized in Arabic",
    "exp_img": "annotated_actual_vs_expected_delete_policy_modal.png",
    "exp_label": "Figma V2 Spec: Destructive Red Button (#D92D20), Clean Punctuation, and Full Arabic RTL Localization",
    "extra_act_img": None,
    "extra_exp_label": None
}

if "UI-DEFECT-86" in content:
    print("UI-DEFECT-86 is already in defects_full_data.py!")
else:
    formatted = "    {\n"
    formatted += f'        "id": "{new_defect["id"]}",\n'
    formatted += f'        "date": "{new_defect["date"]}",\n'
    formatted += f'        "sev": "{new_defect["sev"]}",\n'
    formatted += f'        "color": "{new_defect["color"]}",\n'
    formatted += f'        "module": "{new_defect["module"]}",\n'
    formatted += f'        "title": "{new_defect["title"]}",\n'
    formatted += f'        "desc": {json.dumps(new_defect["desc"])},\n'
    formatted += f'        "actual_result": {json.dumps(new_defect["actual_result"])},\n'
    formatted += f'        "act_img": "{new_defect["act_img"]}",\n'
    formatted += f'        "act_label": "{new_defect["act_label"]}",\n'
    formatted += f'        "expected_result": {json.dumps(new_defect["expected_result"])},\n'
    formatted += f'        "exp_img": "{new_defect["exp_img"]}",\n'
    formatted += f'        "exp_label": "{new_defect["exp_label"]}",\n'
    formatted += '        "extra_act_img": null,\n'
    formatted += '        "extra_exp_label": null\n'
    formatted += '    },\n'

    search_str = '    {\n        "id": "V2-DEFECT-01",'
    if search_str in content:
        new_content = content.replace(search_str, formatted + search_str)
        with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
            f.write(new_content)
        print("Successfully inserted UI-DEFECT-86 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 insertion anchor!")
