# -*- coding: utf-8 -*-
import os
import json
import requests
from PIL import Image, ImageDraw, ImageFont

SRC_ACT = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003473089_dcb50f8e.png"
SRC_EXP = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003490741_716c333f.png"

DST_ACT = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_section_vertical_gap.png"
DST_EXP = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_expected_section_vertical_gap.png"

# Save actual
img_act = Image.open(SRC_ACT)
img_act.save(DST_ACT)
print("Saved annotated_actual_section_vertical_gap.png")

# Save expected with annotation
img_exp = Image.open(SRC_EXP)
draw_exp = ImageDraw.Draw(img_exp)
# Draw green box around the compact gap between Name/Code and Shift Type
# In 1024x597: Name input bottom is at y ~235, Shift Type is at y ~260
draw_exp.rectangle([90, 230, 680, 265], outline="#00C853", width=3)
img_exp.save(DST_EXP)
print("Saved annotated_expected_section_vertical_gap.png")

# Upload both to Confluence page 1572143107
with open("scratch/confluence_config.json", "r", encoding="utf-8") as f:
    cfg = json.load(f)

email = cfg["email"]
token = cfg.get("api_token", cfg.get("token"))
base_url = cfg["confluence_url"].rstrip("/")
auth = (email, token)
headers = {"X-Atlassian-Token": "nocheck"}
PAGE_ID = "1572143107"

for fpath, fname in [(DST_ACT, "annotated_actual_section_vertical_gap.png"), (DST_EXP, "annotated_expected_section_vertical_gap.png")]:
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
