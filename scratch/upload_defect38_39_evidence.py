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

files_to_upload = [
    "annotated_actual_arabic_somethingwentwrong_unlocalized.png",
    "annotated_expected_arabic_localized_error_toast.png",
    "annotated_actual_split_card_wrong_days_and_missing_badge.png",
    "annotated_expected_split_card_correct_badge_and_menu.png"
]

for fname in files_to_upload:
    fpath = os.path.join(r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated", fname)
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
