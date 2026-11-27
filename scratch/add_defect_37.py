# -*- coding: utf-8 -*-
import sys
import json

sys.path.append("d:/Code/Attendance Testing/scratch")
from defects_full_data import DEFECTS_DATA

# Check if UI-DEFECT-37 already exists
existing = [d for d in DEFECTS_DATA if d["id"] == "UI-DEFECT-37"]
if existing:
    print("UI-DEFECT-37 already exists.")
else:
    defect_37 = {
        "id": "UI-DEFECT-37",
        "date": "19-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Work Schedule · Flexible Hours (Per day & Per week Controls)",
        "title": "Flexible Hours Stepper Down Arrow Decrements into Negative Values (-1, -2, -3) Due to Missing 'min=0' Constraint (Applies to Both 'Per day' & 'Per week')",
        "desc": "In the 'Work Schedule · Flexible hours' section, the number inputs for both master 'Hours per day' (in 'Per day' mode) and 'Hours per week' (in 'Per week' mode) fail to configure a minimum boundary (min='0' or [min]='0'). When the input is at 0 (or empty) and the user clicks the stepper Down arrow (v), the input continuously decrements into negative numbers (-1, -2, -3, etc.). Because negative working hours are physically impossible, the input stepper must be strictly constrained to only allowed positive values. The down arrow must clamp and disable at 0 (or 0.00 / 0.01), preventing decrement into negative numbers. Furthermore, the up arrow (^) should clamp at the maximum allowable positive value (23.99 / 24.00 hours for daily, and 168.00 hours for weekly).",
        "actual_result": "1. In 'Per day' mode, clicking the Down arrow (v) on the master 'Hours per day' input decrements below 0 into negative integers (e.g. -1, -2, -3).\n2. In 'Per week' mode, clicking the Down arrow (v) on the master 'Hours per week' input similarly decrements below 0 into negative integers (e.g. -1, -2).\n3. The number input element lacks HTML/component attributes min='0' and max='24' / max='168'.\n4. The stepper spinner controls never disable or clamp, allowing users to decrement unbounded into negative numbers and produce invalid negative schedule calculations.",
        "act_img": "annotated_actual_flexible_stepper_negative_values.png",
        "act_label": "Actual Bug: Stepper Down Arrow Decrements to Negative Values (-3h Daily / -1h Weekly)",
        "expected_result": "1. Stepper controls on both 'Hours per day' and 'Hours per week' must enforce a strict lower bound of 0 ([min]='0' or min='0.00').\n2. Clicking the Down arrow (v) must STOP at 0 (or 0.00 / 0.01) and become disabled/inactive, preventing any decrement into negative values.\n3. Clicking the Up arrow (^) must clamp at the maximum allowable positive threshold (23.99 or 24.00 for daily, 168.00 for weekly).\n4. Only positive numbers must be permitted through stepper controls or direct typing.",
        "exp_img": "annotated_expected_flexible_stepper_clamped_positive.png",
        "exp_label": "Expected Specification: Bounded Stepper Controls (min=0.00 Clamped, Down Arrow Disabled at 0)"
    }
    DEFECTS_DATA.append(defect_37)
    print("Appended UI-DEFECT-37.")

out_lines = [
    "# -*- coding: utf-8 -*-",
    "import sys",
    "import os",
    "",
    f"# Complete {len(DEFECTS_DATA)} defect dictionary with all requested fields",
    "DEFECTS_DATA = " + json.dumps(DEFECTS_DATA, indent=4, ensure_ascii=False),
    "",
    "print(f'Loaded {len(DEFECTS_DATA)} complete defect records.')"
]

with open("d:/Code/Attendance Testing/scratch/defects_full_data.py", "w", encoding="utf-8") as f:
    f.write("\n".join(out_lines))

print(f"[SUCCESS] Saved {len(DEFECTS_DATA)} defects to defects_full_data.py")
