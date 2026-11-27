# -*- coding: utf-8 -*-
import sys
sys.path.append("d:/Code/Attendance Testing/scratch")
from defects_full_data import DEFECTS_DATA

# Sort ascending by id
sorted_defects = sorted(DEFECTS_DATA, key=lambda d: d["id"])
print(f"Total defects: {len(sorted_defects)}")
for i, d in enumerate(sorted_defects, 1):
    print(f"{i:02d}. {d['id']} - {d['title'][:50]}")
