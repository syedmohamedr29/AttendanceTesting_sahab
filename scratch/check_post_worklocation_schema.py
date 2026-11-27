# -*- coding: utf-8 -*-
import requests
import json

r = requests.get("https://company8.dev.zoolwork.com/swagger/v1/swagger.json", verify=False)
if r.status_code == 200:
    data = r.json()
    post_op = data.get("paths", {}).get("/api/company/worklocations/companyWorkLocation", {}).get("post", {})
    print("POST operation summary:")
    print(json.dumps(post_op, indent=2))
