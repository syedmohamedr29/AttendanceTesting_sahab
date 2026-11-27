# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-68",
    "date": "20-Nov-2026",
    "sev": "P3 - MEDIUM",
    "color": "Blue",
    "module": "Configuration / Holidays — Location Filter Dropdown Component ('Location' vs 'All Locations')",
    "title": "Location Filter Dropdown Placeholder / Default Label Mislabeled as 'All Locations' Instead of Figma V2 Specification 'Location'",
    "desc": "On the Configuration > Holidays landing page (List of Holiday Plans), administrators configure and view location-specific holiday plans. In the approved Figma V2 design specification ('2 Holidays Creation (Location)' — Node 9135-104238), the location filter dropdown component above the table card is labeled and placeholder-texted concisely as 'Location' with a standard dropdown chevron. In the live implementation on sp.dev.zoolwork.com, the dropdown is mislabeled as 'All Locations'. While 'All Locations' represents the default filter scope, displaying it as the default control label deviates from the approved design system naming convention, creates inconsistency with other single-select filter components, and clutters the interface.",
    "actual_result": "1. In Configuration > Holidays ('List of Holiday Plans'), the filter dropdown displays default label 'All Locations'.\n2. Discrepancy against Figma V2 where the component is explicitly specified with label/placeholder 'Location'.",
    "act_img": "annotated_actual_vs_expected_location_dropdown_label.png",
    "act_label": "Actual Live UI: Location Dropdown Mislabeled 'All Locations'",
    "expected_result": "1. The dropdown component default label / placeholder must strictly match Figma V2 design specification: 'Location'.\n2. In Arabic locale, the placeholder must translate to 'الموقع' ('Location') rather than 'جميع المواقع' ('All Locations').",
    "exp_img": "annotated_actual_vs_expected_location_dropdown_label.png",
    "exp_label": "Figma V2 Specification: Node 9135-104238 - Location Filter Dropdown Specified as 'Location'",
    "extra_act_img": None,
    "extra_exp_label": None
}

def run():
    content = open("scratch/defects_full_data.py", "r", encoding="utf-8").read()
    start_idx = content.find("DEFECTS_DATA = ") + len("DEFECTS_DATA = ")
    end_idx = content.rfind("if __name__")
    json_str = content[start_idx:end_idx].strip()
    defects = json.loads(json_str)

    # Check if already present
    existing_ids = [d["id"] for d in defects]
    if "UI-DEFECT-68" in existing_ids:
        print("UI-DEFECT-68 already present. Updating...")
        idx = existing_ids.index("UI-DEFECT-68")
        defects[idx] = NEW_DEFECT
    else:
        # Insert before V2-DEFECT-01
        v2_idx = len(defects)
        for i, d in enumerate(defects):
            if d["id"].startswith("V2-"):
                v2_idx = i
                break
        defects.insert(v2_idx, NEW_DEFECT)
        print(f"Inserted UI-DEFECT-68 at index {v2_idx}")

    # Re-sort to guarantee order
    def sort_key(d):
        did = d["id"]
        if did.startswith("CRITICAL-"):
            return (1, int(did.split("-")[1]))
        elif did.startswith("UI-DEFECT-"):
            return (2, int(did.split("-")[2]))
        elif did.startswith("V2-DEFECT-"):
            return (3, int(did.split("-")[2]))
        return (4, did)

    sorted_defects = sorted(defects, key=sort_key)

    out_lines = [
        "# -*- coding: utf-8 -*-",
        '"""',
        "MASTER CONSOLIDATED DEFECTS DATABASE - 68 DEFECTS",
        "Includes CRITICAL-01..03, UI-DEFECT-06..68, V2-DEFECT-01..05",
        '"""',
        "",
        "null = None",
        "true = True",
        "false = False",
        "",
        f"DEFECTS_DATA = {json.dumps(sorted_defects, indent=4, ensure_ascii=False)}",
        "",
        'if __name__ == "__main__":',
        "    print(f'Loaded {len(DEFECTS_DATA)} complete defect records.')",
    ]
    with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))
    print(f"Successfully updated scratch/defects_full_data.py to {len(sorted_defects)} defects!")

if __name__ == "__main__":
    run()
