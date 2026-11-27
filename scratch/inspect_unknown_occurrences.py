# -*- coding: utf-8 -*-
import re
from bs4 import BeautifulSoup

with open("scratch/api_issues_page_storage.html", "r", encoding="utf-8") as f:
    html = f.read()

# Let's find each occurrence and print the table row or surrounding context
soup = BeautifulSoup(html, "html.parser")

unknowns = soup.find_all(lambda tag: tag.name == "ri:attachment" and tag.get("ri:filename") == "UNKNOWN_ATTACHMENT")
print(f"Total UNKNOWN_ATTACHMENT tags found: {len(unknowns)}")

for i, unk in enumerate(unknowns):
    print(f"\n=================== OCCURRENCE {i+1} ===================")
    # find parent td or tr or p
    parent_tr = unk.find_parent("tr")
    if parent_tr:
        # print text of this tr
        cells = [td.get_text(separator=" ", strip=True) for td in parent_tr.find_all(["td", "th"])]
        print("Table Row Content:")
        for idx, cell in enumerate(cells):
            print(f"  Col {idx}: {cell[:150]}")
    else:
        # print parent element text
        parent = unk.parent
        print("Parent text:", parent.get_text(separator=" ", strip=True)[:300])

    # Find closest preceding heading
    curr = unk
    heading = None
    while curr:
        curr = curr.previous_element
        if getattr(curr, 'name', None) in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            heading = curr.get_text(strip=True)
            break
    print("Closest Preceding Heading:", heading)
