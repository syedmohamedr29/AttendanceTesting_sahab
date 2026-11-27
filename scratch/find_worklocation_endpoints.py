# -*- coding: utf-8 -*-
import requests
import json

r = requests.get("https://company8.dev.zoolwork.com/swagger/v1/swagger.json", verify=False)
print("Status:", r.status_code)
if r.status_code == 200:
    data = r.json()
    paths = [p for p in data.get("paths", {}).keys() if "worklocation" in p.lower()]
    print("Worklocation paths:")
    for p in paths:
        print(" ", p)
