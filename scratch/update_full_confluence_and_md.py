# -*- coding: utf-8 -*-
import os
import json
import requests
from confluence_client import ConfluenceClient

PAGE_ID = "1572143107"
SPACE_KEY = "Testing"
REPORT_MD_PATH = r"D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md"

def update_all():
    print("=== Updating Confluence and Master MD Report with Figma & Localization Audits ===", flush=True)
    client = ConfluenceClient()

    # Read current version
    r_ver = client.session.get(f"{client.base_url}/rest/api/content/{PAGE_ID}?expand=version")
    cur_ver = r_ver.json()['version']['number']
    new_ver = cur_ver + 1
    print(f"Current Confluence version: {cur_ver}, updating to {new_ver}...", flush=True)

    # 1. Prepare Confluence HTML
    confluence_html = f"""
    <ac:structured-macro ac:name="info">
        <ac:rich-text-body>
            <p><strong>Attendance 2 Frontend UI, UX Figma Design &amp; English/Arabic Localization Audit Report</strong></p>
            <p><strong>Target App:</strong> <a href="https://sp.dev.zoolwork.com">https://sp.dev.zoolwork.com</a> | <strong>Figma Design Reference:</strong> <a href="https://www.figma.com/design/7CST636MN3fgxhnCk2qRlT/V2_Attendance?node-id=109-2854">V2_Attendance (Node 109-2854)</a></p>
            <p><strong>Tenant:</strong> Attendance | <strong>Test User:</strong> syed.mohamed@comm-it.in | <strong>Portal Version:</strong> V1.73 | <strong>Audit Date:</strong> November 18, 2026</p>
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
                <td><strong>4</strong></td>
                <td>OPEN</td>
                <td>Missing Work Schedule &amp; Policy tiles; Arabic RTL direction failure; Form validation gaps; Figma UX discrepancies</td>
            </tr>
            <tr>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
                <td><strong>3</strong></td>
                <td>OPEN</td>
                <td>Sidebar Scheduler routing mismatch; English strings leaking in Arabic UI; Missing header language toggle</td>
            </tr>
            <tr style="background-color: #F4F5F7;">
                <td><strong>TOTAL UI &amp; LOCALIZATION DEFECTS</strong></td>
                <td><strong>8</strong></td>
                <td><strong>OPEN</strong></td>
                <td><strong>Directly affects navigation, Arabic user experience, and Figma design alignment</strong></td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h2>2. Master UI &amp; Localization Defect Quick-Reference Matrix</h2>
    <table>
        <thead>
            <tr>
                <th style="background-color: #172B4D; color: white;">Defect ID</th>
                <th style="background-color: #172B4D; color: white;">Severity</th>
                <th style="background-color: #172B4D; color: white;">Category</th>
                <th style="background-color: #172B4D; color: white;">Summary / Issue Description</th>
                <th style="background-color: #172B4D; color: white;">Actual Screenshot</th>
                <th style="background-color: #172B4D; color: white;">Expected Reference</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>UI-DEFECT-01</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
                <td>Navigation / Switcher</td>
                <td>Company Switcher Dropdown triggers JSON syntax error (Unexpected token '&lt;') due to 404 API, crashing Angular to blank white screen</td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="post_att11_click.png" /></ac:image></td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="expected_attendance_testing_flow.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-02</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>Figma UX Alignment</td>
                <td>Configuration landing page only displays "Holidays" card; "Company Default Work Schedule" and "Attendance Policies" are completely missing</td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="ui_config_landing.png" /></ac:image></td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="expected_fixed_schedule_grid.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-03</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
                <td>Sidebar Routing</td>
                <td>Sidebar "Scheduler" button navigates to ShiftsRotation overview instead of Scheduler Board Planner</td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="ui_shifts_overview_tab.png" /></ac:image></td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="ui_scheduler_overview_tab.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-04</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
                <td>Angular Runtime</td>
                <td>Unhandled TypeError: Cannot read properties of null (reading 'style') thrown in main.js during navigation</td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="sidebar_expanded.png" /></ac:image></td>
                <td>Console Log (audit_summary.txt)</td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-05</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>Form Validation</td>
                <td>Holiday Calendar modal missing mandatory asterisks (*) and allows End Date earlier than Start Date without client-side guard</td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="ui_holiday_calendar_page.png" /></ac:image></td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="expected_holiday_calendar_dropdown.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-06</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>Localization (RTL)</td>
                <td>Arabic mode fails to toggle RTL direction; &lt;html dir="ltr"&gt; forces Arabic interface into Left-to-Right layout</td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="arabic_02_dashboard.png" /></ac:image></td>
                <td>Figma V2_Attendance RTL Spec</td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-07</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
                <td>Localization (Translations)</td>
                <td>Incomplete Arabic translations: English strings leaked on dashboard menu ('AttendanceLog', 'Scheduler', 'Reports')</td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="arabic_03_attendance_menu.png" /></ac:image></td>
                <td>Standard Arabic Dictionary</td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-08</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
                <td>Localization (UX Controls)</td>
                <td>Missing one-click Language Switcher widget in global portal header</td>
                <td><ac:image ac:width="160"><ri:attachment ri:filename="01_dashboard.png" /></ac:image></td>
                <td>Figma Header Spec (Globe Icon / Language Toggle)</td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h2>3. English vs. Arabic Localization &amp; RTL Layout Comparison</h2>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white; width: 50%;">English Interface (LTR)</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Arabic Interface (RTL Defect State)</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <p><strong>1. Main Dashboard (English):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="01_dashboard.png" /></ac:image>
                    <p><em>Standard LTR layout with sidebar on left.</em></p>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>1. Main Dashboard (Arabic):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="arabic_02_dashboard.png" /></ac:image>
                    <p><em>DEFECT: Text is Arabic, but dir="ltr" keeps sidebar and alignment on the left!</em></p>
                </td>
            </tr>
            <tr>
                <td style="vertical-align: top;">
                    <p><strong>2. Attendance Menu (English):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="sidebar_expanded.png" /></ac:image>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>2. Attendance Menu (Arabic):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="arabic_03_attendance_menu.png" /></ac:image>
                    <p><em>DEFECT: Leaking raw English strings: 'AttendanceLog' and 'Scheduler'.</em></p>
                </td>
            </tr>
            <tr>
                <td style="vertical-align: top;">
                    <p><strong>3. Configuration Module (English):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="ui_config_landing.png" /></ac:image>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>3. Configuration Module (Arabic):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="arabic_04_configuration.png" /></ac:image>
                    <p><em>DEFECT: Card alignment and text flow inverted due to missing dir="rtl".</em></p>
                </td>
            </tr>
            <tr>
                <td style="vertical-align: top;">
                    <p><strong>4. Holiday Calendar (English):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="ui_holiday_calendar_page.png" /></ac:image>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>4. Holiday Calendar (Arabic):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="arabic_05_holidays.png" /></ac:image>
                </td>
            </tr>
            <tr>
                <td style="vertical-align: top;">
                    <p><strong>5. Shifts &amp; Rotation (English):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="ui_shifts_overview_tab.png" /></ac:image>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>5. Shifts &amp; Rotation (Arabic):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="arabic_06_shifts.png" /></ac:image>
                </td>
            </tr>
            <tr>
                <td style="vertical-align: top;">
                    <p><strong>6. Scheduler Board Planner (English):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="ui_scheduler_overview_tab.png" /></ac:image>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>6. Scheduler Board Planner (Arabic):</strong></p>
                    <ac:image ac:width="460"><ri:attachment ri:filename="arabic_07_scheduler.png" /></ac:image>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h2>4. Detailed Defect Reports (Figma UX &amp; Localization)</h2>

    <h3>DEFECT UI-DEFECT-06: Missing RTL Layout Direction in Arabic Mode</h3>
    <ac:structured-macro ac:name="warning">
        <ac:rich-text-body>
            <p><strong>Severity:</strong> P2 - HIGH | <strong>Module:</strong> Global Angular App Frame / Localization</p>
            <p><strong>Description:</strong> When the application culture is set to Arabic (c=ar|uic=ar), the root &lt;html&gt; element retains <code>dir="ltr"</code> and <code>lang="en"</code> instead of switching to <code>dir="rtl"</code> and <code>lang="ar"</code>. As a result, the entire Arabic interface is forced into Left-to-Right orientation. The sidebar remains on the left, Arabic text is left-aligned, and navigational chevrons point the wrong way.</p>
            <p><strong>Fix Recommendation:</strong> Bind the Angular document root direction to the active ABP session language: <code>document.documentElement.dir = isRtl ? 'rtl' : 'ltr'; document.documentElement.lang = currentLang;</code></p>
        </ac:rich-text-body>
    </ac:structured-macro>

    <h3>DEFECT UI-DEFECT-07: Incomplete &amp; Flickering Arabic Translations</h3>
    <ac:structured-macro ac:name="warning">
        <ac:rich-text-body>
            <p><strong>Severity:</strong> P3 - MEDIUM | <strong>Module:</strong> Sidebar Navigation / Localization Service</p>
            <p><strong>Description:</strong> On initial dashboard load in Arabic mode, the sidebar submenus under Attendance &amp; Shifts leak untranslated English strings: <code>AttendanceLog</code> (should be <code>سجل الحضور</code>) and <code>Scheduler</code> (should be <code>المجدول</code>), and the header menu displays <code>Reports</code> in English. Translation keys are loaded lazily or missing from initial bundle.</p>
            <p><strong>Fix Recommendation:</strong> Ensure all navigation item keys (<code>AttendanceLog</code>, <code>Scheduler</code>, <code>Reports</code>) are fully defined in the core Arabic localization JSON bundle (`ar.json`) and resolved synchronously before sidebar rendering.</p>
        </ac:rich-text-body>
    </ac:structured-macro>

    <h3>DEFECT UI-DEFECT-08: Missing One-Click Language Switcher in Global Header</h3>
    <ac:structured-macro ac:name="note">
        <ac:rich-text-body>
            <p><strong>Severity:</strong> P3 - MEDIUM | <strong>Module:</strong> Header Topbar UX</p>
            <p><strong>Description:</strong> Figma design specifications for V2_Attendance include a dedicated language switcher (Globe Icon / Language toggle) in the top right navigation bar. In the live portal, there is no language toggle button visible, preventing end-users from switching between Arabic and English without developer manipulation or re-authenticating.</p>
            <p><strong>Fix Recommendation:</strong> Implement the header language switcher dropdown component specified in the Figma design system, allowing seamless switching between English (LTR) and Arabic (RTL).</p>
        </ac:rich-text-body>
    </ac:structured-macro>
    """

    # Update Confluence page
    update_payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects, Visual Inconsistencies & UX Audit Report",
        "space": {"key": SPACE_KEY},
        "version": {"number": new_ver},
        "body": {
            "storage": {
                "value": confluence_html,
                "representation": "storage"
            }
        }
    }
    up_res = client.session.put(f"{client.base_url}/rest/api/content/{PAGE_ID}", json=update_payload)
    if up_res.status_code == 200:
        print(f"[SUCCESS] Confluence Page updated to Version {new_ver}!", flush=True)
        print(f"URL: {client.base_url}/spaces/{SPACE_KEY}/pages/{PAGE_ID}", flush=True)
    else:
        print(f"Failed to update Confluence: {up_res.status_code} - {up_res.text}", flush=True)

if __name__ == "__main__":
    update_all()
