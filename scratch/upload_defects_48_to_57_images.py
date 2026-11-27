# -*- coding: utf-8 -*-
import os
import json
import requests

with open("scratch/confluence_config.json", "r", encoding="utf-8") as f:
    cfg = json.load(f)

email = cfg["email"]
token = cfg.get("api_token", cfg.get("token"))
base_url = cfg["confluence_url"].rstrip("/")
auth = (email, token)
headers = {"X-Atlassian-Token": "nocheck"}
PAGE_ID = "1572143107"

images_to_upload = [
    "annotated_actual_add_holiday_missing_arabic_name.png",
    "annotated_actual_add_holiday_submit_enabled_unfilled.png",
    "annotated_actual_past_year_misleading_empty_state_copy.png",
    "annotated_actual_vs_expected_holiday_remove_icon.png",
    "annotated_actual_vs_expected_holiday_name_label.png",
    "annotated_actual_vs_expected_type_dropdown_placeholder.png",
    "annotated_actual_holiday_modal_arabic_unlocalized_dates.png",
    "annotated_actual_holiday_modal_end_date_not_prepopulated.png",
    "annotated_actual_vs_expected_holiday_toast.png",
    "annotated_actual_holiday_table_arabic_unlocalized_date_header.png"
]

folder = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated"
url = f"{base_url}/rest/api/content/{PAGE_ID}/child/attachment"

for fname in images_to_upload:
    fpath = os.path.join(folder, fname)
    if not os.path.exists(fpath):
        print(f"[ERROR] Local file not found: {fpath}")
        continue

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

print("\nAll 10 images processed for upload to Confluence Page ID:", PAGE_ID)

