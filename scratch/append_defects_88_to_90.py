# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_defects = [
    {
        "id": "UI-DEFECT-88",
        "date": "24-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Attendance Policy — Grace Period (Multi-Tier Leave Deduction & Card Container)",
        "title": "Grace Period Policy: Complete Omission of '+ Add Leave' Multi-Tier Deduction Workflow & Container Card Border Styling",
        "desc": "In the Create Grace Period Policy modal at sp.dev.zoolwork.com/attendance/Configuration/policy, the Leave Type deduction configuration card completely omits the '+ Add Leave' multi-tier allocation button specified in approved Figma V2 (Node 500-53768). In Figma, administrators can click '+ Add Leave' to define sequential deduction tiers across leave types (e.g. deduct first from Annual Leave balance, then Casual Leave, before fallback to Absent). In the live portal, this workflow is omitted entirely, restricting administrators to a single unexpandable Leave Type dropdown directly followed by Absent. Additionally, the outer container card lacks the defined #E4E7EC border outline and rounded 8px corner radius.",
        "actual_result": "1. Complete omission of '+ Add Leave' action button, restricting deduction configuration to a single tier.\n2. Inability to define multi-tier sequential leave deduction order prior to Absent fallback.\n3. Container card border outline (#E4E7EC) is omitted from the live UI.",
        "expected_result": "1. A dedicated '+ Add Leave' primary action link/button must be rendered below the primary Leave Type dropdown per Figma V2.\n2. Clicking '+ Add Leave' must dynamically append sequential leave balance deduction dropdown tiers.\n3. Container card must render with 1px solid #E4E7EC border and 8px border-radius.",
        "act_img": "annotated_grace_period_missing_add_leave.png",
        "act_label": "Actual Portal: Omission of '+ Add Leave' Button & Missing Card Border",
        "exp_img": "annotated_grace_period_missing_add_leave.png",
        "exp_label": "Figma V2 Spec: Dedicated '+ Add Leave' Action Enabling Multi-Tier Leave Allocation",
        "extra_act_img": None,
        "extra_exp_label": None
    },
    {
        "id": "UI-DEFECT-89",
        "date": "24-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Attendance Policy — Grace Period (Deviation Frequency & Deduction Default Values)",
        "title": "Grace Period Policy: Form Controls Prematurely Pre-Filled with Hardcoded Defaults ('Weekly', '0') Instead of Clean Placeholder State ('Select ∨', Empty Input)",
        "desc": "In the Create Grace Period Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), form controls under the 'When deviations are' section are prematurely pre-populated with arbitrary default values instead of opening in an unselected placeholder state per Figma V2: 1. Frequency Selector: Live UI hardcodes 'Weekly' in the 'times per' dropdown. In Figma, the dropdown opens in an unselected placeholder state 'Select ∨' requiring deliberate administrator choice. 2. Deduct Amount: Live UI pre-fills the 'Deduct' input with '0', bypassing required field validation and risking unintentional zero-day deductions. In Figma, the field is blank.",
        "actual_result": "1. Frequency dropdown 'times per' is hardcoded to 'Weekly' by default instead of placeholder 'Select ∨'.\n2. 'Deduct' day(s) numeric input is pre-filled with '0' instead of an empty input requiring user entry.",
        "expected_result": "1. Frequency dropdown must display unselected placeholder 'Select ∨' by default per Figma V2.\n2. Deduct day(s) input must be empty by default, enforcing explicit user entry and inline validation.",
        "act_img": "annotated_grace_period_hardcoded_defaults.png",
        "act_label": "Actual Portal: Hardcoded Defaults 'Weekly' and '0' Pre-selected",
        "exp_img": "annotated_grace_period_hardcoded_defaults.png",
        "exp_label": "Figma V2 Spec: Clean Unselected Placeholder State ('Select ∨' and Blank Input)",
        "extra_act_img": None,
        "extra_exp_label": None
    },
    {
        "id": "UI-DEFECT-90",
        "date": "24-Nov-2026",
        "sev": "P3 - MEDIUM",
        "color": "Blue",
        "module": "Attendance Policy — Grace Period (Policy Name Placeholders)",
        "title": "Grace Period Policy: Policy Name Input Placeholders Inconsistent vs Figma V2 (Arabic Input Missing Placeholder 'الإسكان' & English Inconsistency)",
        "desc": "In the Create Grace Period Policy modal at sp.dev.zoolwork.com/attendance/Configuration/policy, the Policy Name input fields display placeholder discrepancies against Figma V2: 1. Arabic Name Placeholder: In Figma V2, the Arabic Name input displays designated placeholder text 'الإسكان' (Housing). In the live UI, the field is completely blank with no placeholder. 2. English Name Placeholder: Live UI displays 'Enter policy name' whereas Figma specifies a clean input with no placeholder text.",
        "actual_result": "1. Arabic Policy Name input has no placeholder (empty) instead of Figma designated 'الإسكان'.\n2. English Policy Name input displays extraneous placeholder 'Enter policy name' vs Figma clean field.",
        "expected_result": "1. Arabic Policy Name input must display placeholder 'الإسكان' per Figma V2 design system.\n2. Policy Name inputs must follow consistent placeholder conventions across all policy creation forms.",
        "act_img": "annotated_grace_period_placeholders.png",
        "act_label": "Actual Portal: Missing Arabic Placeholder and Inconsistent English Placeholder",
        "exp_img": "annotated_grace_period_placeholders.png",
        "exp_label": "Figma V2 Spec: Arabic Placeholder 'الإسكان' Specified",
        "extra_act_img": None,
        "extra_exp_label": None
    }
]

added_text = ""
for d in new_defects:
    if d["id"] in content:
        print(f"{d['id']} is already in defects_full_data.py!")
    else:
        formatted = "    {\n"
        formatted += f'        "id": "{d["id"]}",\n'
        formatted += f'        "date": "{d["date"]}",\n'
        formatted += f'        "sev": "{d["sev"]}",\n'
        formatted += f'        "color": "{d["color"]}",\n'
        formatted += f'        "module": "{d["module"]}",\n'
        formatted += f'        "title": "{d["title"]}",\n'
        formatted += f'        "desc": {json.dumps(d["desc"])},\n'
        formatted += f'        "actual_result": {json.dumps(d["actual_result"])},\n'
        formatted += f'        "act_img": "{d["act_img"]}",\n'
        formatted += f'        "act_label": "{d["act_label"]}",\n'
        formatted += f'        "expected_result": {json.dumps(d["expected_result"])},\n'
        formatted += f'        "exp_img": "{d["exp_img"]}",\n'
        formatted += f'        "exp_label": "{d["exp_label"]}",\n'
        formatted += '        "extra_act_img": null,\n'
        formatted += '        "extra_exp_label": null\n'
        formatted += '    },\n'
        added_text += formatted

if added_text:
    search_str = '    {\n        "id": "V2-DEFECT-01",'
    if search_str in content:
        new_content = content.replace(search_str, added_text + search_str)
        with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
            f.write(new_content)
        print("Successfully inserted UI-DEFECT-88, 89, 90 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 anchor!")
