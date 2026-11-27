# -*- coding: utf-8 -*-
import json

new_defects = [
    {
        "id": "UI-DEFECT-72",
        "date": "24-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Attendance Policy — Overtime Policy (Create / Edit Drawer)",
        "title": "Overtime Policy: Calculation Formula Dropdowns Implemented as Free Text & Redundant Radio Button Labels",
        "desc": "In the Overtime Policy creation and edit drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the Calculation Formula section defines multiplier rates for 'Working day', 'Day Off', and 'Holiday'. In the approved Figma V2 specification (Node 500-53768), each multiplier is specified as a rate multiplier dropdown selector ('Select v' offering pre-defined rates such as 1x, 1.5x, 2x). In the live UI, these controls are implemented as free text/number inputs prefilled with '1.5' and a static 'x' suffix badge, failing to enforce valid company multiplier values. Furthermore, the label displays 'Day off' (lowercase 'off') instead of Figma's 'Day Off', and radio button options in the live UI inject redundant duplicate bold prefixes (e.g., 'All Extra Hrs: All Extra Hours Worked', 'Before Shift Starts: Before Shift Starts', 'After Shift Ends: After Shift Ends') repeating the option name twice, whereas Figma specifies clean single-sentence labels.",
        "actual_result": "1. Multipliers for Working day, Day off, and Holiday are implemented as free text/number inputs with static 'x' badge instead of dropdown selectors.\n2. Label casing mismatch: Live renders 'Day off' instead of 'Day Off'.\n3. Radio button options contain redundant duplicate prefixes (e.g. 'All Extra Hrs: All Extra Hours Worked', 'Before Shift Starts: Before Shift Starts').\n4. Lack of input restriction allows arbitrary/invalid decimal multiplier rates.",
        "act_img": "annotated_actual_vs_expected_overtime_policy.png",
        "act_label": "Actual Live UI: Free Text Multipliers & Redundant Radio Labels",
        "expected_result": "1. Calculation formula multipliers must be implemented as dropdown selectors ('Select v') with company standard options (1x, 1.5x, 2x) per Figma V2.\n2. Field label must match Figma title casing: 'Day Off'.\n3. Radio button labels must be concise single sentences without redundant prefixes ('All Extra Hours Worked', 'Before Shift Starts', 'After Shift Ends', 'Both (Before & After Shift)').",
        "exp_img": "annotated_actual_vs_expected_overtime_policy.png",
        "exp_label": "Figma V2 Specification: Node 500-53768 - Dropdown Multipliers & Clean Radio Options",
        "extra_act_img": None,
        "extra_exp_label": None
    },
    {
        "id": "UI-DEFECT-73",
        "date": "24-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Attendance Policy — Grace Period Policy (Create / Edit Drawer)",
        "title": "Grace Period Policy: Deviation Controls Implemented as Dropdowns & Complete Omission of '+ Add Leave' Multi-Tier Allocation",
        "desc": "In the Grace Period Policy creation drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), administrators configure deviation thresholds and leave deductions. In the approved Figma V2 specification (Node 500-53768), 'Late check-in' and 'Early check-out' are designed as numeric text inputs with placeholder '[ e.g. 15 ] Mins' allowing flexible threshold minutes. In the live portal, they are incorrectly implemented as dropdown selectors ('Select v'). Furthermore, under 'Deduct day(s) from leave balance in the following orders', Figma provides a prominent '+ Add Leave' button allowing administrators to establish cascading multi-tier leave balance deductions (e.g. 1st Annual Leave, 2nd Casual Leave) before falling back to unpaid Absent. In the live UI, the '+ Add Leave' action is completely omitted, forcing a single hardcoded leave type, and fields default to hardcoded values ('Weekly' and '0') rather than selectable options.",
        "actual_result": "1. 'Late check-in' and 'Early check-out' are implemented as dropdown selects instead of flexible numeric text inputs with 'Mins' suffix.\n2. Complete omission of '+ Add Leave' button, restricting administrators to a single leave deduction rule and preventing multi-tier leave balance allocation.\n3. Hardcoded defaults ('Weekly', '0') applied without user selection.",
        "act_img": "annotated_actual_vs_expected_grace_period_policy.png",
        "act_label": "Actual Live UI: Dropdown Thresholds & Missing '+ Add Leave' Button",
        "expected_result": "1. Late check-in and Early check-out must be numeric text inputs with placeholder '[ e.g. 15 ] Mins' per Figma V2.\n2. A '+ Add Leave' button must be implemented under leave deduction order, enabling sequential deduction tiers before fallback to Absent.\n3. Frequency selector ('times per') must offer clean options (Weekly, Bi-Weekly, Monthly) via dropdown.",
        "exp_img": "annotated_actual_vs_expected_grace_period_policy.png",
        "exp_label": "Figma V2 Specification: Node 500-53768 - Numeric Inputs & Multi-Tier '+ Add Leave' Flow",
        "extra_act_img": None,
        "extra_exp_label": None
    },
    {
        "id": "UI-DEFECT-74",
        "date": "24-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Attendance Policy — Break Policy (Create / Edit Drawer)",
        "title": "Break Policy: Duration Control Restricted to Rigid Dropdown, Premature Row 1 Delete Icon, & Missing Arabic Placeholder",
        "desc": "In the Break Policy creation drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), several discrepancies exist against Figma V2 (Node 500-53768). In Figma, 'Break Duration' is specified as a numeric text input with unit suffix '[ e.g. 30 ] mins', supporting any custom duration required by company policy. In the live UI, it is implemented as a rigid dropdown with fixed 15-minute presets ('30 Mins v'), preventing granular durations (e.g., 10, 20, 25 mins). Additionally, the live UI renders a disabled delete row icon ('-') on the very first row (Row 1), whereas Figma specifies that Row 1 has NO delete icon at all (the delete icon only appears dynamically on Row 2+ when additional breaks are added). Furthermore, the Arabic Break Name input field lacks the Figma-specified placeholder 'الإسكان'.",
        "actual_result": "1. Break Duration is restricted to a rigid dropdown selector with 15-minute intervals instead of a flexible numeric text input with 'mins' suffix.\n2. Disabled delete icon ('-') is prematurely rendered on mandatory Row 1.\n3. Arabic Break Name input field is missing placeholder text 'الإسكان'.",
        "act_img": "annotated_actual_vs_expected_break_policy.png",
        "act_label": "Actual Live UI: Rigid Dropdown Duration & Premature Row 1 Delete Icon",
        "expected_result": "1. Break Duration must be implemented as a numeric text input with placeholder '[ e.g. 30 ] mins' per Figma V2.\n2. Row 1 must have no delete icon; delete icon ('-') must only appear dynamically on Row 2 and subsequent rows.\n3. Arabic input field must display the placeholder 'الإسكان'.",
        "exp_img": "annotated_actual_vs_expected_break_policy.png",
        "exp_label": "Figma V2 Specification: Node 500-53768 - Numeric Duration Input & Clean Row 1",
        "extra_act_img": None,
        "extra_exp_label": None
    },
    {
        "id": "UI-DEFECT-75",
        "date": "24-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Attendance Policy — Global (Overtime, Grace Period, & Break Modals)",
        "title": "Global Policy Modals: Silent Validation Failure on Incomplete Rules & Missing Inline Field Error Highlighting",
        "desc": "Across all three Attendance Policy creation drawers (Overtime, Grace Period, and Break), form validation behavior fails to meet enterprise design standards and Figma specifications. When a user clicks the primary 'Create' button without entering a Policy Name, the portal displays only a transient floating toast in the top-right corner ('Error / Please enter a policy name'). Critically, the Policy Name input field receives zero inline visual feedback: no red border highlight, no border color state change, and no red helper text ('Policy Name is required'). Even worse, when required sub-rules (such as calculation formula multipliers, deviation rules, or break durations) are left unconfigured or cleared, clicking 'Create' produces ZERO response: no toast appears, no inline error is shown, and no API request is dispatched, leading users to believe the button has frozen or crashed.",
        "actual_result": "1. Missing inline error styling (no red border, no red helper message) on Policy Name and required inputs upon validation failure.\n2. Incomplete sub-rules cause silent validation failure where clicking 'Create' produces zero feedback or request dispatch.\n3. Form validation relies exclusively on a transient toast that disappears after 3 seconds, leaving no persistent error context.",
        "act_img": "annotated_actual_vs_expected_policy_silent_validation.png",
        "act_label": "Actual Live UI: Floating Toast Only & Zero Inline Field Error Highlighting",
        "expected_result": "1. When validation fails, invalid/required fields must receive red border outlines (#DE350B) and persistent inline helper text (e.g. 'Policy Name is required').\n2. Sub-rule validation must provide explicit inline error guidance rather than failing silently.\n3. 'Create' button should either remain disabled until mandatory inputs are satisfied or provide comprehensive field-level error messages upon click.",
        "exp_img": "annotated_actual_vs_expected_policy_silent_validation.png",
        "exp_label": "Enterprise Validation Specification: Inline Red Borders & Persistent Field Helper Errors",
        "extra_act_img": None,
        "extra_exp_label": None
    },
    {
        "id": "UI-DEFECT-76",
        "date": "24-Nov-2026",
        "sev": "P3 - MEDIUM",
        "color": "Blue",
        "module": "Attendance Policy — Policy Landing Table Card Headers",
        "title": "Policy List Table Card Header CTA Mislabeled ('Create' vs 'Create Policy') & Tab Header Capitalization Inconsistency",
        "desc": "On the Policy landing page (sp.dev.zoolwork.com/attendance/Configuration/policy) across all three policy tabs (Overtime, Grace Period, Break), the primary action button on empty states and table card headers is labeled simply 'Create'. In approved Figma V2 (Node 500-53768), the primary CTA is explicitly labeled 'Create Policy'. Furthermore, Figma V2 exhibits inconsistent title casing across the three tab table headers ('Overtime Policy list' vs 'Grace period Policy list' vs 'Break Policy List'). Both the live UI and specifications require standardization to clear, professional title casing ('Create Policy' and 'Overtime Policy List', 'Grace Period Policy List', 'Break Policy List').",
        "actual_result": "1. Primary button is mislabeled 'Create' instead of 'Create Policy' across all policy list headers.\n2. Title casing inconsistencies across tab headers in Figma specifications ('Overtime Policy list' vs 'Grace period Policy list' vs 'Break Policy List').",
        "act_img": "annotated_actual_vs_expected_policy_table_cta.png",
        "act_label": "Actual Live UI: Button Mislabeled 'Create'",
        "expected_result": "1. Primary action button on table headers must be labeled 'Create Policy' per Figma V2 specifications.\n2. Standardize tab table header titles to uniform Title Case: 'Overtime Policy List', 'Grace Period Policy List', 'Break Policy List'.",
        "exp_img": "annotated_actual_vs_expected_policy_table_cta.png",
        "exp_label": "Figma V2 Specification: Node 500-53768 - Button Labeled 'Create Policy'",
        "extra_act_img": None,
        "extra_exp_label": None
    }
]

file_path = "scratch/defects_full_data.py"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# We need to insert new_defects before 'V2-DEFECT-01'
target = '        "id": "V2-DEFECT-01",'

if "UI-DEFECT-72" in content:
    print("UI-DEFECT-72 is already in defects_full_data.py!")
else:
    # Format new defects as formatted Python dict string
    formatted_entries = []
    for d in new_defects:
        formatted = "    {\n"
        formatted += f'        "id": "{d["id"]}",\n'
        formatted += f'        "date": "{d["date"]}",\n'
        formatted += f'        "sev": "{d["sev"]}",\n'
        formatted += f'        "color": "{d["color"]}",\n'
        formatted += f'        "module": "{d["module"]}",\n'
        formatted += f'        "title": "{d["title"]}",\n'
        formatted += f'        "desc": "{d["desc"]}",\n'
        
        # multiline handling
        act_res_esc = d["actual_result"].replace('"', '\\"').replace('\n', '\\n')
        formatted += f'        "actual_result": "{act_res_esc}",\n'
        formatted += f'        "act_img": "{d["act_img"]}",\n'
        formatted += f'        "act_label": "{d["act_label"]}",\n'
        
        exp_res_esc = d["expected_result"].replace('"', '\\"').replace('\n', '\\n')
        formatted += f'        "expected_result": "{exp_res_esc}",\n'
        formatted += f'        "exp_img": "{d["exp_img"]}",\n'
        formatted += f'        "exp_label": "{d["exp_label"]}",\n'
        formatted += '        "extra_act_img": null,\n'
        formatted += '        "extra_exp_label": null\n'
        formatted += '    },\n'
        formatted_entries.append(formatted)
        
    insertion = "".join(formatted_entries)
    
    # Insert right before the object containing target
    # find `    {\n        "id": "V2-DEFECT-01",`
    search_str = '    {\n        "id": "V2-DEFECT-01",'
    if search_str in content:
        new_content = content.replace(search_str, insertion + search_str)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("Successfully inserted UI-DEFECT-72 through UI-DEFECT-76 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 insertion anchor!")
