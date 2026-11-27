# -*- coding: utf-8 -*-
from bs4 import BeautifulSoup
import re

with open("scratch/api_issues_page_storage.html", "r", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")

# Find all tables
tables = soup.find_all("table")
print(f"Total tables found: {len(tables)}")

# Analyze main table rows
for t_idx, table in enumerate(tables):
    rows = table.find_all("tr")
    print(f"\nTable {t_idx+1}: {len(rows)} rows")
    header = [th.get_text(strip=True) for th in rows[0].find_all(["th", "td"])]
    print("  Header:", header[:8])

    # Check rows for images
    issues_with_no_img = []
    issues_with_unknown_img = []
    issues_with_valid_img = []

    for r_idx, r in enumerate(rows[1:], 1):
        cells = r.find_all(["td", "th"])
        row_text = " ".join(c.get_text(strip=True) for c in cells[:4])
        # Find images in this row
        imgs = r.find_all("ri:attachment")
        if not imgs:
            # check if there are <img> tags
            img_tags = r.find_all("img")
            if img_tags:
                pass
            else:
                issues_with_no_img.append((r_idx, row_text[:80]))
        else:
            for img in imgs:
                fname = img.get("ri:filename", "")
                if fname == "UNKNOWN_ATTACHMENT":
                    issues_with_unknown_img.append((r_idx, row_text[:80], fname))
                else:
                    issues_with_valid_img.append((r_idx, row_text[:80], fname))

    print(f"  Rows with valid images: {len(issues_with_valid_img)}")
    print(f"  Rows with UNKNOWN_ATTACHMENT: {len(issues_with_unknown_img)}")
    for r_idx, text, fn in issues_with_unknown_img:
        print(f"    Row {r_idx} [{text}]: {fn}")
    print(f"  Rows with NO images: {len(issues_with_no_img)}")
    for r_idx, text in issues_with_no_img[:10]:
        print(f"    Row {r_idx} [{text}]")
    if len(issues_with_no_img) > 10:
        print(f"    ... and {len(issues_with_no_img)-10} more rows with no image.")
