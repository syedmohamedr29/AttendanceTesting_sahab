# -*- coding: utf-8 -*-
import os
import json
import requests
from PIL import Image

SRC_ACT = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003759462_f66c9c9a.png"
SRC_EXP = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003781960_4b6bc7a2.png"

DST_ACT = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_form_field_labels.png"
DST_EXP = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_expected_form_field_labels.png"

# Save actual
Image.open(SRC_ACT).save(DST_ACT)
print("Saved annotated_actual_form_field_labels.png")

# Save expected
Image.open(SRC_EXP).save(DST_EXP)
print("Saved annotated_expected_form_field_labels.png")

# Upload both to Confluence page 1572143107
with open("scratch/confluence_config.json", "r", encoding="utf-8") as f:
    cfg = json.load(f)

email = cfg["email"]
token = cfg.get("api_token", cfg.get("token"))
base_url = cfg["confluence_url"].rstrip("/")
auth = (email, token)
headers = {"X-Atlassian-Token": "nocheck"}
PAGE_ID = "1572143107"

for fpath, fname in [(DST_ACT, "annotated_actual_form_field_labels.png"), (DST_EXP, "annotated_expected_form_field_labels.png")]:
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
