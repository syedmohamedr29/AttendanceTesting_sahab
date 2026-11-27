# -*- coding: utf-8 -*-
import requests
import re

r = requests.get('https://sp.dev.zoolwork.com', verify=False)
chunks = re.findall(r'([a-zA-Z0-9_\-\.]+\.js)', r.text)
print("Chunks in index:", set(chunks))

# Also search runtime.js for lazy chunks
r_runtime = requests.get('https://sp.dev.zoolwork.com/runtime.1ca3e3eaecaeff08.js', verify=False)
lazy_chunks = re.findall(r'([0-9]+\.[a-f0-9]+\.js)', r_runtime.text)
print("Lazy chunks found:", len(lazy_chunks))

# Let's search all lazy chunks for "Schedule created" or "created successfully" or "updated successfully"
for chunk in lazy_chunks:
    url = f"https://sp.dev.zoolwork.com/{chunk}"
    try:
        res = requests.get(url, verify=False)
        m = re.findall(r'(.{0,50}(?:Schedule created|created successfully|updated successfully|Schedule updated|Shift created|Shift updated).{0,50})', res.text, re.IGNORECASE)
        if m:
            print(f"Found in {chunk}:", m)
    except:
        pass
