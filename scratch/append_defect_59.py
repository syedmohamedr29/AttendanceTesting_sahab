# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-59",
    "date": "20-Nov-2026",
    "sev": "P3 - MEDIUM",
    "color": "Blue",
    "module": "Company Calendar / Holiday List - Table Card Action Bar (Component Styling)",
    "title": "Table Card '+ Add Holiday' Button Incorrectly Styled as Primary Solid Filled Button Instead of Figma V2 Ghost Link",
    "desc": "On the Company Holiday List landing page, the '+ Add Holiday' action button inside the table card header is rendered as a prominent solid blue button (class 'btn-primary' with solid background '#0066CC' and white text). Per the approved Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), table card header actions must be styled as clean text/ghost link buttons (transparent background with brand blue text '#0747A6' and plus icon). Rendering it as a solid filled button introduces visual clutter and directly competes with the primary page-level 'Publish' CTA button above it, violating design system visual hierarchy.",
    "actual_result": "1. '+ Add Holiday' button is styled as a solid blue primary button ('btn-primary') with white text.\n2. Card-level action visually clashes with the top-level 'Publish' primary button, disrupting page hierarchy.",
    "act_img": "annotated_actual_vs_expected_add_holiday_button_style.png",
    "act_label": "Live Holiday List with Solid Blue Button vs Figma V2 Ghost Link Action",
    "expected_result": "1. '+ Add Holiday' must be styled as a ghost / text link action with transparent background and blue text ('color: #0747A6' / '#003882').\n2. Maintain clear visual hierarchy: page actions = Solid Primary Button; inner card table actions = Text Link / Ghost Button.",
    "exp_img": "annotated_actual_vs_expected_add_holiday_button_style.png",
    "exp_label": "Figma V2 Design: Clean Text Link Action '+ Add Holiday' on Card Header"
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
        "Total Active Tracked Defects: 59 Issues (Strict Alphanumeric Order)",
        '"""',
        "",
        f"DEFECTS_DATA = {json.dumps(merged, indent=4, ensure_ascii=False)}",
        "",
        'if __name__ == "__main__":',
        "    print(f'Loaded {len(DEFECTS_DATA)} complete defect records.')",
    ]
    with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))
    print("Successfully updated scratch/defects_full_data.py to 59 defects!")
