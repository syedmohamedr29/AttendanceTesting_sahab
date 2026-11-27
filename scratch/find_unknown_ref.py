# -*- coding: utf-8 -*-
import re

with open("scratch/api_issues_page_storage.html", "r", encoding="utf-8") as f:
    body = f.read()

matches = re.findall(r'.{0,100}ri:filename="[^"]*".{0,100}', body)
print("Total filename matches:", len(matches))
for m in matches:
    if "unknown" in m.lower():
        print("\nFOUND UNKNOWN REFERENCE:")
        print(m)
