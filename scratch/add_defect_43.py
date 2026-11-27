# -*- coding: utf-8 -*-
import sys
import json

sys.path.append("d:/Code/Attendance Testing/scratch")
from defects_full_data import DEFECTS_DATA

DEFECTS_DATA = [d for d in DEFECTS_DATA if d["id"] != "UI-DEFECT-43"]

defect_43 = {
    "id": "UI-DEFECT-43",
    "date": "19-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Company Calendar / Work Schedule (Routing, Navigation Shell & Version History)",
    "title": "Angular SPA Routing Flaw: Stacking Duplicate Page Headers & Duplicate System Version Topbars ('V1.73') on Version History Navigation (Disappears upon F5 Refresh)",
    "desc": "When navigating to the Version History screen (/organization/company-schedule/work-schedule/version-history) from the template card's three-dots action menu ('⋮' -> 'Version History'), an Angular router outlet lifecycle flaw prevents the parent Calendar view shell from unmounting. As a result, the parent 'Calendar' header (with '← Back', 'Calendar' title, subtitle, and tabs) remains permanently stuck in the DOM, while the child 'Version History' page (with breadcrumb 'Calendar / Version History', title 'Version History', and table) is rendered directly underneath. This produces double vertically stacked page titles and duplicate system topbars ('V1.73', bell icon, globe icon, avatar) on the same screen. Crucially, this defect occurs strictly during client-side SPA router navigation; performing a hard browser refresh (F5) directly on the URL correctly loads a single clean header, proving an underlying router hierarchy and component teardown failure.",
    "actual_result": "1. Stuck Parent Header: Navigating from the Calendar view card menu leaves the parent 'Calendar' header and tabs stuck at the top of the viewport.\n2. Double Stacked Page Titles: Both 'Calendar' (Parent) and 'Version History' (Child) titles render concurrently in the same view.\n3. Duplicate System Topbars: System version indicator 'V1.73', notification bell, language switcher globe, and user profile avatar render twice in vertical succession.\n4. SPA Routing Inconsistency: Defect occurs on first-time client-side router navigation, but disappears after hard page reload (F5), confirming a router outlet teardown failure in Angular.",
    "act_img": "annotated_actual_version_history_duplicate_stacked_headers.png",
    "act_label": "Actual Routing Defect (Duplicate Stacked Headers & Duplicate 'V1.73' Topbars on Navigation)",
    "expected_result": "1. Clean Component Teardown: Navigating to '/version-history' must cleanly unmount and destroy the parent Calendar header and tab container.\n2. Single Header Shell: Version History must render as a standalone view with only its own breadcrumb and H1 title ('Version History').\n3. Single Root Topbar: Only one system version indicator ('V1.73') and utility header bar must render at the root application layout.\n4. Consistent Viewport State: Viewport state must be identical whether arrived at via in-app router navigation or direct URL hard refresh.",
    "exp_img": "annotated_expected_version_history_clean_single_header.png",
    "exp_label": "Expected Figma V2 Specification (Clean Single Header Shell & Seamless Route Transition)"
}

DEFECTS_DATA.append(defect_43)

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
