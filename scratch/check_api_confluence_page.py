# -*- coding: utf-8 -*-
import json
import re
import sys
sys.path.append("scratch")
from confluence_client import ConfluenceClient

PAGE_ID = "1567653890"

client = ConfluenceClient()
page = client.get_page(PAGE_ID)
print("Page Title:", page["title"])
print("Version:", page["version"]["number"])
print("Space:", page["space"]["key"])

body = page["body"]["storage"]["value"]
print("Storage body length:", len(body))

# Save the storage format to scratch for full analysis
with open("scratch/api_issues_page_storage.html", "w", encoding="utf-8") as f:
    f.write(body)

# Fetch all attachments of this page
url = f"{client.base_url}/rest/api/content/{PAGE_ID}/child/attachment?limit=200"
r = client.session.get(url)
att_data = r.json()
attachments = att_data.get("results", [])
print(f"\nTotal attachments on page: {len(attachments)}")
att_filenames = set()
for att in attachments:
    fname = att["title"]
    att_filenames.add(fname)
    fsize = att.get("extensions", {}).get("fileSize", "unknown")
    print(f"  Attachment: {fname} (Size: {fsize})")

# Check all image tags in storage body
img_refs = re.findall(r'<ri:attachment ri:filename="([^"]+)"', body)
print(f"\nTotal image references in storage body: {len(img_refs)}")
unique_img_refs = list(dict.fromkeys(img_refs))
print(f"Unique image references in body: {len(unique_img_refs)}")

# Check for any missing attachments referenced in body
missing = [f for f in unique_img_refs if f not in att_filenames]
print(f"\nMissing attachments (referenced in body but NOT attached): {len(missing)}")
for m in missing:
    print(f"  MISSING: {m}")

# Check for unused attachments
unused = [f for f in att_filenames if f not in set(unique_img_refs)]
print(f"\nUnused attachments (attached but NOT referenced in body): {len(unused)}")
for u in unused:
    print(f"  UNUSED: {u}")

# Check standard <img> tags
img_srcs = re.findall(r'<img [^>]*src="([^"]+)"', body)
print(f"\nStandard <img> tags: {len(img_srcs)}")
for s in img_srcs:
    print(f"  src: {s[:100]}")
