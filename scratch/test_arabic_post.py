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

company_id = "3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc"
loc_id = "3a250059-8792-f666-1347-637582dc52a7"

def make_slots():
    slots = []
    for day in range(1, 8):
        is_work = (day <= 5)
        slots.append({
            "dayEnum": day,
            "isWorkingDay": is_work,
            "recurrenceOfMonth": [1, 2, 3, 4, 5],
            "workDurationInMinutes": 480 if is_work else 0,
            "startTime": "09:00:00" if is_work else "00:00:00",
            "endTime": "17:00:00" if is_work else "00:00:00"
        })
    return slots

test_cases = [
    ("Omitted ar", {"en": "UI Test En"}, "ARB0001"),
    ("Empty ar string", {"en": "UI Test En", "ar": ""}, "ARB0002"),
    ("Null ar", {"en": "UI Test En", "ar": None}, "ARB0003"),
]

for label, tname, code in test_cases:
    payload = {
        "templateName": tname,
        "shortCode": code,
        "templateType": 1,
        "totalWorkDurationInMinutes": 2400,
        "totalWorkingDays": 5,
        "totalDaysOff": 2,
        "fixedTimeSlots": make_slots()
    }
    url = f"{BASE_URL}/api/companies/{company_id}/worktemplates/fixed?locationId={loc_id}"
    res = requests.post(url, headers=headers, json=payload)
    print(f"[{label}] Status: {res.status_code}")
    print(f"  Response: {res.text[:300]}")
