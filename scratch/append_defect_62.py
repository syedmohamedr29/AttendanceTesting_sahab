# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-62",
    "date": "20-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Company Calendar / Holiday List - Row Action Controls & Business Rule Enforcement",
    "title": "Row Action Three-Dot Menu ('⋮') Remains Enabled on Current Date Holiday (Business Rule Mandates Disabling for Past and Current Dates; Only Strictly Future Dates Permitted)",
    "desc": "On the Company Holiday List landing table, the row action three-dot menu ('⋮') remains fully enabled and clickable for holidays occurring on the current calendar date (today = '20 Nov 2026'). Per the established domain business rules, company holidays are operational attendance rules: the three-dot kebab action menu MUST be disabled for both past holidays (date < today) AND current day holidays (date == today) to preserve active operational shift integrity. Only strictly future day holidays (date > today) should have the three-dot action menu enabled. Frontend date comparison logic strictly checks 'holidayDate < today' rather than 'holidayDate <= today' (or 'isSameOrBefore(today, \"day\")'), allowing ongoing current-day holidays to be edited or deleted while active.",
    "actual_result": "1. Three-dot kebab menu ('⋮') is active and enabled for holidays falling on the current calendar date ('20 Nov 2026').\n2. Users can open the kebab menu and trigger Edit or Delete operations on active ongoing holidays.\n3. Violates the business rule requiring kebab actions to be disabled for both past and current dates.",
    "act_img": "annotated_actual_holiday_row_current_date_kebab_enabled.png",
    "act_label": "Live UI: Three-Dot Menu Active on Today's Holiday ('20 Nov 2026')",
    "expected_result": "1. The three-dot action menu ('⋮') must be disabled whenever holiday date is on or before the current date ('holiday.startDate <= currentDate').\n2. Three-dot menu must ONLY be enabled for strictly future holiday dates ('holiday.startDate > currentDate').\n3. Display a disabled visual style (opacity, cursor: not-allowed) or informative tooltip explaining that past and ongoing holidays cannot be modified.",
    "exp_img": "annotated_actual_holiday_row_current_date_kebab_enabled.png",
    "exp_label": "Expected Business Rule: Three-Dot Disabled for Past and Current Dates"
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
        "Total Active Tracked Defects: 62 Issues (Strict Alphanumeric Order)",
        '"""',
        "",
        f"DEFECTS_DATA = {json.dumps(merged, indent=4, ensure_ascii=False)}",
        "",
        'if __name__ == "__main__":',
        "    print(f'Loaded {len(DEFECTS_DATA)} complete defect records.')",
    ]
    with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))
    print("Successfully updated scratch/defects_full_data.py to 62 defects!")
