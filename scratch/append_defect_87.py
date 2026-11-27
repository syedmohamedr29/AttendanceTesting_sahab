# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_defect = {
    "id": "UI-DEFECT-87",
    "date": "24-Nov-2026",
    "sev": "P1 - CRITICAL",
    "color": "Red",
    "module": "Attendance Policy — Global (Policy Deletion Confirmation Modal Dead Click / Frontend Blocker)",
    "title": "Critical Testing Blocker: 'Delete' Button in Delete Policy Confirmation Modal is Completely Unresponsive (Dead Click), Failing to Dispatch API Call and Blocking Policy Deletion",
    "desc": "When attempting to delete an Attendance Policy (e.g. 'Policy 1' or 'Break policy') from the policy list table at sp.dev.zoolwork.com/attendance/Configuration/policy, the user opens the three-dot menu, clicks 'Delete', and is presented with the 'Delete Policy' confirmation dialog ('Are you sure you want to delete Policy 1 ?'). However, clicking the primary 'Delete' confirmation button results in a completely dead click: 1. Zero Network Traffic: The frontend event handler fails to dispatch any HTTP request (DELETE, PATCH, or POST) to the backend API; DevTools Network panel remains completely static (frozen at 4/9 requests with zero pending/dispatched calls). 2. UI Lock / No Feedback: The modal neither enters a loading state, nor dismisses, nor displays any validation or error toast feedback. 3. Critical Workflow Blocker: Administrators and QA engineers are completely blocked from deleting, cleaning up, or testing the deletion lifecycle of any Attendance Policy across Break, Overtime, and Grace Period modules.",
    "actual_result": "1. Clicking 'Delete' in the confirmation modal is completely unresponsive (dead click).\n2. No HTTP API request (DELETE / PATCH / POST) is dispatched to the backend (Network panel shows 0 new requests).\n3. Modal remains frozen open with zero user feedback, blocking policy deletion.",
    "expected_result": "1. Clicking 'Delete' must immediately trigger the policy deletion API endpoint with a visible button loading spinner.\n2. Upon successful deletion, the modal must dismiss, the table must refresh to remove the deleted policy row, and a green success toast ('Break Deleted Successfully' / 'Policy deleted successfully') must be displayed.\n3. If an API error occurs (e.g. Cit.Attendance:1505), inline error toast or banner must inform the user.",
    "act_img": "annotated_delete_button_dead_click_blocker.png",
    "act_label": "Actual Portal: 'Delete' Confirmation Button Dead Click, Zero API Requests Dispatched (Network Panel 4/9)",
    "exp_img": "annotated_delete_button_dead_click_blocker.png",
    "exp_label": "Expected Behavior: Dispatches Deletion API Call, Shows Loading Spinner, Dismisses Modal, and Displays Feedback",
    "extra_act_img": None,
    "extra_exp_label": None
}

if "UI-DEFECT-87" in content:
    print("UI-DEFECT-87 is already in defects_full_data.py!")
else:
    formatted = "    {\n"
    formatted += f'        "id": "{new_defect["id"]}",\n'
    formatted += f'        "date": "{new_defect["date"]}",\n'
    formatted += f'        "sev": "{new_defect["sev"]}",\n'
    formatted += f'        "color": "{new_defect["color"]}",\n'
    formatted += f'        "module": "{new_defect["module"]}",\n'
    formatted += f'        "title": "{new_defect["title"]}",\n'
    formatted += f'        "desc": {json.dumps(new_defect["desc"])},\n'
    formatted += f'        "actual_result": {json.dumps(new_defect["actual_result"])},\n'
    formatted += f'        "act_img": "{new_defect["act_img"]}",\n'
    formatted += f'        "act_label": "{new_defect["act_label"]}",\n'
    formatted += f'        "expected_result": {json.dumps(new_defect["expected_result"])},\n'
    formatted += f'        "exp_img": "{new_defect["exp_img"]}",\n'
    formatted += f'        "exp_label": "{new_defect["exp_label"]}",\n'
    formatted += '        "extra_act_img": null,\n'
    formatted += '        "extra_exp_label": null\n'
    formatted += '    },\n'

    search_str = '    {\n        "id": "V2-DEFECT-01",'
    if search_str in content:
        new_content = content.replace(search_str, formatted + search_str)
        with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
            f.write(new_content)
        print("Successfully inserted UI-DEFECT-87 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 insertion anchor!")
