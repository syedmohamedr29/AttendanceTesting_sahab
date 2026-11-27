# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_defect = {
    "id": "UI-DEFECT-82",
    "date": "24-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Attendance Policy — Break (Break Rules Badge Color Scheme & Pill Styling)",
    "title": "Break Policy List Table 'Break Rules' Badges Rendered in Purple/Violet Instead of Approved Figma V2 Primary Blue for Paid Breaks",
    "desc": "In the Break Policy List table (sp.dev.zoolwork.com/attendance/Configuration/policy, Break tab), the 'Break Rules' column displays rule pills for each configured break within a policy. When comparing the live portal against approved Figma V2 specifications (V2_Scheduler & Policy - Node 500-53768), multiple design-fidelity discrepancies exist: 1. Color Token & Semantic Inconsistency: In Figma, Paid breaks (e.g. 'Lunch: 30 Mins (Paid)') are strictly specified with a Primary Blue color theme (Background: #EFF8FF, Border: #B2DDFF, Text: #175CD3), while Unpaid breaks (e.g. 'Tea: 15 Mins (Unpaid)') use a Neutral Slate/Grey theme (Background: #F2F4F7, Border: #EAECF0, Text: #344054). In the live portal, Paid breaks are rendered in an unauthorized Purple/Violet theme (Background: #F9F5FF, Border: #D6BBFB, Text: #6941C6), violating the design system's status token palette. 2. Badge Padding & Spacing: Badges in the live UI exhibit overly compressed vertical padding (2px vs Figma 6px) and tight horizontal gaps (4px vs Figma 8px), resulting in cramped text and crowded wrapping when multiple breaks are assigned. 3. Visual Hierarchy: The dual-tone system (Blue for Paid, Grey for Unpaid) is broken, confusing HR administrators reviewing policy structures at a glance.",
    "actual_result": "1. Paid break pills are rendered in Purple/Violet (text #6941C6, border #D6BBFB, bg #F9F5FF) instead of Primary Blue.\n2. Badge padding is cramped (approx 2px 8px vs Figma 6px 12px) with tight spacing between consecutive pills.\n3. Visual contrast between Paid and Unpaid break rules fails to conform to Figma's dual-tone status system.",
    "expected_result": "1. Paid break badges must strictly render with Figma V2 Primary Blue tokens: Background #EFF8FF, Border 1px solid #B2DDFF, Text color #175CD3 (or #0066FF).\n2. Unpaid break badges must render with Neutral Slate tokens: Background #F2F4F7, Border 1px solid #EAECF0, Text color #344054.\n3. Badge dimensions must maintain 6px 12px padding, 9999px rounded pill radius, and 8px horizontal gap between adjacent break pills.",
    "act_img": "annotated_actual_vs_expected_break_rules_badges.png",
    "act_label": "Actual Live Portal: Paid Break Badges Rendered in Purple (#7F56D9) with Cramped Padding",
    "exp_img": "annotated_actual_vs_expected_break_rules_badges.png",
    "exp_label": "Figma V2 Design Spec: Paid Breaks in Primary Blue (#175CD3 / #EFF8FF), Unpaid Breaks in Neutral Grey",
    "extra_act_img": None,
    "extra_exp_label": None
}

if "UI-DEFECT-82" in content:
    print("UI-DEFECT-82 is already in defects_full_data.py!")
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
        print("Successfully inserted UI-DEFECT-82 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 insertion anchor!")
