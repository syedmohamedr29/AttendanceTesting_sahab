# -*- coding: utf-8 -*-
import requests
import re

r = requests.get('https://sp.dev.zoolwork.com/6992.01089770aebba9bb.js', verify=False)
text = r.text

# Find input tags inside chunk 6992
matches = re.findall(r'(\<input[^\>]+\>)', text)
print(f"Found {len(matches)} input tags in chunk 6992:")
for m in matches[:15]:
    print(" ", repr(m))
