# -*- coding: utf-8 -*-
import os
import json
import requests
from confluence_client import ConfluenceClient

PAGE_ID = "1572143107"
SPACE_KEY = "Testing"
REPORT_MD_PATH = r"D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md"

def update():
    print("=== Updating Confluence and MD with New Design Audit Results ===", flush=True)
    client = ConfluenceClient()

    r_ver = client.session.get(f"{client.base_url}/rest/api/content/{PAGE_ID}?expand=version")
    cur_ver = r_ver.json()['version']['number']
    new_ver = cur_ver + 1

    confluence_html = """
    <ac:structured-macro ac:name="info">
        <ac:rich-text-body>
            <p><strong>Attendance 2: New Design Validation &amp; UI Defects Report</strong></p>
            <p><strong>Target Figma Design:</strong> <a href="https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&amp;t=lRVAdq7CqHuEftnQ-1">V2_Scheduler &amp; Policy (Node 3702-97230)</a></p>
            <p><strong>Application Under Test:</strong> <a href="https://sp.dev.zoolwork.com">https://sp.dev.zoolwork.com</a> | <strong>Tenant:</strong> Attendance</p>
            <p><strong>Audited Modules (New Architecture):</strong> COMPANY WS | SHIFT &amp; ROTATION | SCHEDULER | POLICY &amp; SETTINGS</p>
        </ac:rich-text-body>
    </ac:structured-macro>

    <h2>1. Master Defect Quick-Reference Matrix (New Design Architecture)</h2>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white;">Defect ID</th>
                <th style="background-color: #0747A6; color: white;">Severity</th>
                <th style="background-color: #0747A6; color: white;">Target Module</th>
                <th style="background-color: #0747A6; color: white;">Defect Description</th>
                <th style="background-color: #0747A6; color: white;">Actual Screenshot</th>
                <th style="background-color: #0747A6; color: white;">Figma V2 Reference</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>V2-DEFECT-01</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>SHIFT &amp; ROTATION</td>
                <td>Primary CTA button on Regular Templates tab is mislabeled 'Create Work Plan' instead of 'Create Shift Template'</td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="02_regular_shift_template_tab.png" /></ac:image></td>
                <td>Regular &amp; Rotation Shift Template Spec</td>
            </tr>
            <tr>
                <td><strong>V2-DEFECT-02</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>SHIFT &amp; ROTATION</td>
                <td>Work Plan creation wizard omits inline attendance policy selectors (Grace Period, OT, Break) prescribed in Figma V2</td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="02_regular_work_plan_tab.png" /></ac:image></td>
                <td>Regular &amp; Rotation Work Plan Spec</td>
            </tr>
            <tr>
                <td><strong>V2-DEFECT-03</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
                <td>COMPANY WS</td>
                <td>Company WS is isolated under separate Organization module instead of being the unified entry point for Attendance &amp; Scheduler</td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="01_company_ws_main.png" /></ac:image></td>
                <td>COMPANY WS -&gt; Shift Template</td>
            </tr>
            <tr>
                <td><strong>V2-DEFECT-04</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>POLICY &amp; SETTINGS</td>
                <td>Configuration landing page lacks unified Policy &amp; Settings views; Grace Period, Overtime, and Break policies are detached</td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="04_configuration_landing.png" /></ac:image></td>
                <td>POLICY &amp; SETTINGS Spec</td>
            </tr>
            <tr>
                <td><strong>V2-DEFECT-05</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>POLICY &amp; SETTINGS</td>
                <td>Add Holiday modal missing mandatory asterisks (*) on Name/Type; permits End Date preceding Start Date without client validation</td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="04_holidays_page.png" /></ac:image></td>
                <td>Holiday Configuration Spec</td>
            </tr>
            <tr>
                <td><strong>V2-DEFECT-06</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>Global App Frame / Localization</td>
                <td>Arabic culture translates strings but fails to switch html dir to 'rtl' (remains dir='ltr' lang='en'); entire portal layout remains Left-to-Right</td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="05_arabic_dashboard.png" /></ac:image></td>
                <td>V2 Bi-Lingual RTL Specification</td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h2>2. Detailed Module Audit Reports (Figma V2 vs. Live Front-End)</h2>

    <h3>MODULE 1: COMPANY WS (Shift Template)</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white; width: 50%;">Actual Front-End Implementation</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Figma V2 Specification Analysis</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="01_company_ws_main.png" /></ac:image>
                    <p><em>URL: /organization/company-schedule/work-schedule</em></p>
                    <p><strong>Findings:</strong> The empty state correctly renders <code>"Add a shift for the company"</code> with button <code>"Add Shift"</code>, aligning with the new Figma canvas. However, this configuration is separated under the Organization module rather than integrated as the root of Scheduler &amp; Policy.</p>
                </td>
                <td style="vertical-align: top;">
                    <p><strong>Figma Design Reference:</strong> <code>COMPANY WS -&gt; Shift Template</code></p>
                    <p><strong>Architectural Intent:</strong> Establishes the company-wide default baseline for working days (Sun-Thu), core hours, and break parameters. Live empty state matches text, but portal navigation requires unification.</p>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>MODULE 2: SHIFT &amp; ROTATION</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white; width: 50%;">Regular Shift Templates Tab</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Work Plans Tab (Missing Policy Link)</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="02_regular_shift_template_tab.png" /></ac:image>
                    <p><strong>Defect V2-DEFECT-01:</strong> Primary CTA button is labeled <code>"Create Work Plan"</code> on the Templates tab, causing severe UX confusion.</p>
                </td>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="02_regular_work_plan_tab.png" /></ac:image>
                    <p><strong>Defect V2-DEFECT-02:</strong> Work Plan creation wizard does not offer inline selection for linked Attendance Policies (Grace Period, Overtime, Break rules).</p>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>MODULE 3: SCHEDULER</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white; width: 50%;">Scheduler Overview</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Roster Boards Grid View</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="03_scheduler_overview_tab.png" /></ac:image>
                    <p><em>URL: /attendance/Scheduler?tab=overview</em></p>
                    <p>Shows active boards summary, shifts count, and employee allocation metrics.</p>
                </td>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="03_scheduler_boards_grid.png" /></ac:image>
                    <p><em>URL: /attendance/Scheduler?tab=boards</em></p>
                    <p>Roster Board matrix requires dropdown board selection before rendering employee calendar rows. Empty state lacks guided call-to-action.</p>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>MODULE 4: POLICY &amp; SETTINGS</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white; width: 50%;">Configuration Landing Page</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Holiday Calendar Management</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="04_configuration_landing.png" /></ac:image>
                    <p><strong>Defect V2-DEFECT-04:</strong> Landing page only exposes Holidays. Dedicated sub-views for Policy (Grace, OT, Break) and Settings are missing.</p>
                </td>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="04_holidays_page.png" /></ac:image>
                    <p><strong>Defect V2-DEFECT-05:</strong> Add Holiday modal lacks mandatory asterisks (*) on Name/Type; allows selecting End Date &lt; Start Date without boundary guard.</p>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>GLOBAL BI-LINGUAL &amp; ARABIC LOCALIZATION AUDIT</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #DE350B; color: white; width: 50%;">Actual Arabic Layout (Broken LTR)</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Arabic Shift Templates View</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="05_arabic_dashboard.png" /></ac:image>
                    <p><strong>Defect V2-DEFECT-06:</strong> Document root remains <code>&lt;html dir="ltr" lang="en"&gt;</code> even when Arabic is selected. Navigation sidebar remains pinned to the left.</p>
                </td>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="05_arabic_shifts_regular.png" /></ac:image>
                    <p>Arabic translated strings render inside a left-to-right table container, causing misaligned cell borders and reversed chevron icons.</p>
                </td>
            </tr>
        </tbody>
    </table>
    """

    update_payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects Report - V2 Scheduler & Policy",
        "space": {"key": SPACE_KEY},
        "version": {
            "number": new_ver,
            "message": "Updated with audit results against new design V2_Scheduler & Policy"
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

    # 2. Write Local Markdown Report
    md_content = r"""# Attendance 2: UI Defects Report (New Design: V2_Scheduler & Policy)

**Figma Design Reference**: [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Scope**: 4 Target Groups (`COMPANY WS`, `SHIFT & ROTATION`, `SCHEDULER`, `POLICY & SETTINGS`)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v3.0  

---

## 1. Master Defect Quick-Reference Matrix

| Defect ID | Severity | Target Module | Defect Summary | Actual Screenshot | Expected Specification |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[V2-DEFECT-01](#v2-defect-01-shift--rotation-button-mislabeled-create-work-plan-on-templates-tab)** | `P2 - High` | SHIFT & ROTATION | Primary CTA button on Regular Templates tab is mislabeled 'Create Work Plan' instead of 'Create Shift Template' | [Actual Templates Tab](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/02_regular_shift_template_tab.png) | Regular & Rotation Shift Template Spec |
| **[V2-DEFECT-02](#v2-defect-02-work-plan-wizard-missing-inline-attendance-policy-linkages)** | `P2 - High` | SHIFT & ROTATION | Work Plan creation wizard omits inline attendance policy selectors (Grace Period, OT, Break) prescribed in Figma V2 | [Actual Work Plan Tab](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/02_regular_work_plan_tab.png) | Regular & Rotation Work Plan Spec |
| **[V2-DEFECT-03](#v2-defect-03-company-ws-isolated-under-organization-module)** | `P3 - Medium` | COMPANY WS | Company WS is isolated under separate Organization module instead of being the unified entry point for Attendance & Scheduler | [Actual Company WS](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/01_company_ws_main.png) | COMPANY WS -> Shift Template |
| **[V2-DEFECT-04](#v2-defect-04-policy--settings-architecture-gap-detached-policy-configuration)** | `P2 - High` | POLICY & SETTINGS | Configuration landing page lacks unified Policy & Settings views; Grace Period, Overtime, and Break policies are detached | [Actual Configuration](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/04_configuration_landing.png) | POLICY & SETTINGS Spec |
| **[V2-DEFECT-05](#v2-defect-05-holiday-date-boundary-validation-missing-end-date--start-date-permitted)** | `P2 - High` | POLICY & SETTINGS | Add Holiday modal missing mandatory asterisks (*) on Name/Type; permits End Date preceding Start Date without client validation | [Actual Holidays Page](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/04_holidays_page.png) | Holiday Configuration Spec |
| **[V2-DEFECT-06](#v2-defect-06-global-arabic-layout-direction-failure-html-dirltr-retained)** | `P2 - High` | Global Layout / Localization | Arabic culture translates strings but fails to switch html dir to 'rtl' (remains dir='ltr' lang='en'); entire portal layout remains Left-to-Right | [Actual Arabic Dashboard](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/05_arabic_dashboard.png) | V2 Bi-Lingual RTL Specification |

---

## 2. Detailed Defect Reports for the New Design Architecture

```
================================================================================
DEFECT ID: V2-DEFECT-01
================================================================================
```
### V2-DEFECT-01: Shift & Rotation: Button Mislabeled "Create Work Plan" on Templates Tab
- **Module**: `SHIFT & ROTATION` -> `Regular & Rotation Shift Template`
- **Severity**: **P2 - High**
- **Description**: On `/attendance/ShiftsRotation?view=templates&tab=regular`, the primary Call-To-Action (CTA) button is labeled `"Create Work Plan"` instead of `"Create Shift Template"`. Templates and Work Plans are distinct architectural entities (a Work Plan attaches a Template to a location and policies). Having a button called "Create Work Plan" sitting on the "Templates" tab confuses users and breaks UX predictability.
- **Actual Screenshot**:
  ![Regular Templates Tab](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/02_regular_shift_template_tab.png)
- **Expected Specification**: The button on the Shift Templates tab should be labeled `"Create Shift Template"` (Arabic: `"إنشاء قالب وردية"`).
- **Recommendation**: Update the button label in the template view component to `"Create Shift Template"`.

---

```
================================================================================
DEFECT ID: V2-DEFECT-02
================================================================================
```
### V2-DEFECT-02: Work Plan Wizard Missing Inline Attendance Policy Linkages
- **Module**: `SHIFT & ROTATION` -> `Regular & Rotation Work Plan`
- **Severity**: **P2 - High**
- **Description**: In the Figma V2 design, creating a Regular/Rotation Work Plan includes an inline selection step for linked Attendance Policies (Grace Period allowance, Overtime parameters, Break deduction rules). In the live portal, the Work Plan creation step omits policy attachments, requiring separate detached configuration.
- **Actual Screenshot**:
  ![Work Plan Tab](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/02_regular_work_plan_tab.png)
- **Expected Specification**: The Work Plan creation modal should provide dropdown selectors to bind:
  1. Grace Period Policy
  2. Overtime Policy
  3. Break Deduction Policy
- **Recommendation**: Add inline policy dropdown selectors to the Work Plan wizard as prescribed in the Figma V2 design.

---

```
================================================================================
DEFECT ID: V2-DEFECT-03
================================================================================
```
### V2-DEFECT-03: Company WS Isolated Under Organization Module
- **Module**: `COMPANY WS` -> `Shift Template`
- **Severity**: **P3 - Medium**
- **Description**: In the new Figma design, `COMPANY WS` is the first-class root group of the Scheduler & Policy hierarchy. In the live portal, the user must navigate away from Attendance to the separate Organization module (`/organization/company-schedule/work-schedule`) to configure it. Inside the Attendance portal, it only shows a static notification banner.
- **Actual Screenshot**:
  ![Company WS Screen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/01_company_ws_main.png)
- **Expected Specification**: Company Work Schedule should be accessible directly as the root setup step in the Scheduler & Policy module.
- **Recommendation**: Provide a unified navigation link to Company Work Schedule directly within the Attendance & Scheduler menu.

---

```
================================================================================
DEFECT ID: V2-DEFECT-04
================================================================================
```
### V2-DEFECT-04: Policy & Settings Architecture Gap: Detached Policy Configuration
- **Module**: `POLICY & SETTINGS` -> `Policy & Settings`
- **Severity**: **P2 - High**
- **Description**: In the new Figma design, `POLICY & SETTINGS` is a unified top-level section housing `Policy` (Grace Period, Overtime, Break) and `Settings`. In the live portal at `/attendance/Configuration`, only `Holidays` is prominent; attendance policies are detached and lack dedicated configuration pages.
- **Actual Screenshot**:
  ![Configuration Landing](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/04_configuration_landing.png)
- **Expected Specification**: A centralized Policy & Settings dashboard allowing direct configuration of Grace Period rules, Overtime policies, Break deductions, and global attendance settings.
- **Recommendation**: Implement dedicated policy management views under Configuration matching the Figma `POLICY & SETTINGS` layout.

---

```
================================================================================
DEFECT ID: V2-DEFECT-05
================================================================================
```
### V2-DEFECT-05: Holiday Date Boundary Validation Missing (End Date < Start Date Permitted)
- **Module**: `POLICY & SETTINGS` -> `Holidays`
- **Severity**: **P2 - High**
- **Description**: In `/attendance/Configuration/holidays`, the "Add Holiday" modal permits users to select an End Date earlier than the Start Date without client-side disabling. Submitting this triggers server-side errors rather than inline validation. Additionally, mandatory red asterisks (`*`) are missing from English Holiday Name and Holiday Type.
- **Actual Screenshot**:
  ![Holidays Page](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/04_holidays_page.png)
- **Expected Specification**: The End Date calendar picker should disable all dates prior to the selected Start Date (`[minDate]="startDate"`). Mandatory fields must have visible asterisks.
- **Recommendation**: Add client-side date boundary validation and display mandatory asterisks on required fields.

---

```
================================================================================
DEFECT ID: V2-DEFECT-06
================================================================================
```
### V2-DEFECT-06: Global Arabic Layout Direction Failure (`<html dir="ltr">` Retained)
- **Module**: `Global Layout / Bi-Lingual Localization`
- **Severity**: **P2 - High**
- **Description**: When navigating the application in Arabic (`culture=ar&ui-culture=ar`), the root element remains `<html dir="ltr" lang="en">`. The layout fails to flip to RTL: the sidebar remains pinned to the left, input text alignment is stuck to the left, table columns flow LTR, and calendar chevrons point backwards.
- **Actual Screenshot**:
  ![Arabic Dashboard](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/05_arabic_dashboard.png)  
  *(Regular Shifts Arabic: [05_arabic_shifts_regular.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/05_arabic_shifts_regular.png))*  
  *(Scheduler Arabic: [05_arabic_scheduler_boards.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_scheduler_policy/05_arabic_scheduler_boards.png))*
- **Expected Specification**: Active Arabic culture must toggle the document direction to `dir="rtl"` and mirror the entire application layout (right-pinned sidebar, right-aligned form fields, mirrored tables and navigation chevrons).
- **Recommendation**: In `app.component.ts`, dynamically bind root HTML attributes to active culture: `document.documentElement.dir = isRtl ? 'rtl' : 'ltr'; document.documentElement.lang = currentLang;`
"""

    with open(REPORT_MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)

    print(f"Master MD Report updated successfully at: {REPORT_MD_PATH}")

if __name__ == "__main__":
    update()
