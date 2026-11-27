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

images = [
    "annotated_actual_vs_expected_overtime_policy.png",
    "annotated_actual_vs_expected_grace_period_policy.png",
    "annotated_actual_vs_expected_break_policy.png",
    "annotated_actual_vs_expected_policy_silent_validation.png",
    "annotated_actual_vs_expected_policy_table_cta.png"
]

for fname in images:
    fpath = os.path.join(r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated", fname)
    if not os.path.exists(fpath):
        print(f"[MISSING] File not found: {fpath}")
        continue

    url = f"{base_url}/rest/api/content/{PAGE_ID}/child/attachment"
    r_check = requests.get(f"{url}?filename={fname}", auth=auth, headers={"Accept": "application/json"})
    existing = r_check.json().get("results", [])

    with open(fpath, "rb") as fd:
        files = {"file": (fname, fd, "image/png")}
        if existing:
            att_id = existing[0]["id"]
            r = requests.post(f"{url}/{att_id}/data", auth=auth, headers=headers, files=files)
            print(f"[UPDATED] {fname} -> Attachment ID: {att_id} (Status: {r.status_code})")
        else:
            r = requests.post(url, auth=auth, headers=headers, files=files)
            print(f"[CREATED] {fname} (Status: {r.status_code})")
