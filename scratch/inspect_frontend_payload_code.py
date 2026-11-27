# -*- coding: utf-8 -*-
import requests
import re

print("Fetching main.fa0ed839469773bf.js ...")
r = requests.get('https://sp.dev.zoolwork.com/main.fa0ed839469773bf.js', verify=False)
text = r.text
print(f"Downloaded main.js, size: {len(text)} bytes")

# Search for totalWorkDurationInMinutes and workDurationInMinutes
patterns = [
    r'.{0,150}totalWorkDurationInMinutes.{0,150}',
    r'.{0,150}flexiTimeSlots.{0,150}',
    r'.{0,150}flexibleType.{0,150}',
    r'.{0,150}hoursAreSet.{0,150}'
]

for p in patterns:
    matches = list(re.finditer(p, text, re.IGNORECASE))
    print(f"\n=== Pattern '{p[:40]}' matched {len(matches)} times ===")
    for m in matches[:5]:
        print("  Match:", repr(m.group(0)))
