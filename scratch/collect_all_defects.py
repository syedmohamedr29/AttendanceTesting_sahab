# -*- coding: utf-8 -*-
import glob
import re

defect_md = {}
defect_html = {}

# Check all sync_ui_defect_*.py
files = sorted(glob.glob("scratch/sync_ui_defect_*.py"))
for fn in files:
    with open(fn, "r", encoding="utf-8", errors="ignore") as f:
        t = f.read()
    
    # 1. Extract markdown sections
    # Find all occurrences of ### (UI-DEFECT-XX|CRIT-DEFECT-XX|V2-DEFECT-XX)
    md_splits = re.split(r'\n(?=### (?:UI|CRIT|V2)-DEFECT-\d+)', t)
    for block in md_splits:
        m = re.match(r'### ((?:UI|CRIT|V2)-DEFECT-\d+):?\s*([^\n]+)', block)
        if m:
            d_id = m.group(1).strip()
            title = m.group(2).strip()
            if d_id not in defect_md or len(block) > len(defect_md[d_id]["sec"]):
                defect_md[d_id] = {"title": f"{d_id}: {title}", "sec": block, "source": fn}
            
    # 2. Extract HTML sections (from confluence_html)
    html_splits = re.split(r'(?=<hr />\s*<h3>(?:UI|CRIT|V2)-DEFECT-\d+|<h3>(?:UI|CRIT|V2)-DEFECT-\d+)', t)
    for block in html_splits:
        m = re.search(r'<h3>((?:UI|CRIT|V2)-DEFECT-\d+):?\s*([^<]+)</h3>', block)
        if m:
            d_id = m.group(1).strip()
            title = m.group(2).strip()
            if d_id not in defect_html or len(block) > len(defect_html[d_id]["sec"]):
                defect_html[d_id] = {"title": f"{d_id}: {title}", "sec": block, "source": fn}

print(f"MD defects collected: {len(defect_md)}")
for k in sorted(defect_md.keys()):
    print(f"  MD {k}: {defect_md[k]['title'][:50]} (source: {defect_md[k]['source']})")

print(f"\nHTML defects collected: {len(defect_html)}")
for k in sorted(defect_html.keys()):
    print(f"  HTML {k}: {defect_html[k]['title'][:50]} (source: {defect_html[k]['source']})")
