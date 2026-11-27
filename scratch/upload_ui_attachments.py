# -*- coding: utf-8 -*-
import os
import json
import requests

with open('scratch/confluence_config.json', 'r', encoding='utf-8') as f:
    cfg = json.load(f)

email = cfg['email']
api_token = cfg['api_token']
base_url = cfg['confluence_url'].rstrip('/')
page_id = "1572143107" # UI Defects Report Page
SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots"

auth = (email, api_token)
headers = {
    "X-Atlassian-Token": "nocheck"
}

attachments = [
    "01_dashboard.png",
    "02_company_dropdown_open.png",
    "03_switched_to_att11.png",
    "post_att11_click.png",
    "sidebar_expanded.png",
    "ui_config_landing.png",
    "ui_holiday_calendar_page.png",
    "ui_shifts_overview_tab.png",
    "ui_scheduler_overview_tab.png",
    "ui_attendance_log_summary.png",
    "ui_attendance_log_payroll_tab.png",
    "ui_payroll_pending.png",
    "ui_payroll_upcoming.png",
    "ui_payroll_completed.png",
    "expected_attendance_testing_flow.png",
    "expected_fixed_schedule_grid.png",
    "expected_holiday_calendar_dropdown.png"
]

print(f"Uploading {len(attachments)} attachments to Confluence Page ID: {page_id}...")

for filename in attachments:
    file_path = os.path.join(SCREENSHOT_DIR, filename)
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        continue

    url = f"{base_url}/rest/api/content/{page_id}/child/attachment"

    # Check if attachment already exists
    r_check = requests.get(f"{url}?filename={filename}", auth=auth, headers={"Accept": "application/json"})
    existing = r_check.json().get("results", [])

    with open(file_path, "rb") as f_data:
        files = {
            "file": (filename, f_data, "image/png")
        }
        if existing:
            att_id = existing[0]["id"]
            up_url = f"{url}/{att_id}/data"
            r = requests.post(up_url, auth=auth, headers=headers, files=files)
            print(f"[UPDATED] {filename} (Status: {r.status_code})")
        else:
            r = requests.post(url, auth=auth, headers=headers, files=files)
            print(f"[CREATED] {filename} (Status: {r.status_code})")

print("All screenshots uploaded to Confluence successfully!")
