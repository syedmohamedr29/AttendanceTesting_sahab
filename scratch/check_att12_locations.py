# -*- coding: utf-8 -*-
import requests
import json

with open("scratch/token.json") as f:
    token_info = json.load(f)

token = token_info.get("access_token")
company_id = "3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc" # Attendance 12

headers = {
    "Authorization": f"Bearer {token}",
    "__tenant": "Attendance",
    "Accept": "application/json"
}

r = requests.get(f"https://company8.dev.zoolwork.com/api/company/worklocations/companyWorkLocationList?companyId={company_id}", headers=headers)
print("Locations Status for Attendance 12:", r.status_code)
print("Response:", r.text)
