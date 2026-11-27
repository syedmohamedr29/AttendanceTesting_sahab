# -*- coding: utf-8 -*-
import sys
import json

sys.path.append("d:/Code/Attendance Testing/scratch")
from defects_full_data import DEFECTS_DATA

DEFECTS_DATA = [d for d in DEFECTS_DATA if d["id"] != "UI-DEFECT-40"]

defect_40 = {
    "id": "UI-DEFECT-40",
    "date": "19-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Company Calendar / Work Schedule (View Page Architecture & Layout)",
    "title": "Calendar & Work Schedule View Page Comprehensive Layout, Header & Shift Card Design Inconsistencies against Figma V2",
    "desc": "A detailed design and layout audit of the Calendar / Work Schedule landing view (sp.dev.zoolwork.com/organization/company-schedule/work-schedule) against the approved Figma V2 design ('Calendar' view) reveals widespread visual and structural inconsistencies: (1) Missing Page Header shell: lacks the '← Back' breadcrumb link, the prominent H1 'Calendar' title, and the explanatory subtitle ('Calendar information provides details about the company's working schedule, holiday list, and yearly calendar.'); (2) Missing Shift Type Badge: the green rounded badge '[icon] Split Shift' is completely absent beside template titles; (3) Miscalculated Working Days: header pill displays '6 working days a week' for a 5-day schedule; (4) Missing Action Menu: the three-dots kebab menu ('⋮') on the card header is missing; (5) Shift Timing Typography Breakdown: split shift intervals are broken into 3 cramped, stacked lines ('09:00-13:00 ·' / '17:00-21:00' / '8h') instead of Figma's clean single-line format ('08:00–12:00 · 12:01–16:00' with en-dash and middle dot) + duration on line 2; (6) Cell Border Clutter: active cells use heavy, high-contrast blue borders (#2563EB) rather than Figma's neutral border (#CBD5E1); and (7) Off-Day Symmetry Failure: 'Off' days are rendered as flat, borderless text instead of uniform rounded rectangular container cards matching the dimensions of shift cells.",
    "actual_result": "1. Page Header Missing: The page directly starts with tab headers ('Work Schedule | Holiday List | Yearly Calendar'), omitting the '← Back' link, 'Calendar' title, and explanatory subtitle.\n2. Shift Type Badge Omitted: Shift cards omit the green rounded pill badge '[icon] Split Shift' specified in Figma.\n3. Working Days Count Miscalculated: The badge displays '6 working days a week' even though only 5 days (Sun-Thu 8h/day = 40h/wk) are working days and Fri/Sat are Off.\n4. Card Action Kebab Menu Missing: The three-dots menu ('⋮') is completely absent from the top-right of the card header.\n5. Timing Typography Cramping: Split shift timings are stacked across 3 lines per cell, causing vertical bloating and clutter across the 5-week schedule matrix.\n6. Cell Border Visual Weight: Active shift cells are outlined with dark blue borders (#2563EB), violating the neutral grey border (#CBD5E1) design.\n7. Off Cells Lack Containers: 'Off' day cells are unbordered, flat text, breaking grid symmetry with active shift cells.",
    "act_img": "annotated_actual_view_page_design_mismatch.png",
    "act_label": "Actual View Page (Missing Header, 3-Line Timings, Wrong Days Count, Missing Badges & Menu)",
    "expected_result": "1. Complete Page Header: Render '← Back' navigation link, large title 'Calendar', and description 'Calendar information provides details about the company's working schedule, holiday list, and yearly calendar.' above tab headers.\n2. Shift Type Badge: Prominently render the green rounded pill badge '[icon] Split Shift' next to template title.\n3. Accurate Working Days Badge: Dynamically calculate and display '5 working days a week' for 5 active days.\n4. Action Kebab Menu: Render '⋮' menu button on the top-right of the card header for Edit, Duplicate, and Delete actions.\n5. Clean Timing Typography: Render split shift intervals horizontally on a single line ('08:00–12:00 · 12:01–16:00') using en-dash and middle dot, followed by duration on line 2 ('7h 59m').\n6. Neutral Borders & Subtle Styling: Shift cells styled with subtle 1px #CBD5E1 borders.\n7. Containerized Off Cells: Render 'Off' days in full-size rounded container cards matching the shape and dimensions of shift cells.",
    "exp_img": "annotated_expected_view_page_figma_v2.png",
    "exp_label": "Expected Figma V2 View Page (Header Shell, Single-Line Timings, '5 working days', Badges & Menu)"
}

DEFECTS_DATA.append(defect_40)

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
