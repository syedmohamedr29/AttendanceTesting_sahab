# -*- coding: utf-8 -*-
import sys
sys.path.append("d:/Code/Attendance Testing/scratch")
from confluence_client import ConfluenceClient

client = ConfluenceClient()
PAGE_ID = "1572143107"

url = f"{client.base_url}/rest/api/content/{PAGE_ID}/child/attachment?limit=100"
while url:
    res = client.session.get(url)
    data = res.json()
    for att in data.get("results", []):
        title = att["title"]
        file_size = att.get("extensions", {}).get("fileSize", 0)
        media_type = att.get("metadata", {}).get("mediaType", "")
        if "landing" in title.lower() or "toast" in title.lower() or "payload" in title.lower():
            print(f"Attachment: {title} | Size: {file_size} bytes | Type: {media_type}")
    if "next" in data.get("_links", {}):
        url = client.base_url + data["_links"]["next"]
    else:
        url = None
