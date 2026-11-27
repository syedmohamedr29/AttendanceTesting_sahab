# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-61",
    "date": "20-Nov-2026",
    "sev": "P3 - MEDIUM",
    "color": "Blue",
    "module": "Company Calendar / Holiday List - Toast Notifications & Feedback",
    "title": "Holiday Deletion Toast Notification Title & Copy Mismatch against Figma V2",
    "desc": "Upon confirming deletion of a holiday entry on the Company Holiday List page, the toast notification displays: Title = 'Success', Body = 'Holiday List has been deleted successfully'. Per the approved Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), the deletion toast notification requires: Title = 'Deleted Successfully', Body = 'Holidays deleted successfully'. The live copy uses generic system defaults and grammatically/semantically incorrect phrasing: phrasing it as 'Holiday List has been deleted successfully' misleads users into believing the entire annual holiday calendar list was deleted, rather than a single holiday item.",
    "actual_result": "1. Deletion toast notification title displays generic 'Success'.\n2. Deletion toast notification body displays 'Holiday List has been deleted successfully'.\n3. Misleading phrasing implies the entire annual calendar was wiped out rather than a single holiday record.",
    "act_img": "annotated_actual_vs_expected_delete_holiday_toast.png",
    "act_label": "Live Toast 'Success / Holiday List has been deleted...' vs Figma V2 'Deleted Successfully / Holidays deleted successfully'",
    "expected_result": "1. Toast notification title must be 'Deleted Successfully' per Figma V2 design.\n2. Toast notification body must be 'Holidays deleted successfully' per Figma V2 design.\n3. Update toast service call to reflect accurate item deletion status.",
    "exp_img": "annotated_actual_vs_expected_delete_holiday_toast.png",
    "exp_label": "Figma V2 Toast Specification: 'Deleted Successfully / Holidays deleted successfully'"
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
        "Total Active Tracked Defects: 61 Issues (Strict Alphanumeric Order)",
        '"""',
        "",
        f"DEFECTS_DATA = {json.dumps(merged, indent=4, ensure_ascii=False)}",
        "",
        'if __name__ == "__main__":',
        "    print(f'Loaded {len(DEFECTS_DATA)} complete defect records.')",
    ]
    with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))
    print("Successfully updated scratch/defects_full_data.py to 61 defects!")
