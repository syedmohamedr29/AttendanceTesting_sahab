# -*- coding: utf-8 -*-
import json
import requests
from confluence_client import ConfluenceClient

PAGE_ID = "1572143107"
SPACE_KEY = "Testing"
REPORT_MD_PATH = r"D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md"

def reset():
    print("=== Revoking all UI defects and resetting Confluence & Markdown ===", flush=True)
    client = ConfluenceClient()

    r_ver = client.session.get(f"{client.base_url}/rest/api/content/{PAGE_ID}?expand=version")
    cur_ver = r_ver.json()['version']['number']
    new_ver = cur_ver + 1

    confluence_html = """
    <ac:structured-macro ac:name="info">
        <ac:rich-text-body>
            <p><strong>Attendance 2: UI Defects Report</strong></p>
            <p><strong>Status:</strong> Ready for QA Defect Input</p>
            <p>All previous issues have been removed and revoked. Ready to document defects, actual results with screenshots, and expected results with screenshots as shared by the tester.</p>
        </ac:rich-text-body>
    </ac:structured-macro>
    <p><em>Awaiting defect details and screenshots from the tester...</em></p>
    """

    update_payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects Report",
        "space": {"key": SPACE_KEY},
        "version": {
            "number": new_ver,
            "message": "Revoked all UI defects and reset page to clean state as requested"
        },
        "body": {
            "storage": {
                "value": confluence_html,
                "representation": "storage"
            }
        }
    }

    up_res = client.session.put(f"{client.base_url}/rest/api/content/{PAGE_ID}", json=update_payload)
    if up_res.status_code == 200:
        print(f"[SUCCESS] Confluence Page updated to Version {new_ver} (Clean State)!", flush=True)
    else:
        print(f"Failed to update Confluence: {up_res.status_code} - {up_res.text}", flush=True)

    # 2. Reset Markdown Report
    md_content = """# Attendance 2: UI Defects Report

**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance`  
**Status**: Ready for QA Defect Input  

---

*This document has been reset. All previous entries have been removed and revoked as requested.*  
*Ready to document defects, actual results with screenshots, and expected results with screenshots as shared by the tester.*
"""

    with open(REPORT_MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)

    print(f"Master MD Report reset successfully at: {REPORT_MD_PATH}")

if __name__ == "__main__":
    reset()
