# -*- coding: utf-8 -*-
import os
import json
import requests

with open('scratch/confluence_config.json', 'r', encoding='utf-8') as f:
    cfg = json.load(f)

email = cfg['email']
api_token = cfg['api_token']
base_url = cfg['confluence_url'].rstrip('/')
PAGE_ID = "1572143107"
fname = "annotated_actual_company_switch_crash.png"
fpath = os.path.join(r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated", fname)

auth = (email, api_token)
headers = {"X-Atlassian-Token": "nocheck"}

url = f"{base_url}/rest/api/content/{PAGE_ID}/child/attachment"
r_check = requests.get(f"{url}?filename={fname}", auth=auth, headers={"Accept": "application/json"})
existing = r_check.json().get("results", [])

with open(fpath, "rb") as fd:
    files = {"file": (fname, fd, "image/png")}
    if existing:
        att_id = existing[0]["id"]
        r = requests.post(f"{url}/{att_id}/data", auth=auth, headers=headers, files=files)
        print(f"[UPDATED] {fname} on Confluence! Status: {r.status_code}")
    else:
        r = requests.post(url, auth=auth, headers=headers, files=files)
        print(f"[CREATED] {fname} on Confluence! Status: {r.status_code}")
