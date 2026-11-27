# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_defect = {
    "id": "UI-DEFECT-81",
    "date": "24-Nov-2026",
    "sev": "P3 - MEDIUM",
    "color": "Blue",
    "module": "Attendance Policy — Global (Creation Toast Notification Copy & Icon)",
    "title": "Attendance Policy Creation Toast Notification Copy, Dynamic Policy Name Interpolation, & Icon Mismatch vs Approved Figma V2 Design",
    "desc": "Upon successfully creating a policy across Attendance Policy tabs (Break, Overtime, Grace Period) at sp.dev.zoolwork.com/attendance/Configuration/policy, the top-right green success toast notification displays three discrepancies against Figma V2 specifications (Node 500-53768): 1. Toast Title: In the live portal, the title is a generic static label 'Success'. In Figma, the title is descriptive and module-specific: 'Break Created Successfully' (or 'Overtime Created Successfully', 'Grace Period Created Successfully'). 2. Message Body & Dynamic Interpolation: In the live UI, the message is a static lowercase sentence 'Break policy created' that completely ignores the user's entered policy name. In Figma, the toast dynamically interpolates the created policy's name: '{policy_name} created successfully' (e.g. 'Production break created successfully'). 3. Leading Icon: Live UI renders an exclamation mark inside a circle (!), which denotes an alert/warning rather than success. Figma specifies a clean green circular checkmark (✓).",
    "actual_result": "1. Toast title displays generic static text 'Success' instead of 'Break Created Successfully'.\n2. Toast message body displays static 'Break policy created' without dynamic policy name interpolation.\n3. Leading icon is an exclamation circle (!) rather than a success checkmark (✓).",
    "expected_result": "1. Toast title must be module-specific Title Case: 'Break Created Successfully' (or Overtime / Grace Period) per Figma V2.\n2. Toast message body must dynamically interpolate the created policy name: '{policy_name} created successfully' (e.g. 'Production break created successfully').\n3. Leading icon must be a green circular checkmark (✓).",
    "act_img": "annotated_actual_vs_expected_policy_toast.png",
    "act_label": "Actual Live Toast: Title 'Success', Message 'Break policy created', Exclamation Icon (!)",
    "exp_img": "annotated_actual_vs_expected_policy_toast.png",
    "exp_label": "Figma V2 Toast Specification: Title 'Break Created Successfully', Dynamic Name Message, Checkmark (✓)",
    "extra_act_img": None,
    "extra_exp_label": None
}

if "UI-DEFECT-81" in content:
    print("UI-DEFECT-81 is already in defects_full_data.py!")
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
        print("Successfully inserted UI-DEFECT-81 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 insertion anchor!")
