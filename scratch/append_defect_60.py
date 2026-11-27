# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-60",
    "date": "20-Nov-2026",
    "sev": "P1 - CRITICAL",
    "color": "Red",
    "module": "Company Calendar / Holiday List - Edit Holiday Modal (Form Architecture & Testing Blocker)",
    "title": "CRITICAL BLOCKER IN UI: Edit Holiday Modal Completely Omits English Name Input Field, Breaking Holiday Contract and Blocking Edit Flow Testing against Figma V2",
    "desc": "CRITICAL QA BLOCKER (UNABLE TO TEST EDIT FLOW): When clicking 'Edit' from the row kebab menu on any holiday entry, the 'Edit Holiday' modal renders in a broken, incomplete state: the primary English Holiday Name text input field is completely omitted and missing from the DOM next to the sun icon. Only the secondary Arabic name input (tagged with 'Arabic' prefix) is rendered. Because English Holiday Name is a mandatory domain attribute in the API contract, attempting to save modifications either sends null/empty English name (failing validation) or corrupts the record. Furthermore, users and QA engineers are completely blocked from viewing, reviewing, or editing existing English holiday names. Additionally, the modal exhibits visual discrepancies against Figma V2 (Node 9135-104238): the Holiday Type dropdown renders verbose 'Public Holiday' instead of Figma 'Public', and Date inputs use text format with embedded calendar icons instead of clean DD / MM / YYYY inputs.",
    "actual_result": "1. CRITICAL BLOCKER IN UI: QA and end-users are completely unable to test or execute the Edit Holiday workflow.\n2. In the 'Edit Holiday' modal, the English Holiday Name input field is completely missing next to the sun icon, leaving an awkward blank gap.\n3. Only the Arabic name input ('الإسم') is rendered with an 'Arabic' tag.\n4. English holiday name cannot be viewed, edited, or updated.\n5. Dropdown displays 'Public Holiday' instead of Figma V2 'Public'.\n6. Date pickers display text strings with redundant inner calendar icons instead of Figma V2 DD / MM / YYYY layout.",
    "act_img": "annotated_actual_vs_expected_edit_holiday_modal.png",
    "act_label": "Live Edit Modal: English Name Field Completely Omitted vs Figma V2 Dual Fields",
    "expected_result": "1. Edit Holiday modal must provide dual name input fields matching Figma V2 specification (Node 9135-104238):\n   - Row 1: English Holiday Name input field (e.g. 'Founding Day') bound to 'holidayName.en'.\n   - Row 2: Arabic Holiday Name input with 'Arabic' tag (e.g. 'الإسكان') bound to 'holidayName.ar'.\n2. Holiday Type dropdown must display concise values per Figma V2 ('Public', 'National', 'Religious').\n3. Date inputs must follow Figma V2 format: DD / MM / YYYY with clean borders and external calendar icon.\n4. Saving changes must transmit updated English and Arabic names with HTTP 200/204 success, fully unblocking the Edit flow.",
    "exp_img": "annotated_actual_vs_expected_edit_holiday_modal.png",
    "exp_label": "Figma V2 Specification: Dual English & Arabic Name Inputs in Edit Holiday Modal"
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
        "Total Active Tracked Defects: 60 Issues (Strict Alphanumeric Order)",
        '"""',
        "",
        f"DEFECTS_DATA = {json.dumps(merged, indent=4, ensure_ascii=False)}",
        "",
        'if __name__ == "__main__":',
        "    print(f'Loaded {len(DEFECTS_DATA)} complete defect records.')",
    ]
    with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))
    print("Successfully updated scratch/defects_full_data.py to 60 defects!")
