import re
import json

path = "scratch/defects_full_data.py"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# Load DEFECTS_DATA
match = re.search(r"DEFECTS_DATA\s*=\s*(\[.*?\])\s*(?:\n\n|\Z)", content, re.DOTALL)
if not match:
    print("[ERROR] DEFECTS_DATA array not found!")
    exit(1)

defects = json.loads(match.group(1))

updated = False
for d in defects:
    if d["id"] == "UI-DEFECT-89":
        d["title"] = "Grace Period Policy: Deviation Frequency Dropdown Prematurely Pre-Selected with 'Weekly' by Default Instead of Unselected Placeholder State ('Select ∨')"
        d["desc"] = "In the Create Grace Period Policy modal (sp.dev.zoolwork.com/attendance/Configuration/policy), the deviation frequency dropdown under 'When deviations are' ('times per') is prematurely pre-populated with 'Weekly' by default upon modal opening. In contrast, all peer dropdowns in the same form ('Late check-in', 'Early check-out', 'more than', 'Leave Type') correctly initialize with the unselected placeholder 'Select ∨'. Pre-selecting 'Weekly' bypasses deliberate administrator choice, creates inconsistency with peer form controls, and risks unintentional weekly deduction rules if the user intended monthly or alternate intervals. Per Figma V2 Node 500-53768, all deviation controls must open in an unselected placeholder state ('Select ∨')."
        d["actual_result"] = "1. In the 'When deviations are' section, the frequency interval dropdown ('times per') is hardcoded to 'Weekly' by default upon modal opening.\n2. All peer dropdowns in the same modal ('more than', 'Late check-in', 'Early check-out', 'Leave Type') correctly initialize to unselected placeholder 'Select ∨'.\n3. Pre-selecting 'Weekly' bypasses explicit user selection and risks accidental submission of weekly deduction policies without active user intent."
        d["expected_result"] = "1. Per Figma V2 'V2_Scheduler & Policy' (Node 500-53768), the frequency dropdown must initialize in an unselected placeholder state ('Select ∨'), exactly matching peer dropdowns in the form.\n2. The user must be required to actively select their desired frequency interval ('Weekly', 'Monthly', etc.) prior to policy creation."
        d["act_img"] = "annotated_grace_period_weekly_dropdown_default.png"
        d["act_label"] = "Actual Portal: 'Weekly' Prematurely Pre-Selected by Default vs 'Select ∨' on Peer Dropdowns"
        d["exp_img"] = "figma_grace_period_policy_drawer.png"
        d["exp_label"] = "Figma V2 Spec: Clean Unselected Placeholder State ('Select ∨') for All Deviation Controls"
        updated = True
        break

if not updated:
    print("[ERROR] UI-DEFECT-89 not found!")
    exit(1)

new_array_json = json.dumps(defects, indent=2, ensure_ascii=False)
new_content = content[:match.start(1)] + new_array_json + content[match.end(1):]

with open(path, "w", encoding="utf-8") as f:
    f.write(new_content)

print("[SUCCESS] UI-DEFECT-89 updated in defects_full_data.py!")
