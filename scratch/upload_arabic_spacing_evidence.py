# -*- coding: utf-8 -*-
import os
import json
import requests
from PIL import Image

# 1. Save annotated images from user upload
img1_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795002717080_24cae18c.png"
img2_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795002735566_3162452d.png"

dst1 = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_arabic_name_spacing.png"
dst2 = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_expected_arabic_name_spacing.png"

if os.path.exists(img1_path):
    Image.open(img1_path).save(dst1)
    print("Saved annotated_actual_arabic_name_spacing.png")
if os.path.exists(img2_path):
    Image.open(img2_path).save(dst2)
    print("Saved annotated_expected_arabic_name_spacing.png")

# 2. Upload to Confluence
with open('scratch/confluence_config.json', 'r', encoding='utf-8') as f:
    cfg = json.load(f)

email = cfg['email']
api_token = cfg['api_token']
base_url = cfg['confluence_url'].rstrip('/')
PAGE_ID = "1572143107"
auth = (email, api_token)
headers = {"X-Atlassian-Token": "nocheck"}

for fpath, fname in [(dst1, "annotated_actual_arabic_name_spacing.png"), (dst2, "annotated_expected_arabic_name_spacing.png")]:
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
