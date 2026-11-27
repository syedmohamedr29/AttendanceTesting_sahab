# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-71",
    "date": "20-Nov-2026",
    "sev": "P1 - CRITICAL",
    "color": "Red",
    "module": "Configuration / Holidays — Location Customized Holiday Plan ('Add Holidays' Modal Submission Blocker)",
    "title": "CRITICAL TESTING BLOCKER: Inability to Add Holidays to Customized Location Calendar ('Submit' Button Unresponsive / Fails to Process Submission)",
    "desc": "On the Location Holiday Plan Details page (sp.dev.zoolwork.com/attendance/Configuration/holidays/{calendarId}) for a customized location plan ('Customized by Location'), administrators attempt to add location-specific holidays via the '+ Add Holiday' modal. In the live portal, clicking the 'Submit' button produces no action: the button is completely unresponsive or fails silently without triggering the PATCH command to /api/companies/{companyId}/holidaylist/{id}/{year}?locationId=... or displaying any user feedback. Furthermore, if fields are unfilled or partially filled, the button remains styled in an active/enabled blue state with zero inline validation messages (no red text, no invalid input styling). This issue is a critical functional blocker: QA and HR administrators are completely blocked from adding holidays to customized location schedules, preventing verification of the location holiday creation, edit, and deletion flows against the Figma V2 specification ('2 Holidays Creation (Location)').",
    "actual_result": "1. CRITICAL BLOCKER: Clicking the 'Submit' button in the 'Add Holidays - 2026' modal on a customized location plan does not execute submission; the button is unresponsive.\n2. No network request is dispatched or unhandled failure occurs, leaving the modal stuck open.\n3. Silent validation failure: When fields are unfilled/invalid, the button remains visually enabled without displaying inline field errors or guidance.\n4. QA testing for Location Holiday creation, edit, and publication workflows is completely blocked.",
    "act_img": "annotated_actual_vs_expected_location_submit_blocker.png",
    "act_label": "Actual Live UI: 'Submit' Button Dead / Unresponsive in Location Add Holidays Modal",
    "expected_result": "1. Clicking 'Submit' on a valid form must dispatch the PATCH command to update the location holiday calendar and successfully persist the new holiday.\n2. Upon successful submission, the modal must close and display a green success toast: 'Added Successfully / Holidays added successfully' per Figma V2.\n3. If any required field is empty, the button must either be disabled or clicking it must immediately highlight required fields with red validation messages ('Holiday Name is required', 'Please select a Holiday Type').\n4. Fully unblock testing of location holiday workflows.",
    "exp_img": "annotated_actual_vs_expected_location_submit_blocker.png",
    "exp_label": "Figma V2 Specification: Node 9135-104238 - Add Holiday Flow with Success Toast",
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
    if "UI-DEFECT-71" in existing_ids:
        print("UI-DEFECT-71 already present. Updating...")
        idx = existing_ids.index("UI-DEFECT-71")
        defects[idx] = NEW_DEFECT
    else:
        # Insert before V2-DEFECT-01
        v2_idx = len(defects)
        for i, d in enumerate(defects):
            if d["id"].startswith("V2-"):
                v2_idx = i
                break
        defects.insert(v2_idx, NEW_DEFECT)
        print(f"Inserted UI-DEFECT-71 at index {v2_idx}")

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
        "MASTER CONSOLIDATED DEFECTS DATABASE - 71 DEFECTS",
        "Includes CRITICAL-01..03, UI-DEFECT-06..71, V2-DEFECT-01..05",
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
