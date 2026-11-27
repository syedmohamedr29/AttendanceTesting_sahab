# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-58",
    "date": "20-Nov-2026",
    "sev": "P3 - MEDIUM",
    "color": "Blue",
    "module": "Company Calendar / Holiday List - Publish Confirmation Dialog (Component Design)",
    "title": "Extraneous 'X' (Close Icon) Implemented in 'Publish Holidays' Dialog Header Deviating from Figma V2",
    "desc": "When triggering holiday publication via the 'Publish' button on the Holiday List page, the 'Publish Holidays' confirmation dialog renders an extraneous 'X' close button in the top-right corner of the modal card. According to Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), confirmation prompts must not include an 'X' close button in the header; dismissal and action are strictly governed by the explicit 'Cancel' and 'Confirm' buttons. Adding a close button breaks design system parity and permits ambiguous dismissals without explicit confirmation.",
    "actual_result": "1. 'Publish Holidays' confirmation modal renders a redundant 'X' close icon in the top-right corner.\n2. Inconsistent with Figma V2 specification which explicitly excludes the close icon.",
    "act_img": "annotated_actual_vs_expected_publish_holiday_close_x.png",
    "act_label": "Live Publish Modal with 'X' Close Button vs Figma V2 Specification Without 'X'",
    "expected_result": "1. Remove the 'X' close button from the 'Publish Holidays' modal dialog header.\n2. Dialog dismissal must be handled solely via 'Cancel' button or backdrop click, matching Figma V2 design system standard.",
    "exp_img": "annotated_actual_vs_expected_publish_holiday_close_x.png",
    "exp_label": "Figma V2 Design: Clean Confirmation Dialog Header Without Close 'X' Button"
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
        "Total Active Tracked Defects: 58 Issues (Strict Alphanumeric Order)",
        '"""',
        "",
        f"DEFECTS_DATA = {json.dumps(merged, indent=4, ensure_ascii=False)}",
        "",
        'if __name__ == "__main__":',
        "    print(f'Loaded {len(DEFECTS_DATA)} complete defect records.')",
    ]
    with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))
    print("Successfully updated scratch/defects_full_data.py to 58 defects!")
