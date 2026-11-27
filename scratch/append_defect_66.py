# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECT = {
    "id": "UI-DEFECT-66",
    "date": "20-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Company Calendar / Holiday List — Row Action Kebab Menu & Tooltip Component ('Can\'t Edit & Delete Past days')",
    "title": "Missing Informative Tooltip on Disabled Three-Dot Action Menu for Past and Current Date Holidays ('Only future holidays can be edited or deleted.')",
    "desc": "Per the approved Figma V2 specification ('1 Holidays Creation (Company)' — Node 9135-104238: 'Can\'t Edit & Delete Past days'), holiday entries whose dates have passed or are active cannot be modified or deleted to safeguard roster and payroll integrity. When an administrator hovers over the disabled row action three-dot kebab menu ('⋮') for any past holiday (e.g. Founding Day - 22 Feb 2026) or active current-day holiday, the UI must display a contextual dark tooltip popover with pointer stating: 'Only future holidays can be edited or deleted.' In the live implementation on sp.dev.zoolwork.com, although the kebab button is rendered disabled (p-disabled), the tooltip directive is completely missing from development. Hovering over or interacting with the disabled three-dot icon yields no tooltip, info menu, title attribute, or guidance, leaving administrators confused about why the action menu cannot be clicked.",
    "actual_result": "1. Hovering over the disabled three-dot menu ('⋮') on past date holidays (e.g. '02 Nov 2026 - 05 Nov 2026') renders no tooltip or popover.\n2. No HTML title attribute or accessibility aria-description explains the disabled state.\n3. The UI provides zero feedback to users regarding business rules preventing past/current holiday edits or deletions.",
    "act_img": "annotated_actual_vs_expected_past_days_tooltip.png",
    "act_label": "Actual Live UI: Action Menu ('⋮') Disabled on Past Holidays Without Tooltip or User Guidance",
    "expected_result": "1. In accordance with Figma V2 ('Can\'t Edit & Delete Past days'), hovering over the disabled three-dot icon must trigger a dark tooltip popover: 'Only future holidays can be edited or deleted.'\n2. Tooltip must be styled per Figma design system: dark background (#172B4D / #091E42), rounded corners (4px/8px), white text (#FFFFFF), and an arrow pointer anchored to the kebab button.\n3. Tooltip must also display for screen readers (aria-describedby) and touch/keyboard focus.",
    "exp_img": "annotated_actual_vs_expected_past_days_tooltip.png",
    "exp_label": "Figma V2 Specification: Node 9135-104238 - 'Can\'t Edit & Delete Past days' Tooltip Popover",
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
    if "UI-DEFECT-66" in existing_ids:
        print("UI-DEFECT-66 already present. Updating...")
        idx = existing_ids.index("UI-DEFECT-66")
        defects[idx] = NEW_DEFECT
    else:
        # Insert before V2-DEFECT-01
        v2_idx = len(defects)
        for i, d in enumerate(defects):
            if d["id"].startswith("V2-"):
                v2_idx = i
                break
        defects.insert(v2_idx, NEW_DEFECT)
        print(f"Inserted UI-DEFECT-66 at index {v2_idx}")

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
        "MASTER CONSOLIDATED DEFECTS DATABASE - 66 DEFECTS",
        "Includes CRITICAL-01..03, UI-DEFECT-06..66, V2-DEFECT-01..05",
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
