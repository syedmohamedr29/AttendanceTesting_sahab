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

evidence_file = 'defect_evidence/evidence_74_holiday_overlap_1707_blocked.png'
fname = os.path.basename(evidence_file)

# 1. Upload attachment
print(f"Uploading {fname} to Confluence page {page_id}...")
att_url = f"{base_url}/rest/api/content/{page_id}/child/attachment"
headers = {"X-Atlassian-Token": "nocheck"}

with open(evidence_file, 'rb') as f:
    files = {'file': (fname, f, 'image/png')}
    r_att = requests.post(att_url, auth=auth, headers=headers, files=files)
    print(f"Attachment upload status: {r_att.status_code}")
    if r_att.status_code not in (200, 201):
        print("Response:", r_att.text[:200])

# 2. Fetch current page
r_page = requests.get(f"{base_url}/rest/api/content/{page_id}?expand=body.storage,version", auth=auth)
page_data = r_page.json()
cur_version = page_data['version']['number']
storage_html = page_data['body']['storage']['value']
title = page_data['title']

print(f"Current Confluence Page Version: {cur_version}")

soup = BeautifulSoup(storage_html, 'html.parser')

# Update Info Macro count if present
info_macro = soup.find('ac:structured-macro', {'ac:name': 'info'})
if info_macro:
    p_sum = info_macro.find('p', string=lambda t: t and 'Defect Verification & Re-Test Execution Summary' in t)
    if p_sum:
        p_sum.string = "Defect Verification & Re-Test Execution Summary (Updated 20-Nov-2026 — 102 Unique Defect Rows Active):"
    ul = info_macro.find('ul')
    if ul:
        li_new = soup.new_tag('li')
        li_new_content = """<strong>Part 3U: Live QA Audit on Company Holiday Calendar Overlapping Rule (20-Nov Suite):</strong> 1 New Architectural Defect Logged (<code>DEFECT-20261120-01</code> — <strong>Row 102</strong>). <strong>0 Fixed | 1 NOT FIXED</strong> (Confirmed rigid date collision guard <code>Cit.Attendance:1707</code> blocks legitimate co-occurring holidays of different statutory/reporting types on the same calendar date)."""
        li_new.append(BeautifulSoup(li_new_content, 'html.parser'))
        ul.append(li_new)
        print("Appended Part 3U note to Info Macro.")

# 3. Build Row 102 HTML
row_102_html = f"""<tr>
<td><p><strong>102</strong></p><p><small>DEFECT-20261120-01</small></p></td>
<td><p><strong>Part 3U / Holiday Calendar Multi-Category Date Collision</strong></p></td>
<td><p>API / Domain Business Rule Inflexibility</p></td>
<td><p><strong>Domain Rule Inflexibility — Cit.Attendance:1707 Blocks Co-Occurring Holidays of Different Types on Same Date:</strong> In <code>POST /api/companies/{{companyId}}/holidaylist</code> and <code>PATCH /holidaylist/{{id}}</code>, attempting to record multiple co-occurring holidays of different statutory/reporting categories (e.g. Public Holiday and Religious Holiday, or National Day and Founding Day) on the same calendar date is unconditionally rejected with HTTP 400 <code>Cit.Attendance:1707 Holidays cannot share a start date or overlap. Change the dates so they do not clash</code>. In enterprise HR/attendance, distinct holiday categories legitimately coincide on identical dates. The backend domain engine should permit different holiday types on the same date and resolve the date union during shift evaluation rather than blocking calendar creation.</p></td>
<td><ac:image ac:align="center" ac:custom-width="true" ac:layout="center" ac:width="190"><ri:attachment ri:filename="{fname}" /></ac:image></td>
<td><p><strong>Endpoint:</strong> <code>POST /api/companies/{{companyId}}/holidaylist</code></p><p><strong>Error Code:</strong> <code>Cit.Attendance:1707</code></p><p><strong>Observed:</strong> <code>{{"code":"Cit.Attendance:1707","data":{{"duplicateStartDate":"2026-11-01","reason":"duplicate-startDate"}}}}</code></p><p><strong>Expected:</strong> Permit multi-type co-occurrence; compute date union during daily shift calculation.</p></td>
<td><p><strong>P1</strong></p></td>
<td><p><strong>Not Fixed</strong></p></td>
<td><p>Logged 2026-11-20 (Senior QA Live Audit): Still Not Fixed. Critical domain inflexibility. Legitimate concurrent holiday categories (e.g. National + Religious) cannot be configured on the same date.</p></td>
<td><p><strong>Failed – Not Fixed</strong></p></td>
</tr>"""

table = soup.find('table')
tbody = table.find('tbody') if table.find('tbody') else table
tbody.append(BeautifulSoup(row_102_html, 'html.parser'))
print("Appended Row 102 to table.")

# 4. Save and PUT update
new_storage = str(soup)

payload = {
    "id": str(page_id),
    "type": "page",
    "title": title,
    "space": {"key": "Testing"},
    "version": {
        "number": cur_version + 1,
        "message": "Add Row 102 (DEFECT-20261120-01): Cit.Attendance:1707 blocks co-occurring holidays of different types on same date"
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
    print(f"Successfully updated Confluence Master page to Version {cur_version + 1} with Row 102!")
else:
    print(f"Failed to update page: {r_put.text[:400]}")
