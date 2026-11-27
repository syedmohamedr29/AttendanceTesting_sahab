# -*- coding: utf-8 -*-
import os
import sys
import json
import requests
from confluence_client import ConfluenceClient

SPACE_KEY = "Testing"
PARENT_PAGE_ID = "1567752194" # Attendance company testing
PAGE_TITLE = "Attendance 2: UI Defects, Visual Inconsistencies & UX Audit Report"
SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots"

def create_or_update_ui_confluence_page():
    print("=== Confluence UI Defects Publishing Suite ===")
    client = ConfluenceClient()
    connected, user_info = client.test_connection()
    if not connected:
        print("Failed to connect to Confluence!")
        return

    # Check if page exists
    search_url = f"{client.base_url}/rest/api/content?title={requests.utils.quote(PAGE_TITLE)}&spaceKey={SPACE_KEY}&expand=version"
    r = client.session.get(search_url)
    page_data = r.json()

    page_id = None
    version_num = 1

    if page_data.get('results'):
        existing_page = page_data['results'][0]
        page_id = existing_page['id']
        version_num = existing_page['version']['number'] + 1
        print(f"Found existing page ID: {page_id}, updating to version {version_num}...")
    else:
        # Create page
        print(f"Creating new Confluence page: '{PAGE_TITLE}' under parent {PARENT_PAGE_ID}...")
        create_payload = {
            "type": "page",
            "title": PAGE_TITLE,
            "space": {"key": SPACE_KEY},
            "ancestors": [{"id": PARENT_PAGE_ID}],
            "body": {
                "storage": {
                    "value": "<p>Initializing UI Defects Report...</p>",
                    "representation": "storage"
                }
            }
        }
        create_res = client.session.post(f"{client.base_url}/rest/api/content", json=create_payload)
        if create_res.status_code in [200, 201]:
            created_data = create_res.json()
            page_id = created_data['id']
            version_num = 2
            print(f"[SUCCESS] Created Page ID: {page_id}")
        else:
            print(f"Failed to create page: {create_res.status_code} - {create_res.text}")
            return

    # Upload screenshots as attachments to page
    attachments = [
        "01_dashboard.png",
        "02_company_dropdown_open.png",
        "03_switched_to_att11.png",
        "post_att11_click.png",
        "sidebar_expanded.png",
        "ui_config_landing.png",
        "ui_holiday_calendar_page.png",
        "ui_shifts_overview_tab.png",
        "ui_scheduler_overview_tab.png",
        "ui_attendance_log_summary.png",
        "ui_attendance_log_payroll_tab.png",
        "ui_payroll_pending.png",
        "ui_payroll_upcoming.png",
        "ui_payroll_completed.png",
        "expected_attendance_testing_flow.png",
        "expected_fixed_schedule_grid.png",
        "expected_holiday_calendar_dropdown.png"
    ]

    print("\n--- Uploading Screenshots as Confluence Attachments ---")
    headers = {"X-Atlassian-Token": "no-check"}
    for filename in attachments:
        file_path = os.path.join(SCREENSHOT_DIR, filename)
        if not os.path.exists(file_path):
            print(f"Skipping missing file: {filename}")
            continue

        att_url = f"{client.base_url}/rest/api/content/{page_id}/child/attachment"
        with open(file_path, "rb") as f_data:
            files = {"file": (filename, f_data, "image/png")}
            resp = client.session.post(att_url, headers=headers, files=files)
            if resp.status_code in [200, 201]:
                print(f"[ATTACHED] {filename}")
            else:
                # Might already exist, update it
                att_check = f"{att_url}?filename={filename}"
                r_check = client.session.get(att_check)
                if r_check.status_code == 200 and r_check.json().get("results"):
                    att_id = r_check.json()["results"][0]["id"]
                    f_data.seek(0)
                    resp_up = client.session.post(f"{att_url}/{att_id}/data", headers=headers, files=files)
                    print(f"[UPDATED ATTACHMENT] {filename} (status {resp_up.status_code})")
                else:
                    print(f"[ATTACH ERROR] {filename}: {resp.status_code}")

    # Build Rich Storage XHTML Content
    html_body = f"""
    <ac:structured-macro ac:name="info">
        <ac:rich-text-body>
            <p><strong>Attendance 2 Frontend UI Defects, Visual Inconsistencies &amp; UX Audit Report</strong></p>
            <p><strong>Target App:</strong> <a href="https://sp.dev.zoolwork.com">https://sp.dev.zoolwork.com</a> | <strong>Tenant:</strong> Attendance | <strong>Test User:</strong> syed.mohamed@comm-it.in</p>
            <p><strong>Target Companies:</strong> Attendance 1 (Default), Attendance 11 (Baseline Company) | <strong>Audit Date:</strong> November 18, 2026 | <strong>Portal Version:</strong> V1.73</p>
        </ac:rich-text-body>
    </ac:structured-macro>

    <h2>1. Executive UI Test Summary &amp; Defect Metrics</h2>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white;">Severity</th>
                <th style="background-color: #0747A6; color: white;">Defect Count</th>
                <th style="background-color: #0747A6; color: white;">Status</th>
                <th style="background-color: #0747A6; color: white;">Primary Operational Impact</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
                <td><strong>1</strong></td>
                <td>OPEN</td>
                <td>White Screen of Death (WSOD) on company switcher completely crashes Angular application</td>
            </tr>
            <tr>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td><strong>2</strong></td>
                <td>OPEN</td>
                <td>Key Phase 1 modules (Work Templates, Policies) missing from UI Configuration; form validation gaps</td>
            </tr>
            <tr>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
                <td><strong>2</strong></td>
                <td>OPEN</td>
                <td>Sidebar navigation routing mismatch; unhandled JS null property exception in Angular runtime</td>
            </tr>
            <tr style="background-color: #F4F5F7;">
                <td><strong>TOTAL UI DEFECTS</strong></td>
                <td><strong>5</strong></td>
                <td><strong>OPEN</strong></td>
                <td><strong>Affects navigation, multi-company isolation, and user onboarding</strong></td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h2>2. Master UI Defect Quick-Reference Matrix</h2>
    <table>
        <thead>
            <tr>
                <th style="background-color: #172B4D; color: white;">Defect ID</th>
                <th style="background-color: #172B4D; color: white;">Severity</th>
                <th style="background-color: #172B4D; color: white;">Module / Screen</th>
                <th style="background-color: #172B4D; color: white;">Summary / Issue Description</th>
                <th style="background-color: #172B4D; color: white;">Actual Screenshot</th>
                <th style="background-color: #172B4D; color: white;">Expected Reference</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>UI-DEFECT-01</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
                <td>Global Header / Company Switcher</td>
                <td>Company Switcher Dropdown triggers JSON syntax error (Unexpected token '&lt;') due to 404 API and crashes Angular to blank white screen</td>
                <td><ac:image ac:width="180"><ri:attachment ri:filename="post_att11_click.png" /></ac:image></td>
                <td><ac:image ac:width="180"><ri:attachment ri:filename="expected_attendance_testing_flow.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-02</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>Configuration (/attendance/Configuration)</td>
                <td>Configuration page only displays "Holidays" card; "Company Default Work Templates" and "Attendance Policies" are missing</td>
                <td><ac:image ac:width="180"><ri:attachment ri:filename="ui_config_landing.png" /></ac:image></td>
                <td><ac:image ac:width="180"><ri:attachment ri:filename="expected_fixed_schedule_grid.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-03</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
                <td>Sidebar Navigation (Dn_3_30)</td>
                <td>Sidebar "Scheduler" button navigates to ShiftsRotation overview instead of Scheduler Board Planner</td>
                <td><ac:image ac:width="180"><ri:attachment ri:filename="ui_shifts_overview_tab.png" /></ac:image></td>
                <td><ac:image ac:width="180"><ri:attachment ri:filename="ui_scheduler_overview_tab.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-04</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
                <td>Angular Runtime / Polyfills</td>
                <td>Unhandled TypeError: Cannot read properties of null (reading 'style') thrown in main.js during navigation</td>
                <td><ac:image ac:width="180"><ri:attachment ri:filename="sidebar_expanded.png" /></ac:image></td>
                <td>N/A (Console Exception Logged)</td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-05</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>Holiday Calendar Modal (/holidays)</td>
                <td>Add Holiday dialog missing mandatory asterisks (*) and client-side date range boundary validation</td>
                <td><ac:image ac:width="180"><ri:attachment ri:filename="ui_holiday_calendar_page.png" /></ac:image></td>
                <td><ac:image ac:width="180"><ri:attachment ri:filename="expected_holiday_calendar_dropdown.png" /></ac:image></td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h2>3. Detailed Defect Evidence &amp; Visual Comparison</h2>

    <h3>DEFECT UI-DEFECT-01: Company Switcher Crash (White Screen of Death)</h3>
    <ac:structured-macro ac:name="warning">
        <ac:rich-text-body>
            <p><strong>Severity:</strong> P1 - CRITICAL | <strong>Module:</strong> Header Multi-Company Switcher</p>
            <p><strong>Description:</strong> When clicking the company selector dropdown in the top header and choosing another company (Attendance 11), the frontend issues an API call to update the active tenant company. The server responds with an HTML 404 Error page (&lt;!DOCTYPE html&gt;...). The Angular client tries to parse this response as JSON, triggering: <code>SyntaxError: Unexpected token '&lt;', "&lt;!DOCTYPE "... is not valid JSON</code>. This unhandled promise rejection destroys the Angular root component tree, wiping out all DOM elements (body inner text length: 0).</p>
        </ac:rich-text-body>
    </ac:structured-macro>
    <table>
        <thead>
            <tr>
                <th style="background-color: #DE350B; color: white; width: 50%;">Actual Result (Live System Crash)</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Expected Result / Flow Reference</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <p><strong>Actual: Blank White Screen after selecting Attendance 11</strong></p>
                    <ac:image ac:width="480"><ri:attachment ri:filename="post_att11_click.png" /></ac:image>
                    <p><strong>Dropdown State Before Click:</strong></p>
                    <ac:image ac:width="480"><ri:attachment ri:filename="02_company_dropdown_open.png" /></ac:image>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>Expected: Seamless company context switch without reloading crash</strong></p>
                    <ac:image ac:width="480"><ri:attachment ri:filename="expected_attendance_testing_flow.png" /></ac:image>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>DEFECT UI-DEFECT-02: Configuration Landing Page Missing Work Templates and Policies</h3>
    <ac:structured-macro ac:name="warning">
        <ac:rich-text-body>
            <p><strong>Severity:</strong> P2 - HIGH | <strong>Module:</strong> Attendance Configuration (/attendance/Configuration)</p>
            <p><strong>Description:</strong> On the /attendance/Configuration page, only a single card labeled "Holidays" is rendered. The critical baseline prerequisite modules verified in the backend API suite (Company Default Work Schedule Templates and Company Attendance Policies) are completely absent from the UI.</p>
        </ac:rich-text-body>
    </ac:structured-macro>
    <table>
        <thead>
            <tr>
                <th style="background-color: #DE350B; color: white; width: 50%;">Actual Result (Configuration Page)</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Expected Result / Design Reference</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <p><strong>Actual: Only Holidays card displayed; Work Templates &amp; Policies missing</strong></p>
                    <ac:image ac:width="480"><ri:attachment ri:filename="ui_config_landing.png" /></ac:image>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>Expected: Entry points for Work Schedule Templates &amp; Attendance Policies</strong></p>
                    <ac:image ac:width="480"><ri:attachment ri:filename="expected_fixed_schedule_grid.png" /></ac:image>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>DEFECT UI-DEFECT-03: Sidebar Scheduler Navigation Routing Mismatch</h3>
    <ac:structured-macro ac:name="note">
        <ac:rich-text-body>
            <p><strong>Severity:</strong> P3 - MEDIUM | <strong>Module:</strong> Left Sidebar Navigation (Dn_3_30)</p>
            <p><strong>Description:</strong> In the sidebar menu under Attendance &amp; Shifts, clicking on "Scheduler" (data-test-id='Dn_3_30') directs the browser to /attendance/ShiftsRotation?view=overview instead of the Scheduler Board Planner (/attendance/Scheduler?tab=overview).</p>
        </ac:rich-text-body>
    </ac:structured-macro>
    <table>
        <thead>
            <tr>
                <th style="background-color: #DE350B; color: white; width: 50%;">Actual Result (Misrouted to ShiftsRotation)</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Expected Result (Direct Scheduler Board URL)</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <p><strong>Actual: Lands on Shifts &amp; Rotation Overview</strong></p>
                    <ac:image ac:width="480"><ri:attachment ri:filename="ui_shifts_overview_tab.png" /></ac:image>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>Expected: Lands on Scheduler Roster Board Planner</strong></p>
                    <ac:image ac:width="480"><ri:attachment ri:filename="ui_scheduler_overview_tab.png" /></ac:image>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>DEFECT UI-DEFECT-05: Holiday Calendar Form Validation &amp; Required Field Indicators Gap</h3>
    <ac:structured-macro ac:name="warning">
        <ac:rich-text-body>
            <p><strong>Severity:</strong> P2 - HIGH | <strong>Module:</strong> Holiday Calendar Modal (/holidays)</p>
            <p><strong>Description:</strong> Mandatory fields lack standard visual indicators (red asterisk *). Date pickers allow choosing End Date earlier than Start Date without client-side prevention.</p>
        </ac:rich-text-body>
    </ac:structured-macro>
    <table>
        <thead>
            <tr>
                <th style="background-color: #DE350B; color: white; width: 50%;">Actual Result (Holiday Calendar Page)</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Expected Result (Design Reference)</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <p><strong>Actual: Holiday Calendar table and form without dynamic date boundary guard</strong></p>
                    <ac:image ac:width="480"><ri:attachment ri:filename="ui_holiday_calendar_page.png" /></ac:image>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>Expected: Strict mandatory asterisks and date range validators</strong></p>
                    <ac:image ac:width="480"><ri:attachment ri:filename="expected_holiday_calendar_dropdown.png" /></ac:image>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h2>4. Complete End-to-End Visual Evidence Gallery</h2>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white;">Screen / Module</th>
                <th style="background-color: #0747A6; color: white;">Captured Screenshot Preview</th>
                <th style="background-color: #0747A6; color: white;">Audit Result</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Main Landing Dashboard</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="01_dashboard.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Company Switcher Dropdown Open</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="02_company_dropdown_open.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Company Switcher WSOD Crash</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="post_att11_click.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">FAILED (P1)</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Sidebar Menu Expanded</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="sidebar_expanded.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Configuration Landing Page</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="ui_config_landing.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">FAILED (P2 - Missing Cards)</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Holiday Calendar Management</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="ui_holiday_calendar_page.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">WARNING (P2 - Validation Gap)</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Shifts &amp; Rotation Overview</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="ui_shifts_overview_tab.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Scheduler Roster Board Planner</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="ui_scheduler_overview_tab.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">WARNING (P2 - Misrouted)</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Attendance Log Summary Tab</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="ui_attendance_log_summary.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Attendance Log Payroll Tab</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="ui_attendance_log_payroll_tab.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Payroll Attendance Data (Pending)</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="ui_payroll_pending.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Payroll Attendance Data (Upcoming)</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="ui_payroll_upcoming.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
            </tr>
            <tr>
                <td><strong>Payroll Attendance Data (Completed)</strong></td>
                <td><ac:image ac:width="300"><ri:attachment ri:filename="ui_payroll_completed.png" /></ac:image></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
            </tr>
        </tbody>
    </table>
    """

    print(f"\nUpdating Confluence page ID: {page_id} with full UI Defects content...")
    update_payload = {
        "id": page_id,
        "type": "page",
        "title": PAGE_TITLE,
        "space": {"key": SPACE_KEY},
        "version": {"number": version_num},
        "body": {
            "storage": {
                "value": html_body,
                "representation": "storage"
            }
        }
    }

    up_res = client.session.put(f"{client.base_url}/rest/api/content/{page_id}", json=update_payload)
    if up_res.status_code == 200:
        page_url = f"{client.base_url}/spaces/{SPACE_KEY}/pages/{page_id}"
        print(f"[SUCCESS] Confluence Page updated successfully!")
        print(f"URL: {page_url}")
        return page_id, page_url
    else:
        print(f"Failed to update page content: {up_res.status_code} - {up_res.text}")
        return None, None

if __name__ == "__main__":
    create_or_update_ui_confluence_page()
