# -*- coding: utf-8 -*-
import requests
import re

r = requests.get('https://sp.dev.zoolwork.com/main.fa0ed839469773bf.js', verify=False)
text = r.text

# Find occurrences of template/schedule/shift toast messages
patterns = [
    r'.{0,100}(?:createWorkSchedule|updateWorkSchedule|createTemplate|updateTemplate|saveShift|editShift|addShift).{0,100}',
    r'.{0,100}toast(?:er)?Service\.(?:show|success|error)\([^)]+\).{0,100}',
    r'.{0,100}(?:Schedule created|Template created|Shift created|Schedule updated|Template updated|Shift updated).{0,100}'
]

for pat in patterns:
    matches = re.findall(pat, text, re.IGNORECASE)
    print(f"Pattern {pat[:40]} matched {len(matches)} times:")
    for m in matches[:5]:
        print("  -->", repr(m))
