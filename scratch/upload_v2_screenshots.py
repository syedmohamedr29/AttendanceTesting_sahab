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
SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots"

auth = (email, api_token)
headers = {"X-Atlassian-Token": "nocheck"}

v2_files = [
    "v2_01_templates_tab_en.png",
    "v2_03_schedules_tab_en.png",
    "v2_04_scheduler_boards_en.png",
    "v2_05_holidays_en.png",
    "v2_company_wt_detail_en.png",
    "v2_company_wt_detail_ar.png",
    "v2_create_regular_wt_modal_ar.png"
]

print(f"Uploading {len(v2_files)} v2 screenshots to Confluence Page ID {PAGE_ID}...")
for fname in v2_files:
    fpath = os.path.join(SCREENSHOT_DIR, fname)
    if not os.path.exists(fpath):
        print(f"File not found: {fpath}")
        continue

    url = f"{base_url}/rest/api/content/{PAGE_ID}/child/attachment"
    r_check = requests.get(f"{url}?filename={fname}", auth=auth, headers={"Accept": "application/json"})
    existing = r_check.json().get("results", [])

    with open(fpath, "rb") as fd:
        files = {"file": (fname, fd, "image/png")}
        if existing:
            att_id = existing[0]["id"]
            r = requests.post(f"{url}/{att_id}/data", auth=auth, headers=headers, files=files)
            print(f"[UPDATED] {fname} (Status: {r.status_code})")
        else:
            r = requests.post(url, auth=auth, headers=headers, files=files)
            print(f"[CREATED] {fname} (Status: {r.status_code})")

print("All v2 screenshots uploaded successfully!")
