# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_defect = {
    "id": "UI-DEFECT-77",
    "date": "24-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Attendance Policy — Break Policy (Arabic Localization & Toast)",
    "title": "Create Break Policy Drawer & Validation Toast Completely Unlocalized in Arabic Mode",
    "desc": "When the portal is switched to Arabic locale (ar), the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy) exhibits severe localization breakdowns. While the outer page tabs and bottom buttons ('إنشاء', 'إلغاء') are in Arabic, virtually the entire drawer content remains hardcoded in English: 1. Drawer Header: 'Create Break Policy' (unlocalized; expected 'إنشاء سياسة استراحة'). 2. Field & Section Labels: 'Policy Name' (expected 'اسم السياسة') and 'Breaks' (expected 'فترات الاستراحة'). 3. Table Column Headers: 'Name', 'Type', 'Duration' (expected 'الاسم', 'النوع', 'المدة'). 4. Action Link: 'Add Break +' (expected '+ إضافة استراحة'). 5. Calculation Summary: 'Total Duration' (expected 'إجمالي المدة') and duration units 'Mins 30' / 'Mins 0' (expected '30 دقيقة' / '0 دقيقة'). 6. Validation Toast Notification: Upon clicking 'إنشاء' with an empty policy name, the floating toast displays an Arabic title 'خطأ' but an unlocalized English body 'Please enter a policy name' (expected 'يرجى إدخال اسم السياسة').",
    "actual_result": "1. Drawer header 'Create Break Policy' remains in English in Arabic locale.\n2. Field and section labels ('Policy Name', 'Breaks') are rendered in English.\n3. Break table column headers ('Name', 'Type', 'Duration') are unlocalized.\n4. Primary action text 'Add Break +' is displayed in English.\n5. Summary label 'Total Duration' and unit strings ('Mins 30', 'Mins 0') are unlocalized in English.\n6. Validation error toast has an Arabic title ('خطأ') but hardcoded English message body ('Please enter a policy name').",
    "expected_result": "1. Drawer header must be localized to 'إنشاء سياسة استراحة' in Arabic mode.\n2. Field and section labels must be translated to 'اسم السياسة' and 'فترات الاستراحة'.\n3. Table headers must be translated to 'الاسم', 'النوع', and 'المدة'.\n4. Action link must be localized to '+ إضافة استراحة'.\n5. Summary label and units must be localized to 'إجمالي المدة' and '30 دقيقة' / '0 دقيقة'.\n6. Validation toast message body must be fully localized: 'يرجى إدخال اسم السياسة'.",
    "act_img": "annotated_break_policy_unlocalized_arabic.png",
    "act_label": "Actual Live UI: Unlocalized Drawer Title, Labels, Headers, Units, & English Toast Body",
    "exp_img": "annotated_break_policy_unlocalized_arabic.png",
    "exp_label": "Localization Specification: Complete Arabic Translation for Drawer UI & Toast Notifications",
    "extra_act_img": None,
    "extra_exp_label": None
}

if "UI-DEFECT-77" in content:
    print("UI-DEFECT-77 is already in defects_full_data.py!")
else:
    # Format new defect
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
        print("Successfully inserted UI-DEFECT-77 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 insertion anchor!")
