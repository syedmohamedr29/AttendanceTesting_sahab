# -*- coding: utf-8 -*-
import requests
import json

with open("scratch/token.json") as f:
    token_info = json.load(f)

token = token_info.get("access_token")
headers = {
    "Authorization": f"Bearer {token}",
    "__tenant": "Attendance",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

cid_att12 = "3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc"
payload = {
    "shortCode": "ATT12",
    "locationName": {
        "en": {
            "name": "Attendance 12 HQ"
        },
        "ar": {
            "name": "المقر الرئيسي للحضور 12"
        }
    },
    "locationLogo": "string",
    "address": {
        "addressLine1": "Riyadh",
        "addressLine2": "King Fahd Road",
        "addressType": 1,
        "city": "Riyadh",
        "state": "Riyadh",
        "country": 152,
        "pinCode": "12345",
        "geoTag": "string"
    }
}

r = requests.post(f"https://company8.dev.zoolwork.com/api/company/worklocations/companyWorkLocation?companyId={cid_att12}", headers=headers, json=payload)
print("Create Location Status:", r.status_code)
print("Response:", r.text)

# Check locations now
r_check = requests.get(f"https://company8.dev.zoolwork.com/api/company/worklocations/companyWorkLocationList?companyId={cid_att12}", headers=headers)
print("Updated Attendance 12 Locations:", r_check.status_code)
print(json.dumps(r_check.json(), indent=2))
