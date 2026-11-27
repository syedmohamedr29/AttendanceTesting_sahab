# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-64",
    "date": "20-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Company Calendar / Holiday List - Datepicker Component (Validation & minDate Constraint)",
    "title": "Datepicker Fails to Disable Past Dates & Past Months in Current Year Holiday Calendar, Allowing Selection of Invalid Dates Blocked by API ('Cit.Attendance:1706')",
    "desc": "In the 'Add Holidays' modal for the current calendar year (2026), the datepicker component fails to bind a minimum selectable date ('minDate'). Consequently, all historical dates (e.g. 1 through 19 Nov 2026) and all previous months (January through October 2026) remain fully enabled, clickable, and selectable in the UI. When a user selects any past date and submits, the backend .NET 9 API strictly rejects the creation command with HTTP 400 Bad Request: 'Cit.Attendance:1706: For current year, holiday dates must be future dates.' (Ref: Suite Test Cases HC-DTO-68 & HC-BUS-19). Permitting users to pick past dates that the system prohibits creates user confusion and submission failures. The UI datepicker must default to the current date and automatically disable past dates and past months.",
    "actual_result": "1. Datepicker enables past days (1 to 19 Nov 2026) and permits backward navigation ('<') to previous months in the current year.\n2. Users can select past dates and submit the form.\n3. Submission triggers unhandled failure or backend HTTP 400 error 'Cit.Attendance:1706: For current year, holiday dates must be future dates.'\n4. Frontend fails to proactively constrain user input to valid domain boundaries.",
    "act_img": "annotated_actual_add_holiday_past_dates_not_disabled.png",
    "act_label": "Live UI Datepicker: Past Dates (1-19 Nov) Enabled & Selectable vs API Rule 1706",
    "expected_result": "1. Datepicker must bind '[minDate]=\"today\"' (or current date + 1 day for strictly future dates) for current-year holiday creation.\n2. In the calendar popup, all past dates (1 to 19 Nov) must be visually disabled (greyed out with 'p-disabled' class and cursor: not-allowed).\n3. Backward month navigation arrow ('<') must be disabled when viewing the current month, preventing navigation to past months (Jan - Oct 2026).\n4. Prevent users from selecting invalid historical dates before form submission.",
    "exp_img": "annotated_actual_add_holiday_past_dates_not_disabled.png",
    "exp_label": "Expected Datepicker Validation: Past Dates & Past Months Disabled by Default"
}

if __name__ == "__main__":
    import defects_full_data
    existing_ids = set(d["id"] for d in defects_full_data.DEFECTS_DATA)
    print(f"Existing defects before merge: {len(existing_ids)}")
    
    merged = list(defects_full_data.DEFECTS_DATA)
    if NEW_DEFECT["id"] not in existing_ids:
        merged.append(NEW_DEFECT)
        print(f"Added {NEW_DEFECT['id']}")
    else:
        print(f"Already exists: {NEW_DEFECT['id']}")

    # Sort strictly ascending
    merged.sort(key=lambda d: d["id"])
    print(f"Total defects after merge: {len(merged)}")

    # Serialize back to defects_full_data.py
    out_lines = [
        "# -*- coding: utf-8 -*-",
        '"""',
        "Comprehensive Defect Dataset for Attendance 2 UI Audits",
        "Total Active Tracked Defects: 64 Issues (Strict Alphanumeric Order)",
        '"""',
        "",
        f"DEFECTS_DATA = {json.dumps(merged, indent=4, ensure_ascii=False)}",
        "",
        'if __name__ == "__main__":',
        "    print(f'Loaded {len(DEFECTS_DATA)} complete defect records.')",
    ]
    with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))
    print("Successfully updated scratch/defects_full_data.py to 64 defects!")
