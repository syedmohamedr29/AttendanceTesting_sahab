# -*- coding: utf-8 -*-
import json

with open("scratch/live_ui_36_results.json", "r", encoding="utf-8") as f:
    results = json.load(f)

print(f"Total test cases executed: {len(results)}\n")
print(f"{'TC ID':<8} | {'Category':<9} | {'Input':<13} | {'Expected':<18} | {'Actual Inp':<10} | {'Actual Dur':<10} | {'Status'}")
print("-" * 95)
for r in results:
    print(f"{r['tc_id']:<8} | {r['category']:<9} | {r['input']:<13} | {r['expected']:<18} | {r['actual_input']:<10} | {r['actual_duration']:<10} | {r['status']}")
