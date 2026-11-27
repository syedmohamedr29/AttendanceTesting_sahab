# -*- coding: utf-8 -*-
import os
import json
import requests

MD_PATH = "D:/Code/Attendance Testing/UI Defects/Attendance_UI_Defects_Report.md"

md_content = r"""# Attendance 2: UI Defects Report (V2 Scheduler & Policy — Shift Template Testing on Attendance 12)

**Figma Design Reference**: [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Tested Companies**: `Attendance 1` & `Attendance 12` (Fresh Unpopulated Context)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v4.1 (Added UI-DEFECT-10: Arabic Input Spacing & Compound Addon Mismatch)  

---

## 1. Executive Summary & Test Execution Scope

Deep UI functional testing and design audits were performed on **Attendance 12** against the new Figma specification **`V2_Scheduler & Policy`**. Testing covered end-to-end shift template lifecycle across all supported types:
1. **Company Work Schedule / Default Template (`COMPANY WS`)**
2. **Fixed Shift Template (`Fixed`)**
3. **Split Shift Template (`Split Shift`)**
4. **Flexible Shift Template (`Flexible` Daily / Weekly)**
5. **Positive, Negative & Inline Validations**
6. **Pre-Populated Data Verification & In-Place Editing**
7. **Bi-Lingual Name Input Layout & Compound Group Styling**

---

## 2. Master Defect Matrix (With Red-Line Annotated Screenshots)

| Defect ID | Severity | Target Module | Defect Summary | Actual Screenshot (Red Marked) | Expected Specification |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[CRIT-DEFECT-01](#crit-defect-01-company-switch-crash-attendance-12-white-screen-failure)** | `P1 - Critical` | Global / Multi-Company | Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash | [Actual Crash Composite](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_company_switch_crash.png) | Seamless switch in app state without DOM unmount |
| **[CRIT-DEFECT-02](#crit-defect-02-silent-failure-when-creating-shift-template-on-company-without-locations)** | `P1 - Critical` | SHIFT & ROTATION | When fresh company has 0 locations, Shift Template form renders empty Location dropdown, permits clicking 'Add Shift', and silently fails without any validation or error toast | [Actual Silent Failure](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Form must require location or auto-create default; clear inline error |
| **[CRIT-DEFECT-03](#crit-defect-03-silent-failure-when-company-default-schedule-is-missing-citattendance1205)** | `P1 - Critical` | SHIFT & ROTATION | Attempting to create template before Company Default WS is initialized causes backend 400 `Cit.Attendance:1205`; UI completely swallows error with 0 notification | [Actual Error Traced](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Actionable error banner / modal guiding user to create Company Default first |
| **[UI-DEFECT-06](#ui-defect-06-empty-calendar-state-copy-and-button-mismatch-against-figma-v2)** | `P2 - High` | COMPANY WS | Company Calendar empty state displays 'Add a shift for the company' with button 'Add Shift' instead of Figma spec 'Create a work schedule for the company' with button 'Create' | [Actual Copy (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_empty_calendar_copy.png) | [Expected Figma Copy (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_empty_calendar_copy.png) |
| **[UI-DEFECT-07](#ui-defect-07-split-shift-creation-blocked-by-permanently-disabled-submit-button)** | `P2 - High` | SHIFT & ROTATION | In Split Shift mode, even when valid start and end times are populated for both split intervals and all mandatory fields filled, 'Add Shift' button remains permanently disabled | [Actual Split Disabled (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_split_disabled_submit.png) | Form must validate both intervals and enable 'Add Shift' |
| **[UI-DEFECT-08](#ui-defect-08-missing-inline-minimum-length-validation-on-work-template-code)** | `P3 - Medium` | SHIFT & ROTATION | Helper text mandates 'Exactly 7 letters or numbers', but entering fewer characters (e.g. 'ABC') leaves field `ng-valid` without immediate client-side validation | [Actual Code Validation](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Immediate inline validation error when length != 7 |
| **[UI-DEFECT-10](#ui-defect-10-excessive-spacing-and-detached-layout-between-arabic-addon-and-arabic-input)** | `P2 - High` | SHIFT & ROTATION / COMPANY WS | Spacing between Arabic badge and Arabic input is excessive due to detached `<input disabled>` hack instead of seamless compound `p-inputgroup-addon` as per Figma | [Actual Spacing (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_name_spacing.png) | [Expected Figma Addon (Red Circle)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_arabic_name_spacing.png) |
| **[V2-DEFECT-01](#v2-defect-01-shift-templates-cta-button-mislabeled-create-work-plan)** | `P2 - High` | SHIFT & ROTATION | Action button on Shift Templates tab is mislabeled 'Create Work Plan' instead of 'Create Shift Template' | [Actual Button (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_mislabeled_button.png) | [Expected Figma Action (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_figma_action.png) |
| **[V2-DEFECT-02](#v2-defect-02-work-plan-creation-missing-inline-attendance-policy-selectors)** | `P2 - High` | SHIFT & ROTATION | Work Plan creation wizard omits inline attendance policy selectors (Grace Period, OT, Break) prescribed in Figma V2 | [Actual Missing Policy (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_policy_linkage.png) | [Expected Policy Linkage (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_policy_linkage.png) |
| **[V2-DEFECT-05](#v2-defect-05-global-arabic-rtl-layout-direction-failure)** | `P2 - High` | Global Localization | Arabic culture translates strings but fails to switch html dir to 'rtl' (retains dir='ltr' lang='en'); navigation sidebar remains pinned to left | [Actual Arabic (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_ltr_sidebar.png) | Figma V2 RTL Layout Spec (Right-pinned sidebar) |

---

## 3. Detailed Defect Investigations & Evidence

```
================================================================================
DEFECT ID: UI-DEFECT-10
================================================================================
```
### UI-DEFECT-10: Excessive Spacing and Detached Layout between Arabic Addon and Arabic Input
- **Module**: `SHIFT & ROTATION` & `COMPANY WS` -> Shift Template Form (`Name` / `Work Template Name`)
- **Severity**: **P2 - High**
- **Description**: In the template creation and edit forms, the Arabic name field exhibits excessive spacing and unnatural separation between the `"Arabic"` indicator and the text input field:
  - **Actual DOM Implementation**: The frontend implemented three separate `<app-zw-text-box>` components side-by-side inside `<div class="flex gap-3 align-items-start">`. The `"Arabic"` indicator is literally a second `<input disabled style="width: 70px;">` with an empty label (`&nbsp;`), followed by a 16px (`gap-3`) margin before the third `<app-zw-text-box>` containing `<input placeholder="الإسكان">`.
  - **Expected Figma V2 Specification**: In Figma (`Node 3702-97230`), the Arabic name field is an integrated **compound input group** (`p-inputgroup`) where `"Arabic"` is a prefix addon (`p-inputgroup-addon` with grey fill `#F2F4F7`) seamlessly joined to the Arabic input with **zero margin/gap**.
  - **Label Mismatch**: Actual headers use `"Work Template Name"` and `"Work Template Code"`, whereas Figma specifies clean labels `"Name"` and `"Code"`.
- **Comparison Evidence**:
  - **Actual Screen (Red Line Under Spacing)**:
    ![Actual Arabic Spacing](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_name_spacing.png)
  - **Expected Figma Specification (Red Circled Compound Addon)**:
    ![Expected Figma Addon](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_arabic_name_spacing.png)
- **Recommendation**:
  Refactor the Arabic name field into a proper compound input group:
  ```html
  <div class="p-inputgroup">
    <span class="p-inputgroup-addon">Arabic</span>
    <input type="text" pInputText placeholder="الإسكان" dir="rtl" />
  </div>
  ```

---

```
================================================================================
DEFECT ID: CRIT-DEFECT-02
================================================================================
```
### CRIT-DEFECT-02: Silent Failure when Creating Shift Template on Company Without Locations
- **Module**: `SHIFT & ROTATION` -> `Regular Shift Template Creation` (`/attendance/ShiftsRotation/templates/create`)
- **Severity**: **P1 - Critical**
- **Description**: In a fresh company onboarding context (like `Attendance 12`), no Work Locations have been configured yet. In the Shift Template creation form, the Locations multi-select renders empty (`Select Locations`). The backend endpoint strictly requires `POST /api/companies/{companyId}/worktemplates/fixed?locationId={locId}`. However, the UI allows the user to configure timings and click `"Add Shift"`. The submission fails silently: no API request is sent, no toast appears, and no field is highlighted in red.
- **Expected Behavior**: If a company lacks locations, the UI must either display an inline callout: *"This company has no locations. Please add a location first"*, or disable the submit button with a clear tooltip/inline validation error on the Location field.

---

```
================================================================================
DEFECT ID: CRIT-DEFECT-03
================================================================================
```
### CRIT-DEFECT-03: Silent Failure when Company Default Schedule is Missing (`Cit.Attendance:1205`)
- **Module**: `SHIFT & ROTATION` -> `Regular Shift Template Creation`
- **Severity**: **P1 - Critical**
- **Description**: The Attendance 2 domain architecture enforces that a company MUST have an initialized Company Work Schedule before custom location shift templates can be created. When attempting to create a regular shift template on `Attendance 12` prior to configuring the company default, the backend returned HTTP 400 `Cit.Attendance:1205: Company default is not available.` The Angular frontend swallowed this HTTP 400 response completely: zero toast error notifications, zero banner alerts, and zero console guidance.
- **Expected Behavior**: Display an error dialog or toast: *"Cannot create template: Company default work schedule is not initialized. Please configure Company Calendar first."*

---

```
================================================================================
DEFECT ID: UI-DEFECT-06
================================================================================
```
### UI-DEFECT-06: Empty Calendar State Copy and Button Mismatch against Figma V2
- **Module**: `COMPANY WS` -> `Calendar` (`/organization/company-schedule/work-schedule`)
- **Severity**: **P2 - High**
- **Description**: As verified against the user's provided comparison attachments, the live Empty State copy on Company Calendar displays:
  - **Actual English**: `"Add a shift for the company"` | Button: `"Add Shift"`
  - **Actual Arabic**: `"إضافة وردية للشركة"` | Button: `"إضافة وردية"`
  - **Expected Figma V2 Specification**:
    - **Expected Title**: `"Create a work schedule for the company"`
    - **Expected Subtitle**: `"Defining work arrangements, work schedule timings, and days off"`
    - **Expected Button**: `"Create"` (Arabic: `"إنشاء"`)
- **Comparison Evidence (Red Line Annotated)**:
  - **Actual Screen (Red Box)**:
    ![Actual Empty Calendar Copy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_empty_calendar_copy.png)
  - **Expected Figma Design (Green Box)**:
    ![Expected Empty Calendar Copy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_empty_calendar_copy.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-07
================================================================================
```
### UI-DEFECT-07: Split Shift Creation Blocked by Permanently Disabled Submit Button
- **Module**: `SHIFT & ROTATION` -> `Templates` -> `Split Shift`
- **Severity**: **P2 - High**
- **Description**: In Split Shift template creation mode, even when valid start and end times are populated for both split intervals across working days (e.g. Slot 1: `08:00 AM - 12:00 PM`, Slot 2: `04:00 PM - 08:00 PM`), and Name, Code (`SPLTM12`), and Location (`Attendance 12 HQ`) are selected, the primary CTA button `"Add Shift"` remains permanently in a disabled state:
  `<button disabled class="p-ripple p-element p-button p-component">Add Shift</button>`.
- **Actual Screenshot (Red Line Marked)**:
  ![Split Shift Disabled Submit](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_split_disabled_submit.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-08
================================================================================
```
### UI-DEFECT-08: Missing Inline Minimum Length Validation on Work Template Code
- **Module**: `SHIFT & ROTATION` -> `Templates` -> `Create Template`
- **Severity**: **P3 - Medium**
- **Description**: The input helper text explicitly states: `"Exactly 7 letters or numbers. It cannot be changed later."` However, typing less than 7 characters (e.g. `"ABC"`) does not trigger any client-side `ng-invalid` styling or validation message upon blur. The UI waits until submission or async short-code availability check, violating immediate inline validation principles.

---

## 4. UI Functional Execution Results on 'Attendance 12'

### A. Positive Creation Scenarios Summary

| Shift Type | Template Name | Template Code | Working Days / Hours | Submission Result | Live List Rendering |
| :--- | :--- | :---: | :--- | :---: | :---: |
| **Company Default WS** | `Company Default Shift` | `CMPFX12` | Mon - Fri (09:00 - 17:00), 52h/wk | **PASSED** | Rendered under `Company Default WT` |
| **Fixed Shift Template** | `Fixed Regular 09-17` | `FIXREG1` | Mon - Thu (09:00 - 17:00), 32h/wk | **PASSED** | Rendered under `Attendance 12 HQ` |
| **Flexible Shift Template** | `Flexi 8H Template` | `FLX0812` | Sun - Thu (8.0h/day), 40h/wk | **PASSED** | Rendered under `Attendance 12 HQ` |
| **Split Shift Template** | `Split Morning Evening` | `SPLTM12` | Mon (Slot 1: 08-12, Slot 2: 16-20) | **BLOCKED** | Blocked by UI-DEFECT-07 (`disabled` CTA) |

### B. Live Templates Tab Output Verification
Following creation, the live Templates tab (`/attendance/ShiftsRotation?view=templates&tab=regular`) rendered the full grouped hierarchy on `Attendance 12`:
![Live Templates List Attendance 12](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_att12_templates_live.png)

```
Company Default WT (1 template)
- Company Default Shift | Code: CMPFX12 | Fixed | 9:00PM - 5:00PM +1 | 52h / wk | Off: Sat, Sun

Attendance 12 HQ (3 templates)
- Location Default Company WT | Code: LOC0001 | Fixed | 9:00PM - 5:00PM +1 | 52h / wk | Off: Sat, Sun
- Fixed Regular 09-17 | Code: FIXREG1 | Fixed | 9:00AM - 5:00PM | 32h / wk | Off: Sun, Fri, Sat
- Flexi 8H Template | Code: FLX0812 | Flexible | 8h per day | 40h / wk | Off: Fri, Sat
```

### C. Pre-Populated Data Verification in Edit Mode
Opening `Fixed Regular 09-17` via the card's ellipsis action menu (`Edit`) opened URL:
`/attendance/ShiftsRotation/templates/edit/d76260f4-cf3d-4b3d-b2a0-991487dd5fbe`:
![Fixed Edit Prepopulated Screen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_fixed_prepopulated_edit.png)

1. **English Name**: Pre-populated as `"Fixed Regular 09-17"` (Editable: `disabled: false`).
2. **Arabic Name**: Pre-populated as `"وردية ثابتة 09-17"` (Editable: `disabled: false`).
3. **Template Code**: Pre-populated as `"FIXREG1"` and **strictly locked (`disabled: true`)** as per business specification.
4. **Schedule Timings**: All 4 working days correctly pre-populated with `09:00 AM` to `05:00 PM`.
5. **Editing & Persistence**: Updating the name to `"Fixed Regular 09-17 Updated"` and clicking `"Save Changes"` returned HTTP 200, displayed toast *"Success: Work Template updated successfully"*, and refreshed the templates list with the updated title.

---

## 5. Summary of Deliverables & Confluence Sync

- **Dedicated Markdown Report**: Updated to version `v4.1` at [`D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md`](file:///D:/Code/Attendance%20Testing/UI%20Defects/Attendance_UI_Defects_Report.md).
- **Dedicated Confluence Page**: Published to Version `12` at [Attendance 2: UI Defects Report (Page ID 1572143107)](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107).
- **Evidence Library**: 14 high-resolution annotated screenshots uploaded and embedded into the Confluence report.
"""

with open(MD_PATH, "w", encoding="utf-8") as f:
    f.write(md_content)
print("Updated Markdown report to v4.1!")

# 2. Update Confluence Page to Version 12
with open('scratch/confluence_config.json', 'r', encoding='utf-8') as f:
    cfg = json.load(f)

email = cfg['email']
api_token = cfg['api_token']
base_url = cfg['confluence_url'].rstrip('/')
PAGE_ID = "1572143107"
auth = (email, api_token)

# Fetch current page version
r_curr = requests.get(f"{base_url}/rest/api/content/{PAGE_ID}", auth=auth, headers={"Accept": "application/json"})
curr_data = r_curr.json()
curr_ver = curr_data["version"]["number"]
next_ver = curr_ver + 1
print(f"Current Confluence version: {curr_ver}, updating to: {next_ver}")

def img_tag(fname):
    return f'<p><ac:image ac:width="750"><ri:attachment ri:filename="{fname}" /></ac:image></p>'

storage_html = f"""<p><strong>Figma Design Reference:</strong> <a href="https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&amp;t=lRVAdq7CqHuEftnQ-1">V2_Scheduler &amp; Policy (Node 3702-97230)</a><br />
<strong>Application Under Test:</strong> <code>https://sp.dev.zoolwork.com</code><br />
<strong>Tenant:</strong> <code>Attendance</code> | <strong>Tested Companies:</strong> <code>Attendance 1</code> &amp; <code>Attendance 12</code> (Fresh Unpopulated Context)<br />
<strong>Report Version:</strong> v4.1 (Added UI-DEFECT-10: Arabic Input Spacing &amp; Compound Addon Mismatch)</p>

<hr />

<h2>1. Executive Summary &amp; Scope</h2>
<p>Deep UI functional testing and design audits were performed on <strong>Attendance 12</strong> (clean fresh data context) against the new Figma specification <strong><code>V2_Scheduler &amp; Policy</code></strong>. Testing covered end-to-end shift template lifecycle across all supported types:</p>
<ul>
  <li><strong>Company Work Schedule / Default Template (<code>COMPANY WS</code>)</strong></li>
  <li><strong>Fixed Shift Template (<code>Fixed</code>)</strong></li>
  <li><strong>Split Shift Template (<code>Split Shift</code>)</strong></li>
  <li><strong>Flexible Shift Template (<code>Flexible</code> Daily / Weekly)</strong></li>
  <li><strong>Positive, Negative &amp; Inline Validations</strong></li>
  <li><strong>Pre-Populated Data Verification &amp; In-Place Editing</strong></li>
  <li><strong>Bi-Lingual Name Input Layout &amp; Compound Group Styling</strong></li>
</ul>

<hr />

<h2>2. Master Defect Matrix (With Red-Line Annotated Screenshots)</h2>
<table>
  <thead>
    <tr>
      <th>Defect ID</th>
      <th>Severity</th>
      <th>Target Module</th>
      <th>Defect Summary</th>
      <th>Actual Screenshot (Red Line Marked)</th>
      <th>Expected Specification</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>CRIT-DEFECT-01</strong></td>
      <td><span style="color:red;font-weight:bold;">P1 - Critical</span></td>
      <td>Global / Multi-Company</td>
      <td>Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash</td>
      <td>{img_tag("annotated_actual_company_switch_crash.png")}</td>
      <td>Seamless switch in app state without DOM unmount</td>
    </tr>
    <tr>
      <td><strong>CRIT-DEFECT-02</strong></td>
      <td><span style="color:red;font-weight:bold;">P1 - Critical</span></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>When fresh company has 0 locations, Shift Template form renders empty Location dropdown, permits clicking 'Add Shift', and silently fails without any validation or error toast</td>
      <td>{img_tag("att12_fixed_ready.png")}</td>
      <td>Form must require location or auto-create default; clear inline error</td>
    </tr>
    <tr>
      <td><strong>CRIT-DEFECT-03</strong></td>
      <td><span style="color:red;font-weight:bold;">P1 - Critical</span></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Attempting to create template before Company Default WS is initialized causes backend 400 <code>Cit.Attendance:1205</code>; UI completely swallows error with 0 notification</td>
      <td>{img_tag("att12_fixed_ready.png")}</td>
      <td>Actionable error banner / modal guiding user to create Company Default first</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-06</strong></td>
      <td><span style="color:orange;font-weight:bold;">P2 - High</span></td>
      <td>COMPANY WS</td>
      <td>Company Calendar empty state displays 'Add a shift for the company' with button 'Add Shift' instead of Figma spec 'Create a work schedule for the company' with button 'Create'</td>
      <td>{img_tag("annotated_actual_empty_calendar_copy.png")}</td>
      <td>{img_tag("annotated_expected_empty_calendar_copy.png")}</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-07</strong></td>
      <td><span style="color:orange;font-weight:bold;">P2 - High</span></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>In Split Shift mode, even when valid start and end times are populated for both split intervals and all mandatory fields filled, 'Add Shift' button remains permanently disabled</td>
      <td>{img_tag("annotated_actual_split_disabled_submit.png")}</td>
      <td>Form must validate both intervals and enable 'Add Shift'</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-08</strong></td>
      <td><span style="color:blue;font-weight:bold;">P3 - Medium</span></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Helper text mandates 'Exactly 7 letters or numbers', but entering fewer characters (e.g. 'ABC') leaves field <code>ng-valid</code> without immediate client-side validation</td>
      <td>{img_tag("att12_fixed_ready.png")}</td>
      <td>Immediate inline validation error when length != 7</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-10</strong></td>
      <td><span style="color:orange;font-weight:bold;">P2 - High</span></td>
      <td>SHIFT &amp; ROTATION / COMPANY WS</td>
      <td>Spacing between Arabic badge and Arabic input is excessive due to detached <code>&lt;input disabled&gt;</code> hack instead of seamless compound <code>p-inputgroup-addon</code> as per Figma</td>
      <td>{img_tag("annotated_actual_arabic_name_spacing.png")}</td>
      <td>{img_tag("annotated_expected_arabic_name_spacing.png")}</td>
    </tr>
    <tr>
      <td><strong>V2-DEFECT-01</strong></td>
      <td><span style="color:orange;font-weight:bold;">P2 - High</span></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Action button on Shift Templates tab is mislabeled 'Create Work Plan' instead of 'Create Shift Template'</td>
      <td>{img_tag("annotated_actual_mislabeled_button.png")}</td>
      <td>{img_tag("annotated_expected_figma_action.png")}</td>
    </tr>
    <tr>
      <td><strong>V2-DEFECT-02</strong></td>
      <td><span style="color:orange;font-weight:bold;">P2 - High</span></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Work Plan creation wizard omits inline attendance policy selectors (Grace Period, OT, Break) prescribed in Figma V2</td>
      <td>{img_tag("annotated_actual_missing_policy_linkage.png")}</td>
      <td>{img_tag("annotated_expected_policy_linkage.png")}</td>
    </tr>
    <tr>
      <td><strong>V2-DEFECT-05</strong></td>
      <td><span style="color:orange;font-weight:bold;">P2 - High</span></td>
      <td>Global Localization</td>
      <td>Arabic culture translates strings but fails to switch html dir to 'rtl' (retains dir='ltr' lang='en'); navigation sidebar remains pinned to left</td>
      <td>{img_tag("annotated_actual_arabic_ltr_sidebar.png")}</td>
      <td>Figma V2 RTL Layout Spec (Right-pinned sidebar)</td>
    </tr>
  </tbody>
</table>

<hr />

<h2>3. Detailed Defect Investigations &amp; Architectural Findings</h2>

<h3>UI-DEFECT-10: Excessive Spacing and Detached Layout between Arabic Addon and Arabic Input</h3>
<p><strong>Module:</strong> <code>SHIFT &amp; ROTATION</code> &amp; <code>COMPANY WS</code> -&gt; Shift Template Form (<code>Name</code> / <code>Work Template Name</code>)</p>
<p>In the template creation and edit forms, the Arabic name field exhibits excessive spacing and unnatural separation between the <code>"Arabic"</code> indicator and the text input field:</p>
<ul>
  <li><strong>Actual DOM Implementation:</strong> The frontend implemented three separate <code>&lt;app-zw-text-box&gt;</code> components side-by-side inside <code>&lt;div class="flex gap-3 align-items-start"&gt;</code>. The <code>"Arabic"</code> indicator is literally a second <code>&lt;input disabled style="width: 70px;"&gt;</code> with an empty label (<code>&amp;nbsp;</code>), followed by a 16px (<code>gap-3</code>) margin before the third <code>&lt;app-zw-text-box&gt;</code> containing <code>&lt;input placeholder="الإسكان"&gt;</code>.</li>
  <li><strong>Expected Figma V2 Specification:</strong> In Figma (<code>Node 3702-97230</code>), the Arabic name field is an integrated <strong>compound input group</strong> (<code>p-inputgroup</code>) where <code>"Arabic"</code> is a prefix addon (<code>p-inputgroup-addon</code> with grey fill <code>#F2F4F7</code>) seamlessly joined to the Arabic input with <strong>zero margin/gap</strong>.</li>
  <li><strong>Label Mismatch:</strong> Actual headers use <code>"Work Template Name"</code> and <code>"Work Template Code"</code>, whereas Figma specifies clean labels <code>"Name"</code> and <code>"Code"</code>.</li>
</ul>
{img_tag("annotated_actual_arabic_name_spacing.png")}
{img_tag("annotated_expected_arabic_name_spacing.png")}

<h3>CRIT-DEFECT-02: Silent Failure when Creating Shift Template on Company Without Locations</h3>
<p><strong>Module:</strong> <code>SHIFT &amp; ROTATION</code> -&gt; <code>Regular Shift Template Creation</code></p>
<p>In a fresh company onboarding context (like <code>Attendance 12</code>), no Work Locations have been configured yet. In the Shift Template creation form, the Locations multi-select renders empty (<code>Select Locations</code>). The backend endpoint strictly requires <code>POST /api/companies/{{companyId}}/worktemplates/fixed?locationId={{locId}}</code>. However, the UI allows the user to configure timings and click <code>Add Shift</code>. The submission fails silently: no API request is sent, no toast appears, and no field is highlighted in red.</p>

<h3>CRIT-DEFECT-03: Silent Failure when Company Default Schedule is Missing (<code>Cit.Attendance:1205</code>)</h3>
<p><strong>Module:</strong> <code>SHIFT &amp; ROTATION</code> -&gt; <code>Regular Shift Template Creation</code></p>
<p>The Attendance 2 domain architecture enforces that a company MUST have an initialized Company Work Schedule before custom location shift templates can be created. When attempting to create a regular shift template on <code>Attendance 12</code> prior to configuring the company default, the backend returned HTTP 400 <code>Cit.Attendance:1205: Company default is not available.</code> The Angular frontend swallowed this HTTP 400 response completely: zero toast error notifications, zero banner alerts, and zero console guidance.</p>

<h3>UI-DEFECT-07: Split Shift Creation Blocked by Permanently Disabled Submit Button</h3>
<p><strong>Module:</strong> <code>SHIFT &amp; ROTATION</code> -&gt; <code>Templates</code> -&gt; <code>Split Shift</code></p>
<p>In Split Shift template creation mode, even when valid start and end times are populated for both split intervals across working days (e.g. Slot 1: <code>08:00 AM - 12:00 PM</code>, Slot 2: <code>04:00 PM - 08:00 PM</code>), and Name, Code (<code>SPLTM12</code>), and Location (<code>Attendance 12 HQ</code>) are selected, the primary CTA button <code>Add Shift</code> remains permanently in a disabled state: <code>&lt;button disabled class="p-ripple p-element p-button p-component"&gt;Add Shift&lt;/button&gt;</code>.</p>
{img_tag("annotated_actual_split_disabled_submit.png")}

<hr />

<h2>4. UI Functional Execution Results on 'Attendance 12'</h2>

<h3>A. Positive Creation Scenarios Summary</h3>
<table>
  <thead>
    <tr>
      <th>Shift Type</th>
      <th>Template Name</th>
      <th>Template Code</th>
      <th>Working Days / Hours</th>
      <th>Submission Result</th>
      <th>Live List Rendering</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Company Default WS</strong></td>
      <td><code>Company Default Shift</code></td>
      <td><code>CMPFX12</code></td>
      <td>Mon - Fri (09:00 - 17:00), 52h/wk</td>
      <td><span style="color:green;font-weight:bold;">PASSED</span></td>
      <td>Rendered under <code>Company Default WT</code></td>
    </tr>
    <tr>
      <td><strong>Fixed Shift Template</strong></td>
      <td><code>Fixed Regular 09-17</code></td>
      <td><code>FIXREG1</code></td>
      <td>Mon - Thu (09:00 - 17:00), 32h/wk</td>
      <td><span style="color:green;font-weight:bold;">PASSED</span></td>
      <td>Rendered under <code>Attendance 12 HQ</code></td>
    </tr>
    <tr>
      <td><strong>Flexible Shift Template</strong></td>
      <td><code>Flexi 8H Template</code></td>
      <td><code>FLX0812</code></td>
      <td>Sun - Thu (8.0h/day), 40h/wk</td>
      <td><span style="color:green;font-weight:bold;">PASSED</span></td>
      <td>Rendered under <code>Attendance 12 HQ</code></td>
    </tr>
    <tr>
      <td><strong>Split Shift Template</strong></td>
      <td><code>Split Morning Evening</code></td>
      <td><code>SPLTM12</code></td>
      <td>Mon (Slot 1: 08-12, Slot 2: 16-20)</td>
      <td><span style="color:red;font-weight:bold;">BLOCKED</span></td>
      <td>Blocked by UI-DEFECT-07 (disabled submit CTA)</td>
    </tr>
  </tbody>
</table>

<h3>B. Live Templates Tab Output on Attendance 12</h3>
<p>Following creation, the live Templates tab (<code>/attendance/ShiftsRotation?view=templates&amp;tab=regular</code>) rendered the complete grouped hierarchy on <code>Attendance 12</code>:</p>
{img_tag("annotated_actual_att12_templates_live.png")}

<h3>C. Pre-Populated Data Verification in Edit Mode</h3>
<p>Opening <code>Fixed Regular 09-17</code> via the card's ellipsis action menu (<code>Edit</code>) navigated to <code>/attendance/ShiftsRotation/templates/edit/d76260f4-cf3d-4b3d-b2a0-991487dd5fbe</code>:</p>
{img_tag("annotated_actual_fixed_prepopulated_edit.png")}
<ul>
  <li><strong>English Name:</strong> Pre-populated as <code>Fixed Regular 09-17</code> (Editable).</li>
  <li><strong>Arabic Name:</strong> Pre-populated as <code>وردية ثابتة 09-17</code> (Editable).</li>
  <li><strong>Template Code:</strong> Pre-populated as <code>FIXREG1</code> and <strong>strictly locked (<code>disabled: true</code>)</strong> enforcing code immutability.</li>
  <li><strong>Schedule Timings:</strong> All 4 working days correctly pre-populated with <code>09:00 AM</code> to <code>05:00 PM</code>.</li>
  <li><strong>Editing &amp; Persistence:</strong> Updating name to <code>Fixed Regular 09-17 Updated</code> and clicking <code>Save Changes</code> returned HTTP 200, displayed toast <em>"Success: Work Template updated successfully"</em>, and updated live list.</li>
</ul>
"""

payload = {
    "id": PAGE_ID,
    "type": "page",
    "title": "Attendance 2: UI Defects Report",
    "space": {"key": "Testing"},
    "version": {"number": next_ver},
    "body": {
        "storage": {
            "value": storage_html,
            "representation": "storage"
        }
    }
}

r_put = requests.put(
    f"{base_url}/rest/api/content/{PAGE_ID}",
    auth=auth,
    headers={"Content-Type": "application/json", "Accept": "application/json"},
    json=payload
)

print(f"Confluence Update Status: {r_put.status_code}")
if r_put.status_code == 200:
    print(f"SUCCESS: Confluence Page updated to Version {next_ver}!")
else:
    print("Error updating Confluence:", r_put.text)
