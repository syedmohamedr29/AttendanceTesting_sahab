# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_defect = {
    "id": "UI-DEFECT-83",
    "date": "24-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Attendance Policy — Break (Arabic Localization & Landing Page Table)",
    "title": "Break Policy Landing Page Table Card Header, Column Headers, CTA Button, & Duration Units Completely Unlocalized in Arabic Mode",
    "desc": "When viewing the Break Policy Landing Page table at sp.dev.zoolwork.com/attendance/Configuration/policy in Arabic RTL mode, major interface elements fail to localize and remain hardcoded in English: 1. Primary Action CTA Button: The blue button displays English 'Create Policy' instead of Arabic 'إنشاء سياسة' (or 'إنشاء سياسة استراحة'). 2. Card Header Title: The section title displays English 'Break Policy List' instead of Arabic 'قائمة سياسات الاستراحة'. 3. Table Column Headers: While the first column 'الاسم' (Name) is localized, the remaining two column headers are in English: 'Break Rules' (should be 'قواعد الاستراحة') and 'Total Durations' (should be 'إجمالي المدة'). 4. Duration Cell Formatting: Under 'Total Durations', durations render with the English token 'Mins' in reversed order ('Mins 45', 'Mins 60') instead of localized Arabic '45 دقيقة' / '60 دقيقة'. 5. Break Rules Badge Units: Inside the break rule pills, durations retain English 'Mins' (e.g. '(مدفوعة) policy: 15 Mins') instead of Arabic 'دقيقة'.",
    "actual_result": "1. Primary CTA button displays English text 'Create Policy' instead of Arabic 'إنشاء سياسة'.\n2. Table card header title displays English text 'Break Policy List' instead of Arabic 'قائمة سياسات الاستراحة'.\n3. Table headers 'Break Rules' and 'Total Durations' remain hardcoded in English instead of 'قواعد الاستراحة' and 'إجمالي المدة'.\n4. Total Durations table cells render English string 'Mins 45' and 'Mins 60' with reversed numeral order instead of Arabic '45 دقيقة' and '60 دقيقة'.\n5. Break Rules pills retain English token 'Mins' (e.g., '(مدفوعة) policy: 15 Mins') instead of Arabic 'دقيقة'.",
    "expected_result": "1. Primary CTA button must be localized to Arabic: 'إنشاء سياسة' (or 'إنشاء سياسة استراحة').\n2. Card header title must be localized to Arabic: 'قائمة سياسات الاستراحة'.\n3. All table headers must be localized to Arabic: 'الاسم' (Name), 'قواعد الاستراحة' (Break Rules), and 'إجمالي المدة' (Total Duration).\n4. Duration cells and badge duration tokens must render localized Arabic unit 'دقيقة' with proper RTL numeral order (e.g., '45 دقيقة', '15 دقيقة').",
    "act_img": "annotated_break_landing_page_unlocalized_arabic.png",
    "act_label": "Actual Live Portal: English Button 'Create Policy', Header 'Break Policy List', Columns 'Break Rules', 'Total Durations', and 'Mins' in Arabic Mode",
    "exp_img": "annotated_break_landing_page_unlocalized_arabic.png",
    "exp_label": "Expected Arabic Localization: 'إنشاء سياسة', 'قائمة سياسات الاستراحة', 'قواعد الاستراحة', 'إجمالي المدة', '45 دقيقة'",
    "extra_act_img": None,
    "extra_exp_label": None
}

if "UI-DEFECT-83" in content:
    print("UI-DEFECT-83 is already in defects_full_data.py!")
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
        print("Successfully inserted UI-DEFECT-83 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 insertion anchor!")
