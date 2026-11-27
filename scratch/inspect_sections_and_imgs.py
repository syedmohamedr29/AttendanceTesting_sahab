# -*- coding: utf-8 -*-
from bs4 import BeautifulSoup

with open("scratch/api_issues_page_storage.html", "r", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")

headings = soup.find_all(["h1", "h2", "h3", "h4"])
print(f"Total headings on page: {len(headings)}")
for h in headings[:25]:
    print(f"  [{h.name}] {h.get_text(strip=True)[:100]}")

# Find any images outside tables
imgs_outside = []
for img in soup.find_all("ri:attachment"):
    if not img.find_parent("table"):
        imgs_outside.append(img.get("ri:filename", ""))

print(f"\nImages outside table: {len(imgs_outside)}")
for fn in imgs_outside:
    print(f"  {fn}")
