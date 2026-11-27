# -*- coding: utf-8 -*-
import requests
import json

with open("scratch/token.json") as f:
    token_info = json.load(f)

token = token_info.get("access_token")
headers = {
    "Authorization": f"Bearer {token}",
    "__tenant": "Attendance",
    "Accept": "application/json"
}

cid_att12 = "3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc"
r = requests.get(f"https://attendance2.dev.zoolwork.com/api/companies/{cid_att12}/worktemplates?templateType=regular&state=active", headers=headers)
print("Regular Templates on Attendance 12:", r.status_code)
if r.status_code == 200:
    data = r.json()
    items = data.get("data", {}).get("items", []) or data.get("items", []) or (data if isinstance(data, list) else [])
    print(f"Total templates: {len(items)}")
    for it in items:
        name = it.get("templateName", {})
        print(f"ID: {it.get('id')} | ShortCode: {it.get('shortCode')} | Type: {it.get('templateType')} | Name: {name} | isDefault: {it.get('isDefault')} | LocId: {it.get('locationId')}")
