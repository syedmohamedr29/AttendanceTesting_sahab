import json
import requests
from confluence_client import ConfluenceClient

client = ConfluenceClient()
PAGE_ID = "1572143107"

r = client.session.get(f"{client.base_url}/rest/api/content/{PAGE_ID}/child/attachment?limit=100")
data = r.json()
titles = [att['title'] for att in data.get('results', [])]
print(f"Total attachments on page: {len(titles)}")
for name in [
    "annotated_actual_shift_type_icons.png",
    "annotated_expected_shift_type_icons.png",
    "annotated_actual_form_field_labels.png",
    "annotated_expected_form_field_labels.png",
    "annotated_actual_work_schedule_day_order.png",
    "annotated_expected_work_schedule_day_order.png",
    "annotated_actual_section_vertical_gap.png",
    "annotated_expected_section_vertical_gap.png",
    "annotated_actual_summary_card_mismatch.png",
    "annotated_expected_summary_card_figma.png"
]:
    print(f"{name}: {'FOUND' if name in titles else 'MISSING'}")
