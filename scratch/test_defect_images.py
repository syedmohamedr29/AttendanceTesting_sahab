# -*- coding: utf-8 -*-
import sys
import os
import re
sys.path.append("d:/Code/Attendance Testing/scratch")
from collect_all_defects import defect_html, defect_md
from confluence_client import ConfluenceClient

client = ConfluenceClient()
PAGE_ID = "1572143107"

# 1. Fetch all attachments
attachments = []
url = f"{client.base_url}/rest/api/content/{PAGE_ID}/child/attachment?limit=100"
while url:
    res = client.session.get(url)
    data = res.json()
    for att in data.get("results", []):
        attachments.append(att["title"])
    if "next" in data.get("_links", {}):
        url = client.base_url + data["_links"]["next"]
    else:
        url = None

print(f"Total Confluence attachments: {len(attachments)}")

# 2. Check each collected defect
for k in sorted(defect_html.keys()):
    sec = defect_html[k]["sec"]
    imgs = re.findall(r'ri:filename="([^"]+)"|img_tag\("([^"]+)"\)', sec)
    img_names = [i[0] or i[1] for i in imgs]
    missing = [i for i in img_names if i not in attachments]
    print(f"{k}: {len(img_names)} images -> {img_names} | Missing on Confluence: {missing}")
