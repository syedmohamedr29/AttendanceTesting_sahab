# -*- coding: utf-8 -*-
from confluence_client import ConfluenceClient
import re

client = ConfluenceClient()
page = client.get_page("1572143107")
ver = page["version"]["number"]
body = page["body"]["storage"]["value"]
title = page["title"]

print(f"Title: {title}")
print(f"Version: {ver}")
print(f"Length of storage body: {len(body)}")

# Find all defect mentions
defects_in_page = re.findall(r'(?:CRIT|UI|V2)-DEFECT-\d+', body)
unique_defects = sorted(list(set(defects_in_page)))
print(f"Unique defects found: {len(unique_defects)}")
print("Defect list:", unique_defects)

# Check for all 4 new defects
for d in ["UI-DEFECT-44", "UI-DEFECT-45", "UI-DEFECT-46", "UI-DEFECT-47"]:
    print(f"Contains {d}?:", d in unique_defects)

# Find all image attachments
img_attachments = re.findall(r'<ri:attachment ri:filename="([^"]+)"', body)
print(f"Total image references: {len(img_attachments)}")
for img in [
    "annotated_actual_holiday_table_layout_gaps.png",
    "annotated_expected_holiday_table_figma_v2.png",
    "annotated_actual_past_holiday_kebab_disabled.png",
    "annotated_expected_kebab_actions_available.png",
    "annotated_actual_holiday_modal_silent_validation.png",
    "annotated_expected_modal_validation_feedback.png",
    "annotated_actual_delete_holiday_modal_typo.png",
    "annotated_expected_delete_holiday_figma_v2.png"
]:
    print(f"Image {img} in page?:", img in img_attachments)
