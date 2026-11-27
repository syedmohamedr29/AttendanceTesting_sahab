# -*- coding: utf-8 -*-
import json
import requests
from confluence_client import ConfluenceClient

PAGE_ID = "1572143107"
SPACE_KEY = "Testing"

def reset_confluence_page():
    print("=== Resetting Confluence Page to Clean State ===", flush=True)
    client = ConfluenceClient()
    
    r_ver = client.session.get(f"{client.base_url}/rest/api/content/{PAGE_ID}?expand=version")
    cur_ver = r_ver.json()['version']['number']
    new_ver = cur_ver + 1
    
    clean_html = """
    <ac:structured-macro ac:name="info">
        <ac:rich-text-body>
            <p><strong>Attendance 2: UI Defects Report</strong></p>
            <p>This page is ready to be updated with UI bugs and testing evidence shared by the QA team.</p>
        </ac:rich-text-body>
    </ac:structured-macro>
    <p><em>Awaiting defect details and screenshots from the tester...</em></p>
    """
    
    update_payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects Report",
        "space": {"key": SPACE_KEY},
        "version": {"number": new_ver},
        "body": {
            "storage": {
                "value": clean_html,
                "representation": "storage"
            }
        }
    }
    
    up_res = client.session.put(f"{client.base_url}/rest/api/content/{PAGE_ID}", json=update_payload)
    if up_res.status_code == 200:
        print(f"[SUCCESS] Confluence page reset to clean template (Version {new_ver})")
        print(f"URL: {client.base_url}/spaces/{SPACE_KEY}/pages/{PAGE_ID}")
    else:
        print(f"Error resetting Confluence: {up_res.status_code} - {up_res.text}")

if __name__ == "__main__":
    reset_confluence_page()
