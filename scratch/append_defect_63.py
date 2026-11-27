# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-63",
    "date": "20-Nov-2026",
    "sev": "P1 - CRITICAL",
    "color": "Red",
    "module": "Company Calendar / Holiday List - Future Year Planning (Datepicker & Creation Controls)",
    "title": "CRITICAL BLOCKER IN UI: Unable to Add Holidays for Future Years (Calendar Months / Dates Disabled in 2027+ and '+ Add Holiday' Button Missing on Future Year Landing Page)",
    "desc": "CRITICAL QA & ENTERPRISE SCHEDULING BLOCKER: When attempting to configure company holidays for future years (e.g. 2027), users and HR administrators are completely blocked by dual frontend failures:\n1. Datepicker Months / Dates Disabled in Future Years: In the 'Add Holidays' modal, navigating the datepicker forward to 2027 reveals that all 12 months ('Jan' through 'Dec') are disabled and greyed out. The datepicker artificially clamps 'maxDate' to the current calendar year ('31 Dec 2026'), preventing any future date selection.\n2. Missing Creation Controls on Future Year Page: When switching the main Holiday List landing page dropdown to 2027, the empty state displays 'No holidays added / Add holidays for the selected year.', but the '+ Add Holiday' button is completely missing from the DOM (Count: 0).\nBusiness Impact: Organizations must configure statutory and company holidays for the upcoming year (Y+1 = 2027) well in advance to enable future shift rosters, work templates, rotation cycles, and employee holiday planning. While the backend .NET 9 API fully supports creating next year's calendar ('yearlyCalendar.year = Y+1', Ref: DOC-B-02), the UI completely locks out future year holiday creation.",
    "actual_result": "1. CRITICAL BLOCKER: Users are unable to add or configure holidays for future years (e.g. 2027).\n2. Datepicker in 'Add Holidays' modal disables all 12 months in 2027, preventing date selection.\n3. Main landing page on future year 2027 completely omits the '+ Add Holiday' button.\n4. Zero operational pathway exists in the UI to initialize or schedule next year's holidays.",
    "act_img": "annotated_actual_add_holiday_future_year_disabled.png",
    "act_label": "Live UI: Datepicker All Months Disabled in 2027 & Missing '+ Add Holiday' Button",
    "expected_result": "1. Datepicker must allow selecting dates across the supported multi-year horizon (current year and upcoming planning year, Y+1 = 2027).\n2. Main Holiday List landing page must display the '+ Add Holiday' button on future years (e.g. 2027) to allow creating and publishing upcoming annual holiday schedules.\n3. Creation modal must dynamically adapt to the selected year context (e.g. 'Add Holidays - 2027').",
    "exp_img": "annotated_actual_add_holiday_future_year_disabled.png",
    "exp_label": "Expected Future Year Planning Capability (2027+ Unlocked Datepicker & Creation CTA)"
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
        "Total Active Tracked Defects: 63 Issues (Strict Alphanumeric Order)",
        '"""',
        "",
        f"DEFECTS_DATA = {json.dumps(merged, indent=4, ensure_ascii=False)}",
        "",
        'if __name__ == "__main__":',
        "    print(f'Loaded {len(DEFECTS_DATA)} complete defect records.')",
    ]
    with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))
    print("Successfully updated scratch/defects_full_data.py to 63 defects!")
