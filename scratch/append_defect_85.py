# -*- coding: utf-8 -*-
import json

with open("scratch/defects_full_data.py", "r", encoding="utf-8") as f:
    content = f.read()

new_defect = {
    "id": "UI-DEFECT-85",
    "date": "24-Nov-2026",
    "sev": "P1 - CRITICAL",
    "color": "Red",
    "module": "Attendance Policy — API / Backend Ledger (Policy Mutation, State Deactivation & Deletion Blocker)",
    "title": "Backend Policy Mutation Fails to Deactivate Previous Ledger (isActive Remains True on Edit), Generating Duplicate Active Policies & Causing HTTP Error on Policy Removal",
    "desc": "A critical data integrity and backend ledger failure was identified during Attendance Policy edit and deletion operations at sp.dev.zoolwork.com/attendance/Configuration/policy: 1. Ledger Mutation Flaw: When an existing policy (e.g. 'Break policy') is updated/edited, the backend executes a 'CREATE' methodology instead of an in-place mutation or immutable ledger versioning with proper deactivation. 2. Missing Deactivation (isActive Remains True): The existing/historical policy ledger record is NOT set to 'isActive: false'; instead, both the old record (45 Mins duration) and the new record (90 Mins duration) remain flagged as 'isActive: true' under the identical tenant and policy name. 3. Duplicate Entities in GET Query: When GET /attpolicies?state=active is fetched, the query returns multiple conflicting active records for the same policy, causing duplicate rows in the UI table. 4. Policy Removal Blocker: When attempting to remove/delete or confirm deactivation of the policy, the backend encounters ambiguity or unhandled foreign key constraints and fails with an HTTP error (visible as red failed /break requests in DevTools Network tab), completely blocking QA and administrators from removing the policy.",
    "actual_result": "1. Backend fails to set 'isActive: false' on the previous policy ledger upon edit, leaving multiple ledger records active concurrently.\n2. GET /attpolicies?state=active returns duplicate records with identical names (e.g., two 'Break policy' records with 45 mins and 90 mins).\n3. Policy removal flow fails completely with HTTP error (red failed /break calls in DevTools Network tab), blocking policy deletion.",
    "expected_result": "1. On policy edit (PATCH/PUT), the backend must either update the entity in-place or, if using an append-only ledger pattern, atomically set the previous ledger record's 'isActive' flag to 'false'.\n2. GET /attpolicies?state=active must return strictly one active record per policy entity.\n3. Policy deletion/removal endpoint must execute cleanly without HTTP errors, successfully deactivating the target policy record.",
    "act_img": "annotated_api_policy_ledger_isactive_duplicate_bug.png",
    "act_label": "Actual Portal: Multiple Active Ledgers with isActive=true, Duplicate UI Rows, and HTTP Error on Removal",
    "exp_img": "annotated_api_policy_ledger_isactive_duplicate_bug.png",
    "exp_label": "Expected API Architecture: Single Active Ledger per Policy, Atomic Deactivation (isActive=false), and Clean Removal",
    "extra_act_img": None,
    "extra_exp_label": None
}

if "UI-DEFECT-85" in content:
    print("UI-DEFECT-85 is already in defects_full_data.py!")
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
        print("Successfully inserted UI-DEFECT-85 into defects_full_data.py!")
    else:
        print("Error: Could not locate V2-DEFECT-01 insertion anchor!")
