# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-67",
    "date": "20-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Company Calendar / Holiday List — Add Holidays Modal ('Remove Holiday' Row Deletion Flow)",
    "title": "Complete Omission of 'Remove Holiday' Confirmation Dialog and Success Toast Feedback in Creation Modal: Rows Deleted Silently Without User Protection or Feedback",
    "desc": "Per the approved Figma V2 specification ('1 Holidays Creation (Company)' — Node 9135-104238: 'Remove Holiday'), removing a holiday row in the 'Add Holidays' modal is a guarded multi-step interaction designed to prevent accidental data loss. When an administrator clicks the remove icon ('⊖') on any holiday row (e.g. Founding Day, Eid al-Fitr), the UI must display a dedicated confirmation modal titled 'Remove' featuring a warning icon, explicit question copy 'Are you sure you want to remove this holiday?', and two actions: 'Cancel' (secondary) and 'Remove' (primary destructive orange/red). Upon user confirmation, the selected row must be removed from the modal table, and a green success toast notification ('Removed Successfully / Holidays removed successfully') must be displayed in the upper right. In the live portal on sp.dev.zoolwork.com, this entire guarded removal workflow is completely omitted: clicking the remove icon immediately deletes the row in memory with zero confirmation, no warning dialog appears, no success toast is triggered, and accidental clicks permanently wipe out user row input with no undo capability.",
    "actual_result": "1. Clicking the '-' remove icon on any row in the Add Holidays modal deletes the row immediately without prompting for confirmation.\n2. Dedicated confirmation modal ('Remove / Are you sure you want to remove this holiday?') is completely missing from development.\n3. No feedback toast notification ('Removed Successfully / Holidays removed successfully') appears after row deletion.\n4. Accidental clicks permanently destroy populated row inputs with no recovery mechanism.",
    "act_img": "annotated_actual_vs_expected_remove_holiday_flow.png",
    "act_label": "Actual Live UI: Row Removal Executed Silently Without Confirmation Dialog or Toast Feedback",
    "expected_result": "1. Clicking the '-' remove icon must launch the Figma V2 confirmation dialog: 'Remove / Are you sure you want to remove this holiday?' with [Cancel] and destructive [Remove] buttons.\n2. Upon confirming removal, the target row must be removed from the table while keeping the modal open.\n3. A green success toast notification must display: 'Removed Successfully / Holidays removed successfully'.",
    "exp_img": "annotated_actual_vs_expected_remove_holiday_flow.png",
    "exp_label": "Figma V2 Specification: Node 9135-104238 - 'Remove Holiday' Confirmation Modal & Success Toast Flow",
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
    if "UI-DEFECT-67" in existing_ids:
        print("UI-DEFECT-67 already present. Updating...")
        idx = existing_ids.index("UI-DEFECT-67")
        defects[idx] = NEW_DEFECT
    else:
        # Insert before V2-DEFECT-01
        v2_idx = len(defects)
        for i, d in enumerate(defects):
            if d["id"].startswith("V2-"):
                v2_idx = i
                break
        defects.insert(v2_idx, NEW_DEFECT)
        print(f"Inserted UI-DEFECT-67 at index {v2_idx}")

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
        "MASTER CONSOLIDATED DEFECTS DATABASE - 67 DEFECTS",
        "Includes CRITICAL-01..03, UI-DEFECT-06..67, V2-DEFECT-01..05",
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
