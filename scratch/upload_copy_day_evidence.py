# -*- coding: utf-8 -*-
import os
import json
import requests

DST_ACT = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_copy_first_day_and_toggle_flicker.png"
DST_EXP = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_expected_copy_first_day_and_static_toggle.png"

with open("scratch/confluence_config.json", "r", encoding="utf-8") as f:
    cfg = json.load(f)

email = cfg["email"]
token = cfg.get("api_token", cfg.get("token"))
base_url = cfg["confluence_url"].rstrip("/")
auth = (email, token)
headers = {"X-Atlassian-Token": "nocheck"}
PAGE_ID = "1572143107"

for fpath, fname in [
    (DST_ACT, "annotated_actual_copy_first_day_and_toggle_flicker.png"),
    (DST_EXP, "annotated_expected_copy_first_day_and_static_toggle.png")
]:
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
