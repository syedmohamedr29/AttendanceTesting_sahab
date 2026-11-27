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

# Check for all 10 new defects
new_ten = [f"UI-DEFECT-{i:02d}" for i in range(48, 58)]
for d in new_ten:
    print(f"Contains {d}?:", d in unique_defects)

# Find all image attachments
img_attachments = set(re.findall(r'<ri:attachment ri:filename="([^"]+)"', body))
print(f"Total unique image references: {len(img_attachments)}")

uploaded_imgs = [
    "annotated_actual_add_holiday_missing_arabic_name.png",
    "annotated_actual_add_holiday_submit_enabled_unfilled.png",
    "annotated_actual_past_year_misleading_empty_state_copy.png",
    "annotated_actual_vs_expected_holiday_remove_icon.png",
    "annotated_actual_vs_expected_holiday_name_label.png",
    "annotated_actual_vs_expected_type_dropdown_placeholder.png",
    "annotated_actual_holiday_modal_arabic_unlocalized_dates.png",
    "annotated_actual_holiday_modal_end_date_not_prepopulated.png",
    "annotated_actual_vs_expected_holiday_toast.png",
    "annotated_actual_holiday_table_arabic_unlocalized_date_header.png"
]

all_imgs_present = True
for img in uploaded_imgs:
    present = img in img_attachments
    print(f"Image {img} referenced?: {present}")
    if not present:
        all_imgs_present = False

print("\nAll 10 new defect images referenced properly:", all_imgs_present)
print("Contains 'UNKNOWN_ATTACHMENT'?:", "UNKNOWN_ATTACHMENT" in body)

