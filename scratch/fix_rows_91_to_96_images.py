# -*- coding: utf-8 -*-
import os
import json
import requests
from bs4 import BeautifulSoup

CONFIG_FILE = 'scratch/confluence_config.json'

with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
    cfg = json.load(f)

auth = (cfg['email'], cfg['api_token'])
base_url = cfg['confluence_url']
page_id = cfg['page_id'] # 1567653890

files_to_upload = [
    'defect_evidence/evidence_21_holiday_calendar_invalid_holidaytypeid_payload.jpg',
    'defect_evidence/evidence_22_holiday_calendar_invalid_holidaytypeid_compass.jpg'
]

# 1. Upload the attachments
att_url = f"{base_url}/rest/api/content/{page_id}/child/attachment"
headers = {"X-Atlassian-Token": "nocheck"}

for file_path in files_to_upload:
    fname = os.path.basename(file_path)
    print(f"Uploading {fname} to Confluence page {page_id}...")
    with open(file_path, 'rb') as f:
        files = {'file': (fname, f, 'image/jpeg')}
        r = requests.post(att_url, auth=auth, headers=headers, files=files)
        print(f"  Upload response status: {r.status_code}")
        if r.status_code not in (200, 201):
            print(f"  Response: {r.text[:200]}")

# 2. Fetch the page storage XHTML
r_page = requests.get(f"{base_url}/rest/api/content/{page_id}?expand=body.storage,version", auth=auth)
page_data = r_page.json()
cur_version = page_data['version']['number']
storage_html = page_data['body']['storage']['value']
title = page_data['title']

print(f"\nCurrent Confluence Page Version: {cur_version}")

soup = BeautifulSoup(storage_html, 'html.parser')
table = soup.find('table')
rows = table.find_all('tr')

print(f"Total rows in table: {len(rows)}")

# Map rows 91 to 96 to their proper image filenames
img_mapping = {
    91: "evidence_22_holiday_calendar_invalid_holidaytypeid_compass.jpg",
    92: "evidence_21_holiday_calendar_invalid_holidaytypeid_payload.jpg",
    93: "evidence_21_holiday_calendar_invalid_holidaytypeid_payload.jpg",
    94: "evidence_21_holiday_calendar_invalid_holidaytypeid_payload.jpg",
    95: "evidence_22_holiday_calendar_invalid_holidaytypeid_compass.jpg",
    96: "evidence_21_holiday_calendar_invalid_holidaytypeid_payload.jpg"
}

updated_count = 0
for idx, target_img in img_mapping.items():
    if idx < len(rows):
        r = rows[idx]
        img_tag = r.find('ri:attachment')
        if img_tag:
            old_fn = img_tag.get('ri:filename', '')
            print(f"Row {idx}: replacing '{old_fn}' -> '{target_img}'")
            img_tag['ri:filename'] = target_img
            # remove ri:version-at-save if present to ensure latest version is rendered
            if 'ri:version-at-save' in img_tag.attrs:
                del img_tag['ri:version-at-save']
            updated_count += 1
        else:
            print(f"Row {idx}: No ri:attachment found!")

print(f"Total rows updated in memory: {updated_count}")

# 3. Update Confluence page
new_storage = str(soup)

payload = {
    "id": str(page_id),
    "type": "page",
    "title": title,
    "space": {"key": "Testing"},
    "version": {
        "number": cur_version + 1,
        "message": "Fix broken image attachments for Rows 91-96 (evidence_21 and evidence_22)"
    },
    "body": {
        "storage": {
            "value": new_storage,
            "representation": "storage"
        }
    }
}

r_put = requests.put(f"{base_url}/rest/api/content/{page_id}", auth=auth, json=payload)
print(f"Update response status: {r_put.status_code}")
if r_put.status_code == 200:
    print(f"Successfully updated Confluence page to Version {cur_version + 1}!")
else:
    print(f"Failed to update page: {r_put.text[:400]}")
