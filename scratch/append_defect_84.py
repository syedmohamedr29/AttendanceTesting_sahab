# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_defect = {
    "id": "UI-DEFECT-84",
    "date": "24-Nov-2026",
    "sev": "P3 - MEDIUM",
    "color": "Blue",
    "module": "Attendance Policy — Global (Edit Policy Toast Notification Copy & Action State)",
    "title": "Attendance Policy Edit Flow Toast Notification Copy, Lifecycle Action State, & Icon Mismatch vs Approved Figma V2 (Displays 'Break policy created' Instead of 'Break Edited Successfully')",
    "desc": "Upon successfully updating/editing an existing Attendance Policy (such as adding a break rule to an existing Break Policy) at sp.dev.zoolwork.com/attendance/Configuration/policy, the top-right green success toast notification displays three critical discrepancies against approved Figma V2 specifications (Node 500-53768): 1. Action & Title Mismatch: The live UI displays a generic static title 'Success' and erroneously displays 'Break policy created' in the body text—falsely informing the user that a new policy was created instead of acknowledging that an existing policy was updated/edited. In Figma, the toast title is specifically 'Break Edited Successfully' (or 'Overtime Edited Successfully', 'Grace Period Edited Successfully'). 2. Dynamic Policy Name Interpolation: Live UI shows static lowercase text 'Break policy created', failing to dynamically interpolate the edited policy name. In Figma, the message dynamically reads '{policy_name} edited successfully' (e.g. 'Production break edited successfully'). 3. Leading Icon: Live UI renders an alert exclamation mark inside a circle (!), whereas Figma specifies an affirmative circular green checkmark (✓).",
    "actual_result": "1. Toast title displays generic static label 'Success' instead of 'Break Edited Successfully'.\n2. Toast body displays erroneous lifecycle action 'Break policy created' on an Edit operation, failing to indicate the policy was edited and ignoring dynamic policy name interpolation.\n3. Leading icon is an exclamation circle (!) rather than a success checkmark (✓).",
    "expected_result": "1. Toast title must be module-specific Title Case: 'Break Edited Successfully' (or Overtime / Grace Period) per Figma V2.\n2. Toast message body must confirm edit action with dynamic policy name: '{policy_name} edited successfully' (e.g. 'Production break edited successfully').\n3. Leading icon must be a green circular checkmark (✓).",
    "act_img": "annotated_actual_vs_expected_policy_edit_toast.png",
    "act_label": "Actual Live Toast on Edit: Title 'Success', Erroneous Message 'Break policy created', Exclamation Icon (!)",
    "exp_img": "annotated_actual_vs_expected_policy_edit_toast.png",
    "exp_label": "Figma V2 Edit Toast Spec: Title 'Break Edited Successfully', Dynamic Message '{policy_name} edited successfully', Checkmark (✓)",
    "extra_act_img": None,
    "extra_exp_label": None
}

if "UI-DEFECT-84" in content:
    print("UI-DEFECT-84 is already in defects_full_data.py!")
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
        print("Successfully inserted UI-DEFECT-84 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 insertion anchor!")
