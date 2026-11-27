# -*- coding: utf-8 -*-
import requests
import re

r = requests.get('https://sp.dev.zoolwork.com/6992.01089770aebba9bb.js', verify=False)
text = r.text

matches = re.findall(r'(.{0,80}\"type\",\s*\"number\".{0,80})', text)
print(f"Found {len(matches)} matches for 'type', 'number':")
for m in matches[:10]:
    print(" ", repr(m))
