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
SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots\v2_scheduler_policy"

auth = (email, api_token)
headers = {"X-Atlassian-Token": "nocheck"}

files_to_upload = [
    "01_company_ws_main.png",
    "02_shifts_rotation_overview.png",
    "02_regular_shift_template_tab.png",
    "02_regular_work_plan_tab.png",
    "03_scheduler_overview_tab.png",
    "03_scheduler_boards_grid.png",
    "04_configuration_landing.png",
    "04_holidays_page.png",
    "05_arabic_dashboard.png",
    "05_arabic_shifts_regular.png",
    "05_arabic_scheduler_boards.png"
]

print(f"Uploading {len(files_to_upload)} new design screenshots to Confluence Page ID {PAGE_ID}...", flush=True)
for fname in files_to_upload:
    fpath = os.path.join(SCREENSHOT_DIR, fname)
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

print("All new design screenshots uploaded successfully!", flush=True)
