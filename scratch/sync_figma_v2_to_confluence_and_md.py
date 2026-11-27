# -*- coding: utf-8 -*-
import os
import json
import requests
from confluence_client import ConfluenceClient

PAGE_ID = "1572143107"
SPACE_KEY = "Testing"
REPORT_MD_PATH = r"D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md"

def update():
    print("=== Synchronizing 4 Target Modules to Confluence and MD ===", flush=True)
    client = ConfluenceClient()

    r_ver = client.session.get(f"{client.base_url}/rest/api/content/{PAGE_ID}?expand=version")
    cur_ver = r_ver.json()['version']['number']
    new_ver = cur_ver + 1

    confluence_html = """
    <ac:structured-macro ac:name="info">
        <ac:rich-text-body>
            <p><strong>Attendance 2: Figma V2 Design Validation &amp; English/Arabic Localization Audit</strong></p>
            <p><strong>Figma Design:</strong> <a href="https://www.figma.com/design/7CST636MN3fgxhnCk2qRlT/V2_Attendance?node-id=109-2854">V2_Attendance (Node 109-2854)</a></p>
            <p><strong>Application:</strong> <a href="https://sp.dev.zoolwork.com">https://sp.dev.zoolwork.com</a> | <strong>Tenant:</strong> Attendance</p>
            <p><strong>Audited Scope (4 Modules):</strong> Company WT | Regular WT &amp; Work Plan | Roster WT &amp; Work Plan | Holiday - Company &amp; Location</p>
        </ac:rich-text-body>
    </ac:structured-macro>

    <h2>1. Executive Summary &amp; Defect Metrics</h2>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white;">Defect ID</th>
                <th style="background-color: #0747A6; color: white;">Severity</th>
                <th style="background-color: #0747A6; color: white;">Target Module</th>
                <th style="background-color: #0747A6; color: white;">Defect Description</th>
                <th style="background-color: #0747A6; color: white;">Actual Screenshot</th>
                <th style="background-color: #0747A6; color: white;">Expected Reference</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>UI-DEFECT-01</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>Company WT</td>
                <td>Company Default Work Template misplaced under ShiftsRotation subtab instead of Configuration; 7-day schedule grid sequence inverted in Arabic</td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="v2_company_wt_detail_en.png" /></ac:image></td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="expected_fixed_schedule_grid.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-02</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>Regular WT &amp; Plan</td>
                <td>Creation form missing inline attendance policy selectors (Grace Period, OT, Break) defined in Figma; Arabic inputs suffer left-pinned text alignment</td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="v2_create_regular_wt_modal_ar.png" /></ac:image></td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="expected_fixed_schedule_grid.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-03</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
                <td>Roster WT &amp; Plan</td>
                <td>Sidebar 'Scheduler' link routes to ShiftsRotation instead of Roster Board Planner; Leaks raw English string 'Scheduler' in Arabic navigation</td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="04_scheduler_main.png" /></ac:image></td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="ui_scheduler_overview_tab.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-04</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>Holiday - Company &amp; Location</td>
                <td>Add Holiday modal missing mandatory asterisks (*), permits End Date preceding Start Date, and renders English month abbreviations in Arabic mode</td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="v2_05_holidays_en.png" /></ac:image></td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="expected_holiday_calendar_dropdown.png" /></ac:image></td>
            </tr>
            <tr>
                <td><strong>UI-DEFECT-05</strong></td>
                <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
                <td>Global App Frame / Localization</td>
                <td>Arabic culture fails to switch document direction to dir="rtl"; entire Arabic UI is forced into Left-to-Right orientation with left-pinned sidebar</td>
                <td><ac:image ac:width="170"><ri:attachment ri:filename="arabic_02_dashboard.png" /></ac:image></td>
                <td>Figma V2_Attendance RTL Design</td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h2>2. Detailed Module Audits (Figma UX vs. Live Implementation)</h2>

    <h3>MODULE 1: COMPANY WT (Company Default Work Template)</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white; width: 50%;">English Live State</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Arabic Live State (RTL Defect)</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="v2_company_wt_detail_en.png" /></ac:image>
                    <p><em>URL: /attendance/ShiftsRotation?view=templates&amp;tab=regular</em></p>
                    <p><strong>Audit Finding:</strong> Renders 'Company Work Template Has Been Updated' banner and 'Apply Latest Company WT' button. However, it is misplaced under ShiftsRotation instead of Configuration.</p>
                </td>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="v2_company_wt_detail_ar.png" /></ac:image>
                    <p><em>Arabic Session View</em></p>
                    <p><strong>Localization Defect:</strong> The weekly schedule sequence flows LTR instead of RTL. Action button lacks full Arabic translation key on initial render.</p>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>MODULE 2: REGULAR WT CREATION &amp; WORK PLAN</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white; width: 50%;">English Live State</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Arabic Live State</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="v2_01_templates_tab_en.png" /></ac:image>
                    <p><em>Templates tab in English</em></p>
                    <p><strong>UX Defect:</strong> Figma specifies inline policy linkage (Grace Period, OT, Break) directly in the work plan assignment wizard. In live UI, policy attachments are absent from this creation step.</p>
                </td>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="v2_create_regular_wt_modal_ar.png" /></ac:image>
                    <p><em>Create Modal in Arabic</em></p>
                    <p><strong>Localization Defect:</strong> Action button is translated to 'إنشاء خطة عمل', but form input text alignment is pinned to the left due to missing dir="rtl".</p>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>MODULE 3: ROSTER WT CREATION &amp; WORK PLAN</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white; width: 50%;">Roster Boards Live State</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Sidebar Routing Defect</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="v2_04_scheduler_boards_en.png" /></ac:image>
                    <p><em>Direct URL: /attendance/Scheduler?tab=boards</em></p>
                    <p><strong>Audit Finding:</strong> Empty state correctly reads 'No boards yet — Create your first board'.</p>
                </td>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="04_scheduler_main.png" /></ac:image>
                    <p><em>Sidebar Navigation Misroute</em></p>
                    <p><strong>UX Defect:</strong> Clicking 'Scheduler' (Dn_3_30) in sidebar incorrectly navigates to ShiftsRotation overview instead of this Scheduler Boards Planner.</p>
                </td>
            </tr>
        </tbody>
    </table>

    <hr/>

    <h3>MODULE 4: HOLIDAY – COMPANY &amp; LOCATION</h3>
    <table>
        <thead>
            <tr>
                <th style="background-color: #0747A6; color: white; width: 50%;">Holiday Calendar English</th>
                <th style="background-color: #00875A; color: white; width: 50%;">Holiday Calendar Arabic</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="v2_05_holidays_en.png" /></ac:image>
                    <p><em>URL: /attendance/Configuration/holidays</em></p>
                    <p><strong>Validation Defect:</strong> Missing mandatory asterisks (*) on Holiday Name and Type; End Date picker allows selecting dates prior to Start Date without client-side prevention.</p>
                </td>
                <td style="vertical-align: top;">
                    <ac:image ac:width="460"><ri:attachment ri:filename="arabic_05_holidays.png" /></ac:image>
                    <p><em>Arabic Holiday Calendar View</em></p>
                    <p><strong>Localization Defect:</strong> Table headers aligned left; Date picker popup retains English month abbreviations ('Jan, Feb, Mar') in Arabic culture.</p>
                </td>
            </tr>
        </tbody>
    </table>
    """

    update_payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects Report - Figma V2 & Bi-Lingual Localization",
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
    else:
        print(f"Failed to update Confluence: {up_res.status_code} - {up_res.text}", flush=True)

    # 2. Write Markdown Report
    md_content = r"""# Attendance 2: Figma V2 Design Validation & English/Arabic Localization Audit Report

**Figma Design Reference**: [`V2_Attendance` (Node 109-2854)](https://www.figma.com/design/7CST636MN3fgxhnCk2qRlT/V2_Attendance?node-id=109-2854)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Scope**: 4 Confirmed Modules (Excluding Payroll Attendance)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v2.1  

---

## 1. Master UI & Localization Defect Quick-Reference Matrix

| Defect ID | Severity | Target Module | Defect Summary | Actual Screenshot | Expected Reference |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[UI-DEFECT-01](#ui-defect-01-company-wt-misplacement--inverted-arabic-sequence)** | `P2 - High` | Company WT | Company Default Work Template misplaced under ShiftsRotation subtab instead of Configuration; 7-day schedule grid sequence inverted in Arabic | [Actual Company WT](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_company_wt_detail_en.png) | [Expected Fixed Schedule Grid](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/expected_fixed_schedule_grid.png) |
| **[UI-DEFECT-02](#ui-defect-02-regular-wt--plan-missing-inline-policy-linkages)** | `P2 - High` | Regular WT & Plan | Creation form missing inline attendance policy selectors (Grace Period, OT, Break) defined in Figma; Arabic inputs suffer left-pinned text alignment | [Actual Create Modal](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_create_regular_wt_modal_ar.png) | [Expected Fixed Schedule Grid](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/expected_fixed_schedule_grid.png) |
| **[UI-DEFECT-03](#ui-defect-03-roster-wt--scheduler-sidebar-misrouting)** | `P3 - Medium` | Roster WT & Plan | Sidebar 'Scheduler' link routes to ShiftsRotation instead of Roster Board Planner; Leaks raw English string 'Scheduler' in Arabic navigation | [Actual Misrouted Scheduler](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/04_scheduler_main.png) | [Expected Scheduler Board](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/ui_scheduler_overview_tab.png) |
| **[UI-DEFECT-04](#ui-defect-04-holiday-calendar-missing-mandatory-asterisks--date-boundary-guard)** | `P2 - High` | Holiday - Company & Location | Add Holiday modal missing mandatory asterisks (*), permits End Date preceding Start Date, and renders English month abbreviations in Arabic mode | [Actual Holiday Calendar](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_05_holidays_en.png) | [Expected Holiday Dropdown](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/expected_holiday_calendar_dropdown.png) |
| **[UI-DEFECT-05](#ui-defect-05-global-arabic-rtl-direction-failure)** | `P2 - High` | Global App Frame / Localization | Arabic culture fails to switch document direction to `dir="rtl"`; entire Arabic UI is forced into Left-to-Right orientation with left-pinned sidebar | [Actual Arabic Dashboard](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_02_dashboard.png) | [Figma V2_Attendance RTL Spec](https://www.figma.com/design/7CST636MN3fgxhnCk2qRlT/V2_Attendance?node-id=109-2854) |

---

## 2. Detailed Defect Reports for the 4 Target Modules

```
================================================================================
DEFECT ID: UI-DEFECT-01
================================================================================
```
### UI-DEFECT-01: Company WT Misplacement & Inverted Arabic Sequence
- **Module**: Company WT (Company Default Work Template)
- **Severity**: **P2 - High**
- **Description**: In the Figma design (`V2_Attendance`), Company Default Work Template is a top-level configuration item. In the live portal, it is misplaced under `Shifts & Rotation -> Templates -> Regular` (`/attendance/ShiftsRotation?view=templates&tab=regular`). When rendered in Arabic, the weekly 7-day schedule grid sequence flows Left-to-Right instead of Right-to-Left, and the action button lacks full Arabic translation.
- **Actual Screenshot**:
  ![Company WT English](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_company_wt_detail_en.png)
  *(Arabic View: [v2_company_wt_detail_ar.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_company_wt_detail_ar.png))*
- **Expected Reference**:
  ![Expected Schedule Grid](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/expected_fixed_schedule_grid.png)
- **Recommendation**: Relocate the Company Default Work Schedule card to the Configuration portal; apply dynamic RTL flow to the 7-day schedule matrix in Arabic mode.

---

```
================================================================================
DEFECT ID: UI-DEFECT-02
================================================================================
```
### UI-DEFECT-02: Regular WT & Plan Missing Inline Policy Linkages
- **Module**: Regular WT Creation & Work Plan
- **Severity**: **P2 - High**
- **Description**: In Figma UX design, creating a Regular Work Plan includes an inline selection step for linked Attendance Policies (Grace Period allowance, Overtime parameters, Break deduction rules). In the live UI, the creation wizard omits policy attachments. Furthermore, in Arabic mode, input text boxes have cursor and placeholder pinned to the left margin due to missing `dir="rtl"` styling.
- **Actual Screenshot**:
  ![Regular WT Arabic Modal](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_create_regular_wt_modal_ar.png)
  *(Templates Tab English: [v2_01_templates_tab_en.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_01_templates_tab_en.png))*
- **Expected Reference**:
  ![Expected Regular Plan Spec](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/expected_fixed_schedule_grid.png)
- **Recommendation**: Add inline policy dropdown selectors to the Work Plan wizard as prescribed in the Figma design; set container-level RTL on modal forms.

---

```
================================================================================
DEFECT ID: UI-DEFECT-03
================================================================================
```
### UI-DEFECT-03: Roster WT & Scheduler Sidebar Misrouting
- **Module**: Roster WT Creation & Work Plan
- **Severity**: **P3 - Medium**
- **Description**: Clicking the `Scheduler` menu link (`Dn_3_30`) in the left sidebar routes to `/attendance/ShiftsRotation?view=overview` instead of the Scheduler Board Planner (`/attendance/Scheduler?tab=overview`). Direct URL access is required to reach Roster Boards (`tab=boards`). In Arabic mode, the sidebar item leaks the untranslated English string `Scheduler` on initial load.
- **Actual Screenshot**:
  ![Misrouted Scheduler Screen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/04_scheduler_main.png)
- **Expected Reference**:
  ![Expected Scheduler Board](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/ui_scheduler_overview_tab.png)
- **Recommendation**: Update sidebar `routerLink` for `Scheduler` to point directly to `/attendance/Scheduler`; pre-load Arabic translation key `المجدول` in `ar.json`.

---

```
================================================================================
DEFECT ID: UI-DEFECT-04
================================================================================
```
### UI-DEFECT-04: Holiday Calendar Missing Mandatory Asterisks & Date Boundary Guard
- **Module**: Holiday – Company & Location
- **Severity**: **P2 - High**
- **Description**: On `/attendance/Configuration/holidays`, the "Add Holiday" modal lacks mandatory red asterisks (`*`) on English Holiday Name and Holiday Type. The date pickers do not enforce client-side date boundary rules, allowing selection of an End Date earlier than the Start Date. In Arabic mode, calendar popups display English month abbreviations (`Jan, Feb, Mar`) and table headers remain left-aligned.
- **Actual Screenshot**:
  ![Holiday English Page](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/v2_05_holidays_en.png)
  *(Arabic View: [arabic_05_holidays.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_05_holidays.png))*
- **Expected Reference**:
  ![Expected Holiday Dropdown](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/expected_holiday_calendar_dropdown.png)
- **Recommendation**: Add mandatory asterisks (`*`); bind `[minDate]="startDate"` on End Date calendar; localize calendar month names in Arabic.

---

```
================================================================================
DEFECT ID: UI-DEFECT-05
================================================================================
```
### UI-DEFECT-05: Global Arabic RTL Direction Failure
- **Module**: Global App Frame / Localization
- **Severity**: **P2 - High**
- **Description**: Setting the application culture to Arabic (`.AspNetCore.Culture = c=ar|uic=ar`, `currentLanguage = ar`) translates text strings, but fails to switch the document root to `dir="rtl"`. The root remains `<html dir="ltr" lang="en">`, forcing the entire Arabic user interface into a Left-to-Right layout where the sidebar is pinned to the left, text is left-aligned, and navigational arrows point backwards.
- **Actual Screenshot**:
  ![Arabic Dashboard LTR](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_02_dashboard.png)
- **Expected Reference**:
  Figma `V2_Attendance` RTL Layout Specifications (right-pinned sidebar, right-aligned text, mirrored breadcrumbs).
- **Recommendation**: Bind document root direction to active session language: `document.documentElement.dir = isRtl ? 'rtl' : 'ltr'; document.documentElement.lang = currentLang;`
"""

    with open(REPORT_MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)

    print(f"Master MD Report updated successfully at: {REPORT_MD_PATH}")

if __name__ == "__main__":
    update()
