# -*- coding: utf-8 -*-
import os
import json
import requests
from PIL import Image, ImageDraw, ImageFont

SRC_ACT = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003692865_bf583856.png"
SRC_EXP = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003718665_9ac074d1.png"

DST_ACT = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_work_schedule_day_order.png"
DST_EXP = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_expected_work_schedule_day_order.png"

# Save actual
img_act = Image.open(SRC_ACT)
img_act.save(DST_ACT)
print("Saved annotated_actual_work_schedule_day_order.png")

# Save expected with annotation
img_exp = Image.open(SRC_EXP)
draw_exp = ImageDraw.Draw(img_exp)
# In 1024x724: draw green rectangle around the first row (Sun)
# Sun is around x: 45 to 200, y: 175 to 270
draw_exp.rectangle([45, 175, 960, 275], outline="#00C853", width=3)
img_exp.save(DST_EXP)
print("Saved annotated_expected_work_schedule_day_order.png")

# Upload both to Confluence page 1572143107
with open("scratch/confluence_config.json", "r", encoding="utf-8") as f:
    cfg = json.load(f)

email = cfg["email"]
token = cfg.get("api_token", cfg.get("token"))
base_url = cfg["confluence_url"].rstrip("/")
auth = (email, token)
headers = {"X-Atlassian-Token": "nocheck"}
PAGE_ID = "1572143107"

for fpath, fname in [(DST_ACT, "annotated_actual_work_schedule_day_order.png"), (DST_EXP, "annotated_expected_work_schedule_day_order.png")]:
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
