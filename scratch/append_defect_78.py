# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_defect = {
    "id": "UI-DEFECT-78",
    "date": "24-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Attendance Policy — Break Policy (Default State & Validation)",
    "title": "Create Break Policy: Break Type ('Paid') and Duration ('30 Mins') Dropdowns Prematurely Pre-selected by Default Instead of Unselected Placeholder State ('Select ∨')",
    "desc": "In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the initial state of the break configuration row violates Figma V2 design specifications and enterprise form standards. Upon opening the drawer, Break Type is prematurely pre-selected to 'Paid', Duration is pre-selected to '30 Mins', and Break Name is pre-filled with 'Lunch Break'. In the approved Figma V2 specification (Node 500-53768), Break Type must display an unselected placeholder 'Select ∨' requiring deliberate administrator interaction, Break Duration must display an unselected numeric input with placeholder '[ e.g. 30 ] [ mins ]', and Break Name must be empty. Defaulting to 'Paid' and '30 Mins' introduces significant payroll risk: administrators may unintentionally create paid break entitlements that incur employer payroll obligations without explicit selection. Furthermore, pre-selecting values bypasses form validation rules that should verify mandatory selection of break attributes.",
    "actual_result": "1. Break Type dropdown is prematurely pre-selected to 'Paid' by default upon drawer opening.\n2. Break Duration dropdown is prematurely pre-selected to '30 Mins' by default.\n3. Break Name input is pre-filled with 'Lunch Break' instead of displaying an empty placeholder.\n4. Form defaults bypass required selection validation and risk accidental creation of unauthorized paid breaks.",
    "expected_result": "1. Break Type dropdown must display the clean, unselected placeholder 'Select ∨' per Figma V2.\n2. Break Duration must display an unselected numeric input with placeholder '[ e.g. 30 ]' and unit badge '[ mins ]'.\n3. Break Name input must be empty initially, allowing users to enter custom break names.\n4. User must actively click the dropdown to select a break type (Paid or Unpaid).",
    "act_img": "annotated_break_dropdown_default_preselected.png",
    "act_label": "Actual Live UI: Break Type Pre-Selected to 'Paid' and Duration Pre-Selected to '30 Mins' by Default",
    "exp_img": "annotated_break_dropdown_default_preselected.png",
    "exp_label": "Figma V2 Specification: Node 500-53768 - Unselected Placeholder 'Select ∨' & Empty Inputs",
    "extra_act_img": None,
    "extra_exp_label": None
}

if "UI-DEFECT-78" in content:
    print("UI-DEFECT-78 is already in defects_full_data.py!")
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
        print("Successfully inserted UI-DEFECT-78 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 insertion anchor!")
