# -*- coding: utf-8 -*-
import requests
import re

resp = requests.get('https://sp.dev.zoolwork.com', verify=False)
scripts = re.findall(r'src=["\']([^"\']+\.js)["\']', resp.text)
print("Scripts found:", scripts)

for s in scripts:
    url = s if s.startswith('http') else f"https://sp.dev.zoolwork.com/{s.lstrip('/')}"
    try:
        r = requests.get(url, verify=False)
        # Search for toaster / toast / "Schedule created" / "Shift created" / "created successfully" / "updated successfully"
        matches = re.findall(r'(.{0,40}(?:Schedule created|created successfully|updated successfully|Schedule updated|toast|toaster).{0,40})', r.text, re.IGNORECASE)
        if matches:
            print(f"Found {len(matches)} matches in {s}:")
            for m in matches[:10]:
                print("  ", repr(m))
    except Exception as e:
        print(f"Error fetching {url}: {e}")
