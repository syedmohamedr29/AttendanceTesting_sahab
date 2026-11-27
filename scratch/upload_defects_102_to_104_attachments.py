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
    "annotated_overtime_ledger_duplicate_active.png",
    "annotated_overtime_unlocalized_arabic.png",
    "annotated_overtime_buffer_validation.png"
]

url = f"{base_url}/rest/api/content/{PAGE_ID}/child/attachment"

for fname in files_to_upload:
    fpath = os.path.join(r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated", fname)
    if not os.path.exists(fpath):
        print(f"[ERROR] File not found: {fpath}")
        continue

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

print("All attachments uploaded successfully!")
