# -*- coding: utf-8 -*-
import os
import re

# Let's search in scratch or inspect downloaded JS files
js_dir = r"d:\Code\Attendance Testing\scratch"
for f in os.listdir(js_dir):
    if f.endswith(".js"):
        p = os.path.join(js_dir, f)
        with open(p, "r", encoding="utf-8", errors="ignore") as fp:
            c = fp.read()
            if "holiday" in c.lower():
                print(f"Found 'holiday' in {f} (size={len(c)})")
                # Search for copyPreviousYear or copyYear or similar
                matches = re.findall(r'[a-zA-Z0-9_$]*(?:copy|publish|delete|edit)[a-zA-Z0-9_$]*holiday[a-zA-Z0-9_$]*', c, re.IGNORECASE)
                print("  Matches:", list(set(matches))[:20])
