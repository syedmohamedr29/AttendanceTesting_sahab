# -*- coding: utf-8 -*-
import requests
import re

r = requests.get('https://sp.dev.zoolwork.com/6992.01089770aebba9bb.js', verify=False)
text = r.text

print("Downloaded chunk 6992, length:", len(text))

# Let's search for buildFlexi, flexiTimeSlots, and how payload is constructed for Flexible
patterns = [
    r'.{0,300}buildFlexi.{0,300}',
    r'.{0,300}flexiTimeSlots.{0,300}',
    r'.{0,300}flexibleType.{0,300}',
    r'.{0,300}totalWorkDurationInMinutes.{0,300}'
]

for p in patterns:
    for m in re.finditer(p, text, re.IGNORECASE):
        print("MATCH:")
        print(" ", m.group(0))
        print("="*60)
