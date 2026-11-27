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

# Check Attendance 1 locations
cid_att1 = "3a247432-4b3d-8e05-33e6-92d06b644638"
r = requests.get(f"https://company8.dev.zoolwork.com/api/company/worklocations/companyWorkLocationList?companyId={cid_att1}", headers=headers)
print("Att 1 locations:")
print(json.dumps(r.json(), indent=2))
