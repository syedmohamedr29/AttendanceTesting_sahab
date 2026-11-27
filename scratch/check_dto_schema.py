# -*- coding: utf-8 -*-
import requests
import json

r = requests.get("https://company8.dev.zoolwork.com/swagger/v1/swagger.json", verify=False)
if r.status_code == 200:
    data = r.json()
    dto = data.get("components", {}).get("schemas", {}).get("ZW.CompanySvc.WorkLocations.CreateWorkLocationDto", {})
    print("CreateWorkLocationDto:")
    print(json.dumps(dto, indent=2))
