# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-69",
    "date": "20-Nov-2026",
    "sev": "P3 - MEDIUM",
    "color": "Blue",
    "module": "Configuration / Holidays — Location Holiday Plan Details ('Inherited from Company' Status Tag / Pill Component)",
    "title": "'Inherited from Company' Tag / Badge Styling Discrepancy: Boxy Rectangle (border-radius: 4px) Instead of Figma V2 Rounded Capsule Pill (border-radius: 9999px)",
    "desc": "On the Location Holiday Plan Details page (and the List of Holiday Plans table), location-specific holiday plans that inherit from the company master schedule display an 'Inherited from Company' status tag next to the location name header (e.g. 'Holidays — Attendance 12 HQ'). In the approved Figma V2 design specification ('2 Holidays Creation (Location)' — Node 9135-104238), this status tag is explicitly designed as a fully rounded capsule pill: 'border-radius: 9999px' (or '50rem') producing smooth semi-circular end caps, framed by a distinct thin 1px blue outline border ('#4C9AFF' / '#0747A6') with symmetrical horizontal padding ('padding: 2px 10px'). In the live implementation on sp.dev.zoolwork.com, the tag renders as a standard boxy Bootstrap-style badge with 'border-radius: 4px' (flat vertical side edges), a faint background fill, cramped padding, and no crisp outline stroke, breaking design system fidelity.",
    "actual_result": "1. The 'Inherited from Company' tag renders with boxy rounded corners (border-radius: 4px) and flat vertical edges.\n2. Faint background fill with negligible or absent border stroke.\n3. Cramped padding violating design system status pill token.",
    "act_img": "annotated_actual_vs_expected_inherited_tag_style.png",
    "act_label": "Actual Live UI: Boxy Rounded Rectangle Tag (border-radius: 4px)",
    "expected_result": "1. Tag must be styled as a full capsule pill using 'border-radius: 9999px' (or '50rem') with completely circular end caps.\n2. Distinct 1px solid blue border stroke ('#4C9AFF' or '#0747A6') on transparent / faint blue background.\n3. Symmetrical horizontal padding ('2px 10px') and 11px medium typography.",
    "exp_img": "annotated_actual_vs_expected_inherited_tag_style.png",
    "exp_label": "Figma V2 Specification: Node 9135-104238 - Capsule Status Pill (border-radius: 9999px)",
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
    if "UI-DEFECT-69" in existing_ids:
        print("UI-DEFECT-69 already present. Updating...")
        idx = existing_ids.index("UI-DEFECT-69")
        defects[idx] = NEW_DEFECT
    else:
        # Insert before V2-DEFECT-01
        v2_idx = len(defects)
        for i, d in enumerate(defects):
            if d["id"].startswith("V2-"):
                v2_idx = i
                break
        defects.insert(v2_idx, NEW_DEFECT)
        print(f"Inserted UI-DEFECT-69 at index {v2_idx}")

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
        "MASTER CONSOLIDATED DEFECTS DATABASE - 69 DEFECTS",
        "Includes CRITICAL-01..03, UI-DEFECT-06..69, V2-DEFECT-01..05",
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
