# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

# Define the updated UI-DEFECT-74
defect_74 = {
    "id": "UI-DEFECT-74",
    "date": "24-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Attendance Policy — Break Policy (Container Card & Layout)",
    "title": "Break Policy: Breaks Section Container Card Border & Horizontal Divider Line Omitted from Live UI",
    "desc": "In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the Breaks configuration section lacks the structural card container border and visual division specified in Figma V2 (Node 500-53768). In Figma, the entire breaks area is wrapped in a dedicated, rounded card container (border: 1px solid #E4E7EC, border-radius: 8px) and a full-width horizontal divider line (<hr>) separates the break list from the Total Duration calculation footer. In the live portal, the enclosing card border is missing (elements sit bare directly on the white drawer canvas) and the horizontal divider line is completely omitted, leaving awkward empty whitespace.",
    "actual_result": "1. Breaks section lacks the enclosing rounded card border container; elements sit bare on the canvas.\n2. Horizontal divider line separating '+ Add Break' from Total Duration is completely missing.",
    "expected_result": "1. Entire Breaks section must be enclosed in a rounded container card (#E4E7EC, 8px radius) per Figma V2.\n2. A clean horizontal divider line must separate the break entries from the total duration footer.",
    "act_img": "annotated_actual_vs_expected_break_policy.png",
    "act_label": "Actual Live UI: Missing Breaks Card Border & Missing Horizontal Divider Line",
    "exp_img": "annotated_actual_vs_expected_break_policy.png",
    "exp_label": "Figma V2 Specification: Node 500-53768 - Enclosed Card Container & Horizontal Divider Line",
    "extra_act_img": None,
    "extra_exp_label": None
}

defect_79 = {
    "id": "UI-DEFECT-79",
    "date": "24-Nov-2026",
    "sev": "P1 - CRITICAL",
    "color": "Red",
    "module": "Attendance Policy — Break Policy (Calculation Engine)",
    "title": "Break Policy: Total Duration Calculation Engine Failure (Displays '0 Mins' Despite Configured Break Durations)",
    "desc": "In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the calculation engine for Total Duration fails to sum active break row durations. When an administrator configures a break duration (e.g. Row 1 with 30 Mins), the 'Total Duration' field fails to recalculate dynamically and remains stuck displaying '0 Mins'. In Figma V2 (Node 500-53768), Total Duration must dynamically sum all configured break durations in real time (e.g. 30 Mins). This is a critical functional state management defect in the Angular component's reactive FormArray valueChanges subscription.",
    "actual_result": "1. 'Total Duration' displays '0 Mins' even when Break Row 1 duration is set to '30 Mins'.\n2. Real-time duration summation fails to execute upon selecting or modifying break durations.",
    "expected_result": "1. 'Total Duration' must dynamically sum and display the total duration across all active break rows (e.g. '30 Mins') per Figma V2.\n2. Real-time updates must trigger on duration input change.",
    "act_img": "annotated_break_calculation_failure.png",
    "act_label": "Actual Live UI: Row 1 Duration Set to 30 Mins but Total Duration Stuck at '0 Mins'",
    "exp_img": "annotated_break_calculation_failure.png",
    "exp_label": "Figma V2 Specification: Node 500-53768 - Real-Time Dynamic Total Duration Summation",
    "extra_act_img": None,
    "extra_exp_label": None
}

defect_80 = {
    "id": "UI-DEFECT-80",
    "date": "24-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Attendance Policy — Break Policy (Duration Control & Row Actions)",
    "title": "Break Policy: Duration Control Restricted to Rigid 15-Minute Dropdown Instead of Flexible Numeric Input with Unit Badge ('mins')",
    "desc": "In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the Break Duration input control deviates from approved Figma V2 specifications (Node 500-53768). In Figma, Break Duration is specified as a flexible numeric text input with placeholder '[ e.g. 30 ]' and an attached unit badge '[ mins ]', supporting any custom duration required by company policy (e.g. 10, 20, 25, 45, 60 mins). In the live portal, it is implemented as a rigid dropdown selector ('30 Mins v') with fixed 15-minute presets, preventing granular break durations like 10-minute prayer breaks or 20-minute rest intervals. Additionally, on mandatory Row 1, a disabled delete row icon ('-') is prematurely rendered (in Figma, Row 1 has no delete icon; '-' appears only dynamically on Row 2+).",
    "actual_result": "1. Break Duration is restricted to a rigid dropdown selector with 15-minute presets instead of a numeric text input with 'mins' suffix badge.\n2. Mandatory Row 1 prematurely displays a disabled delete row icon ('-').",
    "expected_result": "1. Break Duration must be implemented as a numeric text input with placeholder '[ e.g. 30 ]' and unit suffix badge '[ mins ]' per Figma V2.\n2. Row 1 must have no delete icon; '-' must only appear on Row 2+.",
    "act_img": "annotated_actual_vs_expected_break_policy.png",
    "act_label": "Actual Live UI: Rigid Dropdown Selector ('30 Mins v') & Premature Delete Row Icon",
    "exp_img": "annotated_actual_vs_expected_break_policy.png",
    "exp_label": "Figma V2 Specification: Node 500-53768 - Numeric Input '[ e.g. 30 ] mins' & Clean Row 1",
    "extra_act_img": None,
    "extra_exp_label": None
}

def format_entry(d):
    f = "    {\n"
    f += f'        "id": "{d["id"]}",\n'
    f += f'        "date": "{d["date"]}",\n'
    f += f'        "sev": "{d["sev"]}",\n'
    f += f'        "color": "{d["color"]}",\n'
    f += f'        "module": "{d["module"]}",\n'
    f += f'        "title": "{d["title"]}",\n'
    f += f'        "desc": {json.dumps(d["desc"])},\n'
    f += f'        "actual_result": {json.dumps(d["actual_result"])},\n'
    f += f'        "act_img": "{d["act_img"]}",\n'
    f += f'        "act_label": "{d["act_label"]}",\n'
    f += f'        "expected_result": {json.dumps(d["expected_result"])},\n'
    f += f'        "exp_img": "{d["exp_img"]}",\n'
    f += f'        "exp_label": "{d["exp_label"]}",\n'
    f += '        "extra_act_img": null,\n'
    f += '        "extra_exp_label": null\n'
    f += '    }'
    return f

# Replace UI-DEFECT-74 block
idx_74 = content.find('"id": "UI-DEFECT-74"')
if idx_74 != -1:
    b_start = content.rfind('{', 0, idx_74)
    b_end = content.find('},', idx_74)
    content = content[:b_start] + format_entry(defect_74).strip() + content[b_end+1:]
    print("Replaced UI-DEFECT-74")

# Insert UI-DEFECT-79 and UI-DEFECT-80 before V2-DEFECT-01
if "UI-DEFECT-79" not in content:
    insertion = format_entry(defect_79) + ",\n" + format_entry(defect_80) + ",\n"
    search_str = '    {\n        "id": "V2-DEFECT-01",'
    content = content.replace(search_str, insertion + search_str)
    print("Inserted UI-DEFECT-79 and UI-DEFECT-80")

with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
    f.write(content)

print("Saved scratch/defects_full_data.py")
