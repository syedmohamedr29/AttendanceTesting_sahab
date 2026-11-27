# -*- coding: utf-8 -*-
import json
import requests
import re

with open("scratch/confluence_config.json", "r", encoding="utf-8") as f:
    cfg = json.load(f)

email = cfg["email"]
token = cfg.get("api_token", cfg.get("token"))
base_url = cfg["confluence_url"].rstrip("/")
auth = (email, token)
PAGE_ID = "1572143107"

# 1. Get attachments
url_att = f"{base_url}/rest/api/content/{PAGE_ID}/child/attachment?limit=200"
r_att = requests.get(url_att, auth=auth)
att_data = r_att.json()
att_files = set(a["title"] for a in att_data.get("results", []))
print(f"Total attachments on Confluence Page {PAGE_ID}: {len(att_files)}")

# 2. Get page content
url_page = f"{base_url}/rest/api/content/{PAGE_ID}?expand=body.storage,version"
r_page = requests.get(url_page, auth=auth)
page_data = r_page.json()
version = page_data["version"]["number"]
body = page_data["body"]["storage"]["value"]
print(f"Page Version: {version}")

# Find all ri:filename
filenames = re.findall(r'ri:filename="([^"]+)"', body)
print(f"Total image references in body: {len(filenames)} (Unique: {len(set(filenames))})")

missing = [f for f in set(filenames) if f not in att_files]
if missing:
    print(f"[ERROR] Missing attachments ({len(missing)}): {missing}")
else:
    print("[SUCCESS] All image references in body match existing attachments on Confluence (0 missing)!")

# Verify defect IDs order
defect_headings = re.findall(r'<h3>(UI-DEFECT-\d+|CRIT-DEFECT-\d+|V2-DEFECT-\d+):', body)
print(f"Total detailed defect sections in body: {len(defect_headings)}")

is_sorted = defect_headings == sorted(defect_headings)
print(f"Defect sections sorted ascending: {is_sorted}")
if not is_sorted:
    print("Found disorder:", defect_headings)
