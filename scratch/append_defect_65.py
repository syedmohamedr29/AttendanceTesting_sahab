# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-65",
    "date": "20-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Company Calendar / Holiday List — Annual Rollover & Empty State Component ('Copy Previous Year')",
    "title": "Complete Omission of 'Copy Previous Year' Workflow in Holiday List: Empty State Missing Action Button, Confirmation Dialog Omitted, and Rollover Logic Unimplemented",
    "desc": "Per the approved Figma V2 specification ('1 Holidays Creation (Company)' — Node 9135-104238: 'Copy Previous Year'), when an administrator views an empty calendar year (e.g. 2027) or resets a calendar year, the empty state must provide two primary onboarding pathways: 1) A secondary action button '[Copy from Previous Year]' (or 'Copy from last year') alongside 2) The primary '[+ Add Holidays]' button, accompanied by clear guidance text: 'Add holidays manually or copy from last year. This is a one-time setup.' When clicked, the application must display a confirmation dialog ('Copy Holidays from Previous Year: This will copy all holidays from the previous year to the selected year. You can remove and modify them before publishing.') with 'Cancel' and 'Copy Holidays' actions. Confirming loads the 'Add Holidays - [Year]' creation modal pre-populated with the previous calendar year's holidays (e.g. Founding Day, Saudi Flag Day, Eid al-Fitr, National Day), allowing effortless annual holiday rollover. In the live implementation on sp.dev.zoolwork.com, this entire workflow is completely omitted from development: the empty state renders only a single '+ Add Holidays' button with generic text 'Add holidays for the selected year.', the copy button is absent, the confirmation modal is missing, and administrators are forced to re-enter all recurring annual national and religious holidays manually.",
    "actual_result": "1. Live empty state card renders only one single button: '+ Add Holidays'.\n2. 'Copy from Previous Year' secondary action button is completely absent from the UI.\n3. Empty state subtitle is generic: 'Add holidays for the selected year.' instead of Figma V2 copy: 'Add holidays manually or copy from last year. This is a one-time setup.'\n4. 'Copy Holidays from Previous Year' confirmation modal is not implemented.\n5. No automated data-mapping exists to carry forward recurring holidays into subsequent years (e.g. 2027), forcing tedious, error-prone manual re-entry.",
    "act_img": "annotated_actual_vs_expected_copy_previous_year.png",
    "act_label": "Actual Live UI: Missing 'Copy from Previous Year' Action Button & Rollover Workflow",
    "expected_result": "1. Empty state card must feature two distinct CTA buttons: secondary '[Copy from Previous Year]' and primary '[+ Add Holidays]'.\n2. Subtitle copy must match Figma V2: 'Add holidays manually or copy from last year. This is a one-time setup.'\n3. Clicking 'Copy from Previous Year' must launch the Figma V2 confirmation dialog: 'Copy Holidays from Previous Year / This will copy all holidays from the previous year to the selected year. You can remove and modify them before publishing.'\n4. Confirming must open 'Add Holidays - [Year]' modal with prior year holidays pre-populated into the rows, allowing immediate verification, date adjustment, and submission.",
    "exp_img": "annotated_actual_vs_expected_copy_previous_year.png",
    "exp_label": "Figma V2 Specification: Node 9135-104238 - Copy Previous Year Workflow (Empty State, Dialog, Pre-Populated Grid)",
    "extra_act_img": None,
    "extra_exp_label": None
}

def run():
    # Read current content safely with json
    content = open("scratch/defects_full_data.py", "r", encoding="utf-8").read()
    # Extract the JSON array
    start_idx = content.find("DEFECTS_DATA = ") + len("DEFECTS_DATA = ")
    end_idx = content.rfind("if __name__")
    json_str = content[start_idx:end_idx].strip()
    defects = json.loads(json_str)

    # Check if already present
    existing_ids = [d["id"] for d in defects]
    if "UI-DEFECT-65" in existing_ids:
        print("UI-DEFECT-65 already present. Updating...")
        idx = existing_ids.index("UI-DEFECT-65")
        defects[idx] = NEW_DEFECT
    else:
        # Insert before V2-DEFECT-01
        v2_idx = len(defects)
        for i, d in enumerate(defects):
            if d["id"].startswith("V2-"):
                v2_idx = i
                break
        defects.insert(v2_idx, NEW_DEFECT)
        print(f"Inserted UI-DEFECT-65 at index {v2_idx}")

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
        "MASTER CONSOLIDATED DEFECTS DATABASE - 65 DEFECTS",
        "Includes CRITICAL-01..03, UI-DEFECT-06..65, V2-DEFECT-01..05",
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
