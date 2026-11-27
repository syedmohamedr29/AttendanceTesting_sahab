# -*- coding: utf-8 -*-
import os
import json
import requests

with open('scratch/confluence_config.json', 'r', encoding='utf-8') as f:
    cfg = json.load(f)

email = cfg['email']
api_token = cfg['api_token']
base_url = cfg['confluence_url'].rstrip('/')
PAGE_ID = "1572143107"

auth = (email, api_token)
headers = {"X-Atlassian-Token": "nocheck"}

uploads = [
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_mislabeled_button.png", "annotated_actual_mislabeled_button.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_expected_figma_action.png", "annotated_expected_figma_action.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_company_switch_crash.png", "annotated_actual_company_switch_crash.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_missing_policy_linkage.png", "annotated_actual_missing_policy_linkage.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_expected_policy_linkage.png", "annotated_expected_policy_linkage.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_arabic_ltr_sidebar.png", "annotated_actual_arabic_ltr_sidebar.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_00_dashboard.png", "att12_00_dashboard.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_01_company_ws.png", "att12_01_company_ws.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_02_regular_templates.png", "att12_02_regular_templates.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_02_regular_work_plans.png", "att12_02_regular_work_plans.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_03_scheduler_boards.png", "att12_03_scheduler_boards.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_04_holidays.png", "att12_04_holidays.png")
]

print(f"Uploading {len(uploads)} screenshots to Confluence...", flush=True)
for fpath, fname in uploads:
    if not os.path.exists(fpath):
        print(f"File not found: {fpath}", flush=True)
        continue

    url = f"{base_url}/rest/api/content/{PAGE_ID}/child/attachment"
    r_check = requests.get(f"{url}?filename={fname}", auth=auth, headers={"Accept": "application/json"})
    existing = r_check.json().get("results", [])

    with open(fpath, "rb") as fd:
        files = {"file": (fname, fd, "image/png")}
        if existing:
            att_id = existing[0]["id"]
            r = requests.post(f"{url}/{att_id}/data", auth=auth, headers=headers, files=files)
            print(f"[UPDATED] {fname} (Status: {r.status_code})", flush=True)
        else:
            r = requests.post(url, auth=auth, headers=headers, files=files)
            print(f"[CREATED] {fname} (Status: {r.status_code})", flush=True)

print("All screenshots uploaded successfully!", flush=True)
