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
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_split_disabled_submit.png", "annotated_actual_split_disabled_submit.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_empty_calendar_copy.png", "annotated_actual_empty_calendar_copy.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_expected_empty_calendar_copy.png", "annotated_expected_empty_calendar_copy.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_fixed_prepopulated_edit.png", "annotated_actual_fixed_prepopulated_edit.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_att12_templates_live.png", "annotated_actual_att12_templates_live.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_fixed_ready.png", "att12_fixed_ready.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_fixed_submitted.png", "att12_fixed_submitted.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_flexi_ready.png", "att12_flexi_ready.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_split_ready.png", "att12_split_ready.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_templates_tab_live.png", "att12_templates_tab_live.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_fixed_edit_screen.png", "att12_fixed_edit_screen.png"),
    (r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_company_ws_filled.png", "att12_company_ws_filled.png")
]

print(f"Uploading {len(uploads)} screenshots to Confluence page {PAGE_ID}...", flush=True)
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
