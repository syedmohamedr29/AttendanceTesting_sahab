# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-70",
    "date": "20-Nov-2026",
    "sev": "P3 - MEDIUM",
    "color": "Blue",
    "module": "Configuration / Holidays — Location Holiday Plan Details ('Customise Location Holidays' Confirmation Dialog)",
    "title": "'Customise Location Holidays' Confirmation Dialog Formatting & Spelling Inconsistency: Missing Paragraph Break and CTA Button Spelling Clash ('Customize' vs 'Customise')",
    "desc": "On the Location Holiday Plan Details page, clicking 'Customise' on an inherited location plan displays the 'Customise Location Holidays' confirmation dialog. In the approved Figma V2 design specification ('2 Holidays Creation (Location)' — Node 9135-104238), the dialog body copy is formatted into two distinct, separated paragraphs: 1) 'This will make this location independent from the company holiday calendar.' followed by a paragraph line break, and 2) 'Future company updates will not automatically apply here.' Furthermore, both the dialog title and the primary CTA button consistently use British spelling: 'Customise'. In the live implementation on sp.dev.zoolwork.com: 1) The body text is collapsed into a single continuous, unbroken 3-line block without the paragraph break, and 2) The primary CTA button is labeled with American spelling 'Customize' (with a 'z'), directly contradicting the modal title 'Customise Location Holidays' (with an 's') and Figma V2.",
    "actual_result": "1. Dialog body text runs together in one single unbroken paragraph without the required line/paragraph break before 'Future company updates...'.\n2. Primary action button is labeled 'Customize' (American spelling with 'z'), conflicting with the modal title 'Customise Location Holidays' (with 's') and Figma V2.\n3. Dialog displays an info icon '(i)' instead of the warning/alert icon '(!)' specified in Figma V2.",
    "act_img": "annotated_actual_vs_expected_customise_dialog_formatting.png",
    "act_label": "Actual Live UI: Unbroken Body Text Block & 'Customize' Button Spelling Clash",
    "expected_result": "1. Dialog body copy must be formatted into two distinct paragraphs with vertical line separation: Paragraph 1 ('This will make this location independent from the company holiday calendar.') and Paragraph 2 ('Future company updates will not automatically apply here.').\n2. Primary CTA button must be spelled 'Customise' with an 's' to match the modal title and Figma V2 design specification.\n3. Modal icon should display the warning notice circle '(!)' per Figma V2.",
    "exp_img": "annotated_actual_vs_expected_customise_dialog_formatting.png",
    "exp_label": "Figma V2 Specification: Node 9135-104238 - Two Distinct Paragraphs & Consistent 'Customise' Spelling",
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
    if "UI-DEFECT-70" in existing_ids:
        print("UI-DEFECT-70 already present. Updating...")
        idx = existing_ids.index("UI-DEFECT-70")
        defects[idx] = NEW_DEFECT
    else:
        # Insert before V2-DEFECT-01
        v2_idx = len(defects)
        for i, d in enumerate(defects):
            if d["id"].startswith("V2-"):
                v2_idx = i
                break
        defects.insert(v2_idx, NEW_DEFECT)
        print(f"Inserted UI-DEFECT-70 at index {v2_idx}")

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
        "MASTER CONSOLIDATED DEFECTS DATABASE - 70 DEFECTS",
        "Includes CRITICAL-01..03, UI-DEFECT-06..70, V2-DEFECT-01..05",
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
