# -*- coding: utf-8 -*-
import glob
import re

for f in sorted(glob.glob("scratch/*.py")):
    with open(f, "r", encoding="utf-8", errors="ignore") as fp:
        c = fp.read()
    if "fixedTimeSlots" in c or "shortCode" in c:
        urls = re.findall(r"https?://[^\s\"\'\<\>]+|/api/[^\s\"\'\<\>]+", c)
        if urls:
            print(f"{f}: {set(urls)}")
