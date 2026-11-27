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

files_to_upload = [
    "company_schedule_empty_state_actual_fe.png",
    "company_schedule_empty_state_expected_design.png"
]

print(f"Uploading {len(files_to_upload)} user bug screenshots to Confluence Page ID {PAGE_ID}...")
for fname in files_to_upload:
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

print("User bug screenshots uploaded successfully!")
