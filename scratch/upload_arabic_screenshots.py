# -*- coding: utf-8 -*-
import os
import json
import requests
from confluence_client import ConfluenceClient

SPACE_KEY = "Testing"
PAGE_ID = "1572143107"
SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots"

def upload_arabic_screenshots():
    print("=== Uploading Arabic Screenshots to Confluence ===", flush=True)
    with open('scratch/confluence_config.json', 'r', encoding='utf-8') as f:
        cfg = json.load(f)

    auth = (cfg['email'], cfg['api_token'])
    base_url = cfg['confluence_url'].rstrip('/')
    headers = {"X-Atlassian-Token": "nocheck"}

    arabic_files = [
        "arabic_01_login_screen.png",
        "arabic_02_dashboard.png",
        "arabic_03_attendance_menu.png",
        "arabic_04_configuration.png",
        "arabic_05_holidays.png",
        "arabic_06_shifts.png",
        "arabic_07_scheduler.png"
    ]

    for fname in arabic_files:
        fpath = os.path.join(SCREENSHOT_DIR, fname)
        if not os.path.exists(fpath):
            print(f"Skipping missing: {fname}")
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

    print("Arabic screenshots uploaded successfully!", flush=True)

if __name__ == "__main__":
    upload_arabic_screenshots()
