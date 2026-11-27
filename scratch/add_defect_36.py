# -*- coding: utf-8 -*-
import sys
import json

sys.path.append("d:/Code/Attendance Testing/scratch")
from defects_full_data import DEFECTS_DATA

# Check if UI-DEFECT-36 already exists
existing = [d for d in DEFECTS_DATA if d["id"] == "UI-DEFECT-36"]
if existing:
    print("UI-DEFECT-36 already exists in DEFECTS_DATA.")
else:
    defect_36 = {
        "id": "UI-DEFECT-36",
        "date": "19-Nov-2026",
        "sev": "P1 - CRITICAL",
        "color": "Red",
        "module": "Work Schedule · Flexible Hours (Per week)",
        "title": "Frontend Fails to Serialize 'totalWorkDurationInMinutes' & 'workDurationInMinutes' in Flexible 'Per week' Mode, Triggering Backend Failure ('SomethingWentWrong')",
        "desc": "When creating a Flexible Work Schedule/Shift Template in 'Per week' mode (flexibleType: 'Weekly'), entering weekly hours (e.g. 168 or 167.98 hours) and clicking 'Add Shift' triggers an error toast 'Error: SomethingWentWrong'. Code analysis of the Angular bundle (chunk 6992 -> buildFlexibleTemplatePayload) reveals that the frontend calculates totalWorkDurationInMinutes by summing individual daily slot durations (sumTotals). In 'Per week' mode, daily row inputs are hidden from the DOM, leaving all daily durations at 0. The frontend completely fails to bind or convert the master 'Hours per week' input into total minutes (Math.round(weeklyHours * 60)). Consequently, the HTTP POST payload transmits totalWorkDurationInMinutes: 0 and workDurationInMinutes: 0 for all days. The backend .NET 9 API validator (CreateFlexiWorkTemplateCommandValidator) rejects the payload because Weekly flexible templates strictly require totalWorkDurationInMinutes > 0, returning HTTP 400 and triggering the generic unhandled toast error.",
        "actual_result": "1. User sets 'Hours are set' to 'Per week' and enters valid weekly hours (e.g. 167.98h or 168h).\n2. Summary Card calculates 'Total Weekly: 167h 59m' (or '168h 00m') with 7 working days.\n3. Clicking 'Add Shift' fails immediately with red error toast: 'Error / SomethingWentWrong'.\n4. Network inspection reveals the frontend payload transmits totalWorkDurationInMinutes: 0 (or omits it) and workDurationInMinutes: 0 for all 7 days in flexiTimeSlots.\n5. The master 'Hours per week' value entered by the user is completely dropped and never passed in the request payload.\n6. Backend rejects totalWorkDurationInMinutes: 0 with HTTP 400 Bad Request, blocking creation of any Flexible Weekly schedule.",
        "act_img": "annotated_actual_flexible_weekly_payload_missing_duration.png",
        "act_label": "Actual Bug: 'SomethingWentWrong' on Submit (Payload Drops Weekly Duration & Sends 0)",
        "expected_result": "1. In 'Per week' mode, buildFlexibleTemplatePayload must read the master 'Hours per week' input and convert it to total minutes: Math.round(Number(weeklyHours) * 60).\n2. For 167.98h, payload must transmit totalWorkDurationInMinutes: 10079; for 168h, transmit totalWorkDurationInMinutes: 10080.\n3. In flexiTimeSlots, active working days must have isWorkingDay: true with valid recurrence rules and appropriate duration representation.\n4. Backend accepts the payload with HTTP 200/201 Success: 'Flexible work template created successfully'.\n5. UI displays success toast and navigates cleanly without throwing 'SomethingWentWrong'.",
        "exp_img": "annotated_expected_flexible_weekly_payload_contract.png",
        "exp_label": "Expected Specification: Correct Weekly Minute Serialization (10079m / 10080m) & Successful Save"
    }
    DEFECTS_DATA.append(defect_36)
    print("Appended UI-DEFECT-36.")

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
