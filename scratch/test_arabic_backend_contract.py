# -*- coding: utf-8 -*-
import sys
import json
import requests

with open("scratch/token.json") as f:
    token_data = json.load(f)
token = token_data.get("access_token") or token_data.get("token")

BASE_URL = "https://attendance2.dev.zoolwork.com"
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

# 1. Check endpoints available for templates
# Let's inspect attendance 12 company default schedule or template creation
company_id = "3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc" # Attendance 12

# Let's test what happens when we validate template payload
# Let's try creating a test template with different templateName structures
variants = [
    ("Omitted ar", {"en": "Test Name 1"}),
    ("Empty ar string", {"en": "Test Name 2", "ar": ""}),
    ("Null ar", {"en": "Test Name 3", "ar": None}),
    ("Whitespace ar", {"en": "Test Name 4", "ar": "   "})
]

for label, tname in variants:
    payload = {
        "templateName": tname,
        "shortCode": "TSTNA01",
        "templateType": 1,
        "totalWorkDurationInMinutes": 480,
        "totalWorkingDays": 1,
        "totalDaysOff": 6,
        "fixedTimeSlots": [
            {
                "dayEnum": 1,
                "isWorkingDay": True,
                "recurrenceOfMonth": [1, 2, 3, 4, 5],
                "workDurationInMinutes": 480,
                "startTime": "09:00:00",
                "endTime": "17:00:00"
            }
        ]
    }
    
    # We test POST to /api/v1/work-templates or /api/v1/companies/{company_id}/work-templates
    # Let's test endpoint
    url = f"{BASE_URL}/api/v1/companies/{company_id}/work-templates"
    res = requests.post(url, headers=headers, json=payload)
    print(f"[{label}] Status: {res.status_code}")
    print(f"  Response: {res.text[:200]}")
