# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_title = "Overtime Policy: Form Design Discrepancies (Free Text Multipliers, Missing Holiday Row, Missing Calculation Info Card, Missing Arabic Placeholder, & Split Radio Labels)"

updated_desc = "In the Create Overtime Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), deep design fidelity comparison against approved Figma V2 specification (Node 500-53768) reveals six major discrepancies: 1. Multiplier Controls: 'Working day' and 'Day Off' are implemented as free text/number inputs prefilled with '1.5' and a static 'x' suffix tag, instead of Figma-specified rate multiplier dropdowns ('Select v' offering 1x, 1.5x, 2x) to enforce valid rates. 2. Missing Holiday Multiplier Row: In Figma, Calculation formula specifies three distinct rows ('Working day', 'Day Off', and 'Holiday'). In the live UI, the 'Holiday' multiplier row is completely omitted / missing. 3. Missing Calculation Informational Callout Card: Figma specifies an informative callout box below the formula ('More about overtime calculation' displaying formula 'Overtime = No. of overtime hrs * [Total cost per hr + (Overtime multiple * hour base cost)]' with an SAR calculation example). This entire card is omitted in live UI. 4. Missing Arabic Placeholder: The Arabic secondary policy name input is blank and missing the Figma-specified placeholder 'الإسكان'. 5. Radio Option Layout & Typography: In Figma, radio options feature inline formatting (bold title followed immediately by explanation on the same line: 'All Extra Hrs: All extra hours beyond shifts are overtime.'). Live UI breaks each option into two distinct vertical lines, creating excessive vertical bloat. 6. Title Casing Mismatch: Live UI renders 'Day off' (lowercase 'off') instead of Figma's 'Day Off'."

updated_act = "1. Calculation formula multipliers implemented as free text inputs prefilled with '1.5' & static 'x' tag instead of dropdown selectors.\n2. 'Holiday' multiplier row is completely missing from the Calculation formula section.\n3. Informative callout card 'More about overtime calculation' (with formula & SAR example) is omitted.\n4. Arabic policy name input is completely blank with zero placeholder text (missing 'الإسكان').\n5. Radio button options are split into two vertical lines with redundant bold headers instead of inline flowing sentences.\n6. Label renders 'Day off' (lowercase) instead of 'Day Off'."

updated_exp = "1. Calculation formula multipliers must be implemented as dropdown selectors ('Select v' with 1x, 1.5x, 2x) per Figma V2.\n2. Calculation formula must include all 3 rows: 'Working day', 'Day Off', and 'Holiday'.\n3. Form must include the 'More about overtime calculation' callout card displaying the overtime formula and SAR example below the formula rows.\n4. Arabic policy name field must display the placeholder 'الإسكان'.\n5. Radio button labels must be concise inline sentences: bold title followed by description on the same line.\n6. Field label must match Figma title casing: 'Day Off'."

start_idx = content.find('"id": "UI-DEFECT-72"')
if start_idx != -1:
    brace_start = content.rfind('{', 0, start_idx)
    brace_end = content.find('},', start_idx)
    if brace_end != -1:
        new_block = f'''    {{
        "id": "UI-DEFECT-72",
        "date": "24-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Attendance Policy — Overtime Policy (Create / Edit Drawer)",
        "title": {json.dumps(new_title)},
        "desc": {json.dumps(updated_desc)},
        "actual_result": {json.dumps(updated_act)},
        "act_img": "annotated_actual_vs_expected_overtime_policy.png",
        "act_label": "Actual Live UI: Free Text Multipliers, Missing Holiday Row & Info Card, Split Radio Labels",
        "expected_result": {json.dumps(updated_exp)},
        "exp_img": "annotated_actual_vs_expected_overtime_policy.png",
        "exp_label": "Figma V2 Specification: Node 500-53768 - Dropdowns, 3 Rows, Info Card, Arabic Placeholder",
        "extra_act_img": null,
        "extra_exp_label": null
    }}'''
        content_updated = content[:brace_start] + new_block.strip() + content[brace_end+1:]
        with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
            f.write(content_updated)
        print("Successfully updated UI-DEFECT-72 in defects_full_data.py!")
