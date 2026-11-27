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
for host in ["https://gw8.dev.zoolwork.com", "https://attendance2.dev.zoolwork.com"]:
    for q in ["", "?templateType=regular&state=active", "?state=active", "?isDefault=true"]:
        url = f"{host}/api/companies/{cid_att12}/worktemplates{q}"
        r = requests.get(url, headers=headers)
        if r.status_code == 200:
            d = r.json()
            items = d.get("data", {}).get("items", []) or d.get("items", []) or (d if isinstance(d, list) else [])
            print(f"[{host}] {q} -> count: {len(items)}")
            for it in items[:3]:
                print("  ", it.get("id"), it.get("shortCode"), it.get("templateName"))
        else:
            print(f"[{host}] {q} -> status: {r.status_code}")
