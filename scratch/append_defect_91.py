# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_defect = {
    "id": "UI-DEFECT-91",
    "date": "24-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Attendance Policy — Grace Period (Deduct Days Number Input Formatting & Leading Zero Defect)",
    "title": "Grace Period Policy 'Deduct' Days Field Value Pre-populated with '0' as Active Value Instead of Placeholder, Causing Appended Leading Zero ('03.5') on User Input",
    "desc": "In the Create Grace Period Policy modal at sp.dev.zoolwork.com/attendance/Configuration/policy, the 'Deduct' day(s) field exhibits a critical form interaction and input formatting defect: 1. Value vs Placeholder Misimplementation: The input field is initialized with an active string/numeric value of '0' (controlled state value={0}) rather than being initialized empty with an optional placeholder (as specified in approved Figma V2 Node 500-53768, which shows a blank input). 2. Lack of Auto-Clear / Selection on Focus: When the user clicks or focuses the input field, the pre-populated '0' is not cleared, nor is it highlighted/selected. 3. Input String Corruption: As the user enters a desired numeric deduction value (e.g. '3.5' or '1'), the keystrokes are appended after the initial zero, resulting in corrupt values with leading zeros such as '03.5' or '01'. The user is forced to perform manual backspace deletion to fix the value, risking backend API validation rejections and payroll deduction calculation discrepancies.",
    "actual_result": "1. 'Deduct' input is pre-populated with active value '0' rather than an empty placeholder.\n2. Focusing the input field does not clear or select the '0'.\n3. Entering numbers appends to the zero, resulting in invalid leading-zero strings (e.g., '03.5' instead of '3.5').",
    "expected_result": "1. The 'Deduct' day(s) field must open completely blank per Figma V2, with no hardcoded pre-populated value.\n2. If a default numeric value is ever used, focusing the input must auto-select all text or clear the initial zero upon first keystroke.\n3. Input sanitization must strip unnecessary leading zeros and ensure clean decimal values (e.g. '3.5' instead of '03.5').",
    "act_img": "annotated_grace_period_deduct_leading_zero.png",
    "act_label": "Actual Portal: Hardcoded '0' Fails to Clear on Focus, Appending Input to '03.5'",
    "exp_img": "annotated_grace_period_deduct_leading_zero.png",
    "exp_label": "Figma V2 Spec: Clean Blank Input Field Without Pre-populated Zero",
    "extra_act_img": None,
    "extra_exp_label": None
}

if "UI-DEFECT-91" in content:
    print("UI-DEFECT-91 is already in defects_full_data.py!")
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
        print("Successfully inserted UI-DEFECT-91 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 insertion anchor!")
