# -*- coding: utf-8 -*-
import os
import json
import requests
from confluence_client import ConfluenceClient

PAGE_ID = "1572143107"
SPACE_KEY = "Testing"
REPORT_MD_PATH = r"D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md"

def update():
    print("=== Updating Confluence to Version 10 with Clarified Crash Screenshot ===", flush=True)
    client = ConfluenceClient()

    r_ver = client.session.get(f"{client.base_url}/rest/api/content/{PAGE_ID}?expand=version")
    cur_ver = r_ver.json()['version']['number']
    new_ver = cur_ver + 1

    confluence_html = """
    <ac:structured-macro ac:name="info">
        <ac:rich-text-body>
            <p><strong>Attendance 2: V2 Scheduler &amp; Policy UI Defects Report (Rechecked &amp; Clarified)</strong></p>
            <p><strong>Target Figma Design:</strong> <a href="https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&amp;t=lRVAdq7CqHuEftnQ-1">V2_Scheduler &amp; Policy (Node 3702-97230)</a></p>
            <p><strong>Active Test Companies:</strong> <code>Attendance 1</code> (Baseline) &amp; <code>Attendance 12</code> (Fresh Data Tenant)</p>
            <p><strong>Visual Clarification:</strong> The crash screenshot for <code>CRIT-DEFECT-01</code> has been updated to a 2-panel composite showing Step 1 (Company Dropdown selecting Attendance 12) and Step 2 (Resulting White Screen DOM Crash + Console Error Overlay).</p>
        </ac:rich-text-body>
    </ac:structured-macro>

    <h2>1. Executive Summary: Core Defects with Red-Line Markings</h2>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white;">Defect ID</th>
                <th style="background-color: #0747A6; color: white;">Severity</th>
                <th style="background-color: #0747A6; color: white;">Module</th>
                <th style="background-color: #0747A6; color: white;">Defect Summary</th>
                <th style="background-color: #0747A6; color: white;">Actual (Red Line Marked)</th>
                <th style="background-color: #0747A6; color: white;">Expected (Red Line Marked)</th>
            </tr>
        </thead>
        <tbody>
            <tr style="background-color: #FFEBE6;">
                <td><strong>CRIT-DEFECT-01</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
                <td>Global / Multi-Company</td>
                <td>Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash</td>
                <td><ac:image ac:width="220"><ri:attachment ri:filename="annotated_actual_company_switch_crash.png" /></ac:image></td>
                <td>Seamless company switch in app state without DOM unmount</td>
            </tr>
            <tr>
                <td><strong>V2-DEFECT-01</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>SHIFT &amp; ROTATION</td>
                <td>Action button on Shift Templates tab is mislabeled 'Create Work Plan' instead of 'Create Shift Template'</td>
                <td><ac:image ac:width="200"><ri:attachment ri:filename="annotated_actual_mislabeled_button.png" /></ac:image></td>
                <td><ac:image ac:width="200"><ri:attachment ri:filename="annotated_expected_figma_action.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>V2-DEFECT-02</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>SHIFT &amp; ROTATION</td>
                <td>Work Plan creation wizard omits inline attendance policy selectors (Grace Period, OT, Break) prescribed in Figma V2</td>
                <td><ac:image ac:width="200"><ri:attachment ri:filename="annotated_actual_missing_policy_linkage.png" /></ac:image></td>
                <td><ac:image ac:width="200"><ri:attachment ri:filename="annotated_expected_policy_linkage.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>V2-DEFECT-03</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
                <td>COMPANY WS</td>
                <td>Company WS is isolated under separate Organization module instead of being the unified root of Scheduler &amp; Policy</td>
                <td><ac:image ac:width="200"><ri:attachment ri:filename="att12_01_company_ws.png" /></ac:image></td>
                <td>Unified Company WS root in Scheduler module</td>
            </tr>
            <tr>
                <td><strong>V2-DEFECT-04</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>POLICY &amp; SETTINGS</td>
                <td>Add Holiday modal missing mandatory asterisks (*); date picker permits End Date preceding Start Date without client boundary check</td>
                <td><ac:image ac:width="200"><ri:attachment ri:filename="att12_04_holidays.png" /></ac:image></td>
                <td>Figma Holiday validation &amp; date bounds rule</td>
            </tr>
            <tr>
                <td><strong>V2-DEFECT-05</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>Global Localization</td>
                <td>Arabic culture translates strings but fails to switch html dir to 'rtl' (retains dir='ltr' lang='en'); navigation sidebar remains pinned to left</td>
                <td><ac:image ac:width="200"><ri:attachment ri:filename="annotated_actual_arabic_ltr_sidebar.png" /></ac:image></td>
                <td>Figma V2 RTL Layout Spec (Right-pinned sidebar)</td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h2>2. Red-Line Annotated Defect Evidence</h2>

    <h3>CRIT-DEFECT-01: Company Switch Crash (Attendance 12 White Screen Failure)</h3>
    <p><em>Rechecked and updated with two-panel evidence to clarify why the actual screen went completely white:</em></p>
    <ac:image ac:width="750"><ri:attachment ri:filename="annotated_actual_company_switch_crash.png" /></ac:image>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white; width: 50%;">Step 1: User Action in Navbar</th>
                <th style="background-color: #DE350B; color: white; width: 50%;">Step 2: Technical Failure &amp; White Screen Crash</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <p>1. User clicks the company selector dropdown currently showing <code>Attendance 1</code>.</p>
                    <p>2. User selects <code>Attendance 12</code> from the dropdown list.</p>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>Failed Route:</strong> <code>404 https://auth8.dev.zoolwork.com/Error?httpStatusCode=404</code></p>
                    <p><strong>Uncaught Client Exception:</strong></p>
                    <p><code>[error] ERROR Unexpected token '&lt;', "&lt;!DOCTYPE "... is not valid JSON</code></p>
                    <p><strong>Result:</strong> Because the server returned an HTML error document instead of a JSON payload, Angular's HTTP client failed to parse it. This unhandled rejection <strong>unmounted the entire <code>&lt;app-root&gt;</code> component</strong>, wiping out all navigation and content (resulting in <code>body text length: 0</code> — a solid white screen).</p>
                    <p><strong>Recovery:</strong> A hard browser refresh (F5 / <code>page.reload()</code>) recovers the application and renders the Attendance 12 dashboard.</p>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>V2-DEFECT-01: Shift Templates CTA Button Mislabeled "Create Work Plan"</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #DE350B; color: white; width: 50%;">Actual Live Front-End (Red Line on Button)</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Expected Figma V2 Specification</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="annotated_actual_mislabeled_button.png" /></ac:image>
                    <p><em>URL: /attendance/ShiftsRotation?view=templates&amp;tab=regular</em></p>
                    <p>Red box marks the mislabeled <strong>"Create Work Plan"</strong> button located on the <strong>Templates</strong> tab.</p>
                </td>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="annotated_expected_figma_action.png" /></ac:image>
                    <p><em>Figma V2 Action Specification</em></p>
                    <p>Action on the Shift Template page must be <strong>"Create Shift Template"</strong> (Arabic: "إنشاء قالب وردية").</p>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>V2-DEFECT-02: Work Plan Creation Missing Inline Attendance Policy Selectors</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #DE350B; color: white; width: 50%;">Actual Live Work Plan Wizard (Missing Policies)</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Expected Figma Policy Binding Architecture</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="annotated_actual_missing_policy_linkage.png" /></ac:image>
                    <p><em>URL: /attendance/ShiftsRotation?view=schedules&amp;tab=regular</em></p>
                    <p>Red outline shows the Work Plan grid where linked attendance policies are completely absent from the setup wizard.</p>
                </td>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="annotated_expected_policy_linkage.png" /></ac:image>
                    <p><em>Figma Policy Architecture Reference</em></p>
                    <p>Work Plans must embed inline selectors for Grace Period, Overtime Rules, and Break Deductions.</p>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>V2-DEFECT-05: Global Arabic RTL Layout Direction Failure</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #DE350B; color: white; width: 50%;">Actual Arabic Portal View (Left-Pinned Sidebar)</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Expected RTL Layout Specification</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="annotated_actual_arabic_ltr_sidebar.png" /></ac:image>
                    <p><em>Culture: ar / ui-culture: ar</em></p>
                    <p>Red box marks the navigation sidebar stuck to the left margin due to missing <code>dir="rtl"</code> on root <code>&lt;html&gt;</code>.</p>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>Figma V2 RTL Specification:</strong></p>
                    <p>In Arabic mode, the sidebar must mirror to the right edge, text must align right, and breadcrumb chevrons must point leftwards.</p>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h2>3. Fresh Data Testing: Company 'Attendance 12'</h2>
    <p>Following a browser reload to bypass the company switcher crash, <strong>Attendance 12</strong> was successfully audited across all 4 modules in its fresh, unpopulated state:</p>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white;">Module</th>
                <th style="background-color: #0747A6; color: white;">Fresh State Screenshot</th>
                <th style="background-color: #0747A6; color: white;">Audit Observations on Attendance 12</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>COMPANY WS</strong></td>
                <td><ac:image ac:width="260"><ri:attachment ri:filename="att12_01_company_ws.png" /></ac:image></td>
                <td>Fresh empty state correctly displays 'Add a shift for the company' with 'Add Shift' button. Matches new Figma canvas.</td>
            </tr>
            <tr>
                <td><strong>SHIFT &amp; ROTATION (Templates)</strong></td>
                <td><ac:image ac:width="260"><ri:attachment ri:filename="att12_02_regular_templates.png" /></ac:image></td>
                <td>No templates defined yet. Primary button 'Create Work Plan' appears even on the fresh template tab (reproducing V2-DEFECT-01).</td>
            </tr>
            <tr>
                <td><strong>SHIFT &amp; ROTATION (Work Plans)</strong></td>
                <td><ac:image ac:width="260"><ri:attachment ri:filename="att12_02_regular_work_plans.png" /></ac:image></td>
                <td>Work Plan tab is empty. Creation wizard lacks policy attachment selectors (reproducing V2-DEFECT-02).</td>
            </tr>
            <tr>
                <td><strong>SCHEDULER (Boards)</strong></td>
                <td><ac:image ac:width="260"><ri:attachment ri:filename="att12_03_scheduler_boards.png" /></ac:image></td>
                <td>Fresh Roster Board displays clean empty grid with 'Create Board' action.</td>
            </tr>
            <tr>
                <td><strong>POLICY &amp; SETTINGS (Holidays)</strong></td>
                <td><ac:image ac:width="260"><ri:attachment ri:filename="att12_04_holidays.png" /></ac:image></td>
                <td>Holiday list is clean with 0 records. Add Holiday modal lacks mandatory asterisks and permits End Date &lt; Start Date (reproducing V2-DEFECT-04).</td>
            </tr>
        </tbody>
    </table>
    """

    update_payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects Report - V2 Scheduler & Policy (Annotated & Attendance 12)",
        "space": {"key": SPACE_KEY},
        "version": {
            "number": new_ver,
            "message": "Updated CRIT-DEFECT-01 with two-panel composite crash evidence"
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
        print(f"[SUCCESS] Confluence Page updated to Version {new_ver}!", flush=True)
    else:
        print(f"Failed to update Confluence: {up_res.status_code} - {up_res.text}", flush=True)

    # 2. Update Markdown Report
    md_content = r"""# Attendance 2: UI Defects Report (V2 Scheduler & Policy — Annotated & Attendance 12)

**Figma Design Reference**: [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Tested Companies**: `Attendance 1` & `Attendance 12` (Fresh Data)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v3.2  

---

## 1. Master Defect Matrix (With Red-Line Annotated Screenshots)

| Defect ID | Severity | Target Module | Defect Summary | Actual Screenshot (Red Marked) | Expected Specification |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[CRIT-DEFECT-01](#crit-defect-01-company-switch-crash-attendance-12-white-screen-failure)** | `P1 - Critical` | Global / Multi-Company | Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash | [Actual Crash Composite](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_company_switch_crash.png) | Seamless switch in app state without DOM unmount |
| **[V2-DEFECT-01](#v2-defect-01-shift-templates-cta-button-mislabeled-create-work-plan)** | `P2 - High` | SHIFT & ROTATION | Action button on Shift Templates tab is mislabeled 'Create Work Plan' instead of 'Create Shift Template' | [Actual Button (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_mislabeled_button.png) | [Expected Figma Action (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_figma_action.png) |
| **[V2-DEFECT-02](#v2-defect-02-work-plan-creation-missing-inline-attendance-policy-selectors)** | `P2 - High` | SHIFT & ROTATION | Work Plan creation wizard omits inline attendance policy selectors (Grace Period, OT, Break) prescribed in Figma V2 | [Actual Missing Policy (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_policy_linkage.png) | [Expected Policy Linkage (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_policy_linkage.png) |
| **[V2-DEFECT-03](#v2-defect-03-company-ws-isolated-under-organization-module)** | `P3 - Medium` | COMPANY WS | Company WS is isolated under separate Organization module instead of being the unified root of Scheduler & Policy | [Actual Company WS](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_01_company_ws.png) | Unified Company WS root in Scheduler module |
| **[V2-DEFECT-04](#v2-defect-04-holiday-date-boundary-validation-missing-end-date--start-date-permitted)** | `P2 - High` | POLICY & SETTINGS | Add Holiday modal missing mandatory asterisks (*); date picker permits End Date preceding Start Date without client boundary check | [Actual Holidays](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_04_holidays.png) | Figma Holiday validation & date bounds rule |
| **[V2-DEFECT-05](#v2-defect-05-global-arabic-rtl-layout-direction-failure)** | `P2 - High` | Global Localization | Arabic culture translates strings but fails to switch html dir to 'rtl' (retains dir='ltr' lang='en'); navigation sidebar remains pinned to left | [Actual Arabic (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_ltr_sidebar.png) | Figma V2 RTL Layout Spec (Right-pinned sidebar) |

---

## 2. Red-Line Annotated Defect Details

```
================================================================================
DEFECT ID: CRIT-DEFECT-01
================================================================================
```
### CRIT-DEFECT-01: Company Switch Crash (Attendance 12 White Screen Failure)
- **Module**: Multi-Company Architecture / Shell Navigation
- **Severity**: **P1 - Critical**
- **Description**: Clicking the active company dropdown in the top header and choosing `Attendance 12` issues an API call to `auth8.dev.zoolwork.com`. The auth server returns an HTML 404 Error page (`404 https://auth8.dev.zoolwork.com/Error?httpStatusCode=404`). The Angular frontend attempts to parse this HTML response as JSON, throwing an unhandled exception: `[error] ERROR Unexpected token '<', "<!DOCTYPE "... is not valid JSON`. This destroys the Angular `<app-root>` component tree, resulting in an immediate blank white screen (`body inner text length: 0`).
- **Visual Clarification**: The screenshot below is an annotated two-panel composite showing **Step 1** (Live dropdown selecting Attendance 12) and **Step 2** (The white screen DOM crash with the console error details):
  ![Company Switch Crash Composite](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_company_switch_crash.png)
- **Expected Specification**: The company switcher should update the active company context smoothly in application state without triggering unhandled JSON parsing errors or unmounting the DOM.
- **Workaround Found**: Performing a hard page reload (`page.reload()`) restores the UI and activates `Attendance 12`.

---

```
================================================================================
DEFECT ID: V2-DEFECT-01
================================================================================
```
### V2-DEFECT-01: Shift Templates CTA Button Mislabeled "Create Work Plan"
- **Module**: `SHIFT & ROTATION` -> `Regular & Rotation Shift Template`
- **Severity**: **P2 - High**
- **Description**: On the Regular Templates tab (`/attendance/ShiftsRotation?view=templates&tab=regular`), the primary Call-To-Action button is labeled `"Create Work Plan"` instead of `"Create Shift Template"`. Templates and Work Plans are distinct concepts; calling the template creation button "Create Work Plan" confuses users.
- **Actual Screenshot (Red Line Marked)**:
  ![Mislabeled Button Actual](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_mislabeled_button.png)
- **Expected Reference (Red Line Marked)**:
  ![Expected Action](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_figma_action.png)
- **Recommendation**: Change button text to `"Create Shift Template"` (Arabic: `"إنشاء قالب وردية"`).

---

```
================================================================================
DEFECT ID: V2-DEFECT-02
================================================================================
```
### V2-DEFECT-02: Work Plan Creation Missing Inline Attendance Policy Selectors
- **Module**: `SHIFT & ROTATION` -> `Regular & Rotation Work Plan`
- **Severity**: **P2 - High**
- **Description**: In the Figma V2 design, creating a Regular/Rotation Work Plan includes an inline selection step for linked Attendance Policies (Grace Period allowance, Overtime parameters, Break deduction rules). In the live portal, policy attachments are completely omitted from the Work Plan creation step.
- **Actual Screenshot (Red Line Marked)**:
  ![Actual Missing Policy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_policy_linkage.png)
- **Expected Reference (Red Line Marked)**:
  ![Expected Policy Linkage](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_policy_linkage.png)
- **Recommendation**: Add inline policy dropdown selectors to the Work Plan wizard as prescribed in the Figma V2 design.

---

```
================================================================================
DEFECT ID: V2-DEFECT-05
================================================================================
```
### V2-DEFECT-05: Global Arabic RTL Layout Direction Failure
- **Module**: Global Layout / Bi-Lingual Localization
- **Severity**: **P2 - High**
- **Description**: When navigating the application in Arabic (`culture=ar&ui-culture=ar`), the root element remains `<html dir="ltr" lang="en">`. The layout fails to flip to RTL: the sidebar remains pinned to the left, input text alignment is stuck to the left, table columns flow LTR, and calendar chevrons point backwards.
- **Actual Screenshot (Red Line Marked)**:
  ![Arabic LTR Sidebar Defect](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_ltr_sidebar.png)
- **Expected Specification**: Active Arabic culture must toggle the document direction to `dir="rtl"` and mirror the entire application layout (right-pinned sidebar, right-aligned form fields, mirrored tables and navigation chevrons).
- **Recommendation**: In `app.component.ts`, dynamically bind root HTML attributes to active culture: `document.documentElement.dir = isRtl ? 'rtl' : 'ltr'; document.documentElement.lang = currentLang;`

---

## 3. Fresh Data Testing: Company 'Attendance 12' Results

Following a browser reload to bypass the company switcher crash, **Attendance 12** was successfully tested across all 4 modules:

| Module | Fresh State Screenshot | Audit Observations on Attendance 12 |
| :--- | :--- | :--- |
| **COMPANY WS** | [att12_01_company_ws.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_01_company_ws.png) | Fresh empty state correctly displays `"Add a shift for the company"` with `"Add Shift"` button. Matches new Figma canvas. |
| **SHIFT & ROTATION (Templates)** | [att12_02_regular_templates.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_02_regular_templates.png) | Fresh template tab is empty. Primary button `"Create Work Plan"` appears even on the fresh template tab (reproducing **V2-DEFECT-01**). |
| **SHIFT & ROTATION (Work Plans)** | [att12_02_regular_work_plans.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_02_regular_work_plans.png) | Work Plan tab is empty with 0 records. Creation wizard lacks policy attachment selectors (reproducing **V2-DEFECT-02**). |
| **SCHEDULER (Boards)** | [att12_03_scheduler_boards.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_03_scheduler_boards.png) | Fresh Roster Board displays clean empty grid with `"Create Board"` action. |
| **POLICY & SETTINGS (Holidays)** | [att12_04_holidays.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_04_holidays.png) | Holiday list is clean with 0 records. Add Holiday modal lacks mandatory asterisks and permits End Date < Start Date (reproducing **V2-DEFECT-04**). |
"""

    with open(REPORT_MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)

    print(f"Master MD Report updated successfully at: {REPORT_MD_PATH}")

if __name__ == "__main__":
    update()
