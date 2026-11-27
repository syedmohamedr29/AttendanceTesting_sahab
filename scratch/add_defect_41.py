# -*- coding: utf-8 -*-
import sys
import json

sys.path.append("d:/Code/Attendance Testing/scratch")
from defects_full_data import DEFECTS_DATA

DEFECTS_DATA = [d for d in DEFECTS_DATA if d["id"] != "UI-DEFECT-41"]

defect_41 = {
    "id": "UI-DEFECT-41",
    "date": "19-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Work Schedule Templates · Edit Shift Mode (/attendance/ShiftsRotation/templates/edit/...)",
    "title": "Edit Shift UI & Form Field Labels Inconsistencies against Figma V2 ('EditShift' Title, 'Name/Code' Labels, Missing Code Immutability Notice & Missing Copy/Preview Actions)",
    "desc": "Exploratory testing and design verification of the Edit Shift page against the approved Figma V2 design reveals multiple severe label, typography, and functional component omissions: (1) Page Header Typo: Header renders 'EditShift' with missing whitespace between words instead of 'Edit Shift'; (2) Incorrect Form Field Labels: Field headers display generic 'Name' and 'Code' instead of Figma's enterprise labels 'Work Template Name' and 'Work Template Code'; (3) Missing Immutability Helper Notice: Under the disabled/immutable code input, Figma specifies the helper notice 'The code cannot be changed after the work template is created.', which is completely missing in the live UI; (4) Missing Header Actions: 'Work Schedule · Fixed' card omits the 'Copy first day to all working days' link and 'Preview' button; (5) Shift Type Card Icons & Subtitles: Flexible displays sun icon + 'Set required hours per day or per week' (Figma: refresh loop icon + 'Employee start at any time, ensuring that required hours are met'), and Split Shift displays '<>' code icon + 'Two or more work intervals separated by breaks' (Figma: split arrows + 'Two shifts in a day with long break in between'); (6) Dropdown Clutter: Live day rows clutter recurrence dropdowns with redundant calendar icons inside 'Every Week'.",
    "actual_result": "1. Page Title Concatenation: Page title renders 'EditShift' without a space between 'Edit' and 'Shift'.\n2. Field Labels Incorrect: Displays abbreviated 'Name' and 'Code' instead of Figma's 'Work Template Name' and 'Work Template Code'.\n3. Missing Code Immutability Warning: No explanatory helper text under the disabled code input ('The code cannot be changed after the work template is created.').\n4. Missing Schedule Actions: 'Copy first day to all working days' link and 'Preview' button are absent from the Work Schedule card header.\n5. Shift Type Icons & Copy Mismatch: Flexible displays sun icon [sun] with outdated copy, and Split Shift displays code icon [<>] with outdated copy.\n6. Dropdown Visual Clutter: Every Week recurrence selector displays redundant internal calendar icon.",
    "act_img": "annotated_actual_edit_shift_ui_and_labels_mismatch.png",
    "act_label": "Actual Edit Shift UI ('EditShift' Title, 'Name/Code' Labels, Missing Helper Text & Actions)",
    "expected_result": "1. Proper Page Title: Render 'Edit Shift' with standard whitespace separation and 'V1.73' version badge.\n2. Standard Field Labels: Render 'Work Template Name' and 'Work Template Code' as specified in Figma V2.\n3. Immutability Helper Text: Render 'The code cannot be changed after the work template is created.' under Work Template Code.\n4. Work Schedule Header Actions: Include 'Copy first day to all working days' blue action link and 'Preview' button.\n5. Accurate Shift Type Cards: Flexible displays refresh loop icon with 'Employee start at any time...', Split Shift displays split arrows with 'Two shifts in a day...'.\n6. Clean Day Rows: Recurrence dropdown renders clean text 'Every Week' with chevron, without redundant calendar icons.",
    "exp_img": "annotated_expected_edit_shift_figma_v2.png",
    "exp_label": "Expected Figma V2 Edit Shift Specification (Proper Labels, Helper Text, Actions & Icons)"
}

DEFECTS_DATA.append(defect_41)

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
