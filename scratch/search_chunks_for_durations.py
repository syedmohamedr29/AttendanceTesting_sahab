# -*- coding: utf-8 -*-
import requests
import re

chunks = [
  "5429.2a61dd93a5d84652.js",
  "6142.73c626249d842fad.js",
  "6992.01089770aebba9bb.js",
  "935.52159d6d01a5e0bc.js",
  "8490.98d628aabed42f11.js",
  "9752.694de745b85d008e.js",
  "9224.09031ce09d433b65.js",
  "9738.c51838d5d91a32b0.js",
  "4493.a64b56c8d789c3fb.js",
  "8274.6e3aab4dd5290bca.js",
  "4986.57266567c05f74ec.js",
  "1609.9da91c91860506c1.js",
  "7941.043741b4d2f1cef4.js",
  "4303.0ccfec6107bc1f96.js",
  "common.1556a3141ab41850.js",
  "9718.dbc0e77310a1eef2.js",
  "4559.f7d7b44cf14873c6.js",
  "8233.01927dcfabdff19f.js",
  "3033.0193a694b8cd1fc4.js",
  "9150.536ba2b74dd0e885.js"
]

for c in chunks:
    url = f"https://sp.dev.zoolwork.com/{c}"
    try:
        r = requests.get(url, verify=False)
        if "totalWorkDurationInMinutes" in r.text or "flexiTimeSlots" in r.text or "workDurationInMinutes" in r.text:
            print(f"=== FOUND MATCH IN {c} ===")
            for m in re.finditer(r'(.{0,100}(?:totalWorkDurationInMinutes|workDurationInMinutes|flexiTimeSlots).{0,100})', r.text):
                print("  ->", m.group(0))
    except Exception as e:
        print(f"Error {c}: {e}")
