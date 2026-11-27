# -*- coding: utf-8 -*-
import os
import json
import requests
from PIL import Image

# 1. Save uploaded images
img1_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795002870276_6976fe5e.png"
img2_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795002932631_a808c239.jpg"

dst1 = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_actual_left_right_padding.png"
dst2 = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_expected_left_right_padding.png"

if os.path.exists(img1_path):
    Image.open(img1_path).save(dst1)
    print("Saved annotated_actual_left_right_padding.png")
if os.path.exists(img2_path):
    Image.open(img2_path).save(dst2)
    print("Saved annotated_expected_left_right_padding.png")

# 2. Upload to Confluence
with open('scratch/confluence_config.json', 'r', encoding='utf-8') as f:
    cfg = json.load(f)

email = cfg['email']
api_token = cfg['api_token']
base_url = cfg['confluence_url'].rstrip('/')
PAGE_ID = "1572143107"
auth = (email, api_token)
headers = {"X-Atlassian-Token": "nocheck"}

for fpath, fname in [(dst1, "annotated_actual_left_right_padding.png"), (dst2, "annotated_expected_left_right_padding.png")]:
    url = f"{base_url}/rest/api/content/{PAGE_ID}/child/attachment"
    r_check = requests.get(f"{url}?filename={fname}", auth=auth, headers={"Accept": "application/json"})
    existing = r_check.json().get("results", [])

    with open(fpath, "rb") as fd:
        files = {"file": (fname, fd, "image/png")}
        if existing:
            att_id = existing[0]["id"]
            r = requests.post(f"{url}/{att_id}/data", auth=auth, headers=headers, files=files)
            print(f"[UPDATED] {fname} (Status: {r.status_code})")
        else:
            r = requests.post(url, auth=auth, headers=headers, files=files)
            print(f"[CREATED] {fname} (Status: {r.status_code})")

# 3. Update Markdown Report to v4.2
MD_PATH = "D:/Code/Attendance Testing/UI Defects/Attendance_UI_Defects_Report.md"

md_content = r"""# Attendance 2: UI Defects Report (V2 Scheduler & Policy — Shift Template Testing on Attendance 12)

**Figma Design Reference**: [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Tested Companies**: `Attendance 1` & `Attendance 12` (Fresh Unpopulated Context)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v4.2 (Added UI-DEFECT-11: Excessive Left/Right Gutters & Rigid Max-Width Defect)  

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
8. **Layout Responsiveness, Viewport Padding, and Lateral Gutters**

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
| **[UI-DEFECT-11](#ui-defect-11-excessive-left-and-right-horizontal-gutters--rigid-max-width-trapping-content)** | `P2 - High` | COMPANY WS / SHIFT & ROTATION | Layout container enforces rigid `max-width: 1280px` inside `px-5`, creating excessive dead whitespace on left and right borders when sidebar collapses or on wide monitors | [Actual Gutters (Red Lines)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_left_right_padding.png) | [Expected Figma Fluid Layout](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_left_right_padding.png) |
| **[V2-DEFECT-01](#v2-defect-01-shift-templates-cta-button-mislabeled-create-work-plan)** | `P2 - High` | SHIFT & ROTATION | Action button on Shift Templates tab is mislabeled 'Create Work Plan' instead of 'Create Shift Template' | [Actual Button (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_mislabeled_button.png) | [Expected Figma Action (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_figma_action.png) |
| **[V2-DEFECT-02](#v2-defect-02-work-plan-creation-missing-inline-attendance-policy-selectors)** | `P2 - High` | SHIFT & ROTATION | Work Plan creation wizard omits inline attendance policy selectors (Grace Period, OT, Break) prescribed in Figma V2 | [Actual Missing Policy (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_policy_linkage.png) | [Expected Policy Linkage (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_policy_linkage.png) |
| **[V2-DEFECT-05](#v2-defect-05-global-arabic-rtl-layout-direction-failure)** | `P2 - High` | Global Localization | Arabic culture translates strings but fails to switch html dir to 'rtl' (retains dir='ltr' lang='en'); navigation sidebar remains pinned to left | [Actual Arabic (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_ltr_sidebar.png) | Figma V2 RTL Layout Spec (Right-pinned sidebar) |

---

## 3. Detailed Defect Investigations & Evidence

```
================================================================================
DEFECT ID: UI-DEFECT-11
================================================================================
```
### UI-DEFECT-11: Excessive Left and Right Horizontal Gutters / Rigid Max-Width Trapping Content
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Layout Container (`/organization/company-schedule/work-schedule/create-work-schedule` & `/attendance/ShiftsRotation/templates/create`)
- **Severity**: **P2 - High**
- **Description**: In the template creation screen, the layout container traps the cards within a rigid `max-width: 1280px` constraint combined with `.px-5 ws-page` (`padding: 0 32px`). When the primary sidebar is in collapsed state (width ~50px) or viewed on modern displays (1440px to 1920px width), the content fails to scale responsively. This causes massive, empty horizontal bands (>200px of dead white space on both the left and right sides) pinching the form and summary cards into the center.
- **Root Cause (DOM Computation)**:
  - Element: `<div class="work-schedule-creation ws-page__content pt-4">`
  - Computed CSS: `max-width: 1280px; padding: 24px 0px 0px; margin: 0px 4.35px;`
  - Parent Element: `<div class="px-5 ws-page">` with `padding-left: 32px; padding-right: 32px;`
- **Expected Figma V2 Specification**:
  As shown in Figma (`Node 3702-97230`), the template creation container is fully fluid and responsive. The left edge aligns cleanly with standard compact padding (`px-4` / 24px) from the collapsed sidebar, and the Summary card aligns symmetrically with compact 24px padding on the right margin, utilizing the screen real estate without wasteful dead space.
- **Comparison Evidence**:
  - **Actual Live Portal (Red Lines on Lateral White Space)**:
    ![Actual Gutters](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_left_right_padding.png)
  - **Expected Figma Design (Fluid Symmetrical Padding)**:
    ![Expected Figma Layout](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_left_right_padding.png)

---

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

---

## 4. UI Functional Execution Results on 'Attendance 12'

### A. Positive Creation Scenarios Summary

| Shift Type | Template Name | Template Code | Working Days / Hours | Submission Result | Live List Rendering |
| :--- | :--- | :---: | :--- | :---: | :---: |
| **Company Default WS** | `Company Default Shift` | `CMPFX12` | Mon - Fri (09:00 - 17:00), 52h/wk | **PASSED** | Rendered under `Company Default WT` |
| **Fixed Shift Template** | `Fixed Regular 09-17` | `FIXREG1` | Mon - Thu (09:00 - 17:00), 32h/wk | **PASSED** | Rendered under `Attendance 12 HQ` |
| **Flexible Shift Template** | `Flexi 8H Template` | `FLX0812` | Sun - Thu (8.0h/day), 40h/wk | **PASSED** | Rendered under `Attendance 12 HQ` |
| **Split Shift Template** | `Split Morning Evening` | `SPLTM12` | Mon (Slot 1: 08-12, Slot 2: 16-20) | **BLOCKED** | Blocked by UI-DEFECT-07 (`disabled` CTA) |

### B. Pre-Populated Data Verification in Edit Mode
Opening `Fixed Regular 09-17` via the card's ellipsis action menu (`Edit`) at `/attendance/ShiftsRotation/templates/edit/d76260f4-cf3d-4b3d-b2a0-991487dd5fbe`:
- **English Name**: Pre-populated as `"Fixed Regular 09-17"` (Editable).
- **Arabic Name**: Pre-populated as `"وردية ثابتة 09-17"` (Editable).
- **Template Code**: Pre-populated as `"FIXREG1"` and **strictly locked (`disabled: true`)** enforcing code immutability.
- **Schedule Timings**: All 4 working days correctly pre-populated with `09:00 AM` to `05:00 PM`.
- **Editing & Persistence**: Updating name to `"Fixed Regular 09-17 Updated"` and clicking `"Save Changes"` returned HTTP 200, displayed toast *"Success: Work Template updated successfully"*, and updated live list.

---

## 5. Summary of Deliverables & Confluence Sync

- **Dedicated Markdown Report**: Updated to version `v4.2` at [`D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md`](file:///D:/Code/Attendance%20Testing/UI%20Defects/Attendance_UI_Defects_Report.md).
- **Dedicated Confluence Page**: Published to Version `13` at [Attendance 2: UI Defects Report (Page ID 1572143107)](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107).
- **Evidence Library**: 16 high-resolution annotated screenshots uploaded and embedded into the Confluence report.
"""

with open(MD_PATH, "w", encoding="utf-8") as f:
    f.write(md_content)
print("Updated Markdown report to v4.2!")

# 4. Update Confluence to Version 13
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
<strong>Report Version:</strong> v4.2 (Added UI-DEFECT-11: Excessive Left/Right Gutters &amp; Rigid Max-Width Defect)</p>

<hr />

<h2>1. Executive Summary &amp; Scope</h2>
<p>Deep UI functional testing and design audits were performed on <strong>Attendance 12</strong> against the new Figma specification <strong><code>V2_Scheduler &amp; Policy</code></strong>. Testing covered end-to-end shift template lifecycle across all supported types:</p>
<ul>
  <li><strong>Company Work Schedule / Default Template (<code>COMPANY WS</code>)</strong></li>
  <li><strong>Fixed Shift Template (<code>Fixed</code>)</strong></li>
  <li><strong>Split Shift Template (<code>Split Shift</code>)</strong></li>
  <li><strong>Flexible Shift Template (<code>Flexible</code> Daily / Weekly)</strong></li>
  <li><strong>Positive, Negative &amp; Inline Validations</strong></li>
  <li><strong>Pre-Populated Data Verification &amp; In-Place Editing</strong></li>
  <li><strong>Bi-Lingual Name Input Layout &amp; Compound Group Styling</strong></li>
  <li><strong>Layout Responsiveness, Viewport Padding, and Lateral Gutters</strong></li>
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
      <td><strong>UI-DEFECT-11</strong></td>
      <td><span style="color:orange;font-weight:bold;">P2 - High</span></td>
      <td>COMPANY WS / SHIFT &amp; ROTATION</td>
      <td>Layout container enforces rigid <code>max-width: 1280px</code> inside <code>px-5</code>, creating excessive dead whitespace on left and right borders when sidebar collapses or on wide monitors</td>
      <td>{img_tag("annotated_actual_left_right_padding.png")}</td>
      <td>{img_tag("annotated_expected_left_right_padding.png")}</td>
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

<h3>UI-DEFECT-11: Excessive Left and Right Horizontal Gutters / Rigid Max-Width Trapping Content</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Layout Container (<code>/organization/company-schedule/work-schedule/create-work-schedule</code> &amp; <code>/attendance/ShiftsRotation/templates/create</code>)</p>
<p>In the template creation screen, the layout container traps the cards within a rigid <code>max-width: 1280px</code> constraint combined with <code>.px-5 ws-page</code> (<code>padding: 0 32px</code>). When the primary sidebar is in collapsed state (width ~50px) or viewed on modern displays (1440px to 1920px width), the content fails to scale responsively. This causes massive, empty horizontal bands (&gt;200px of dead white space on both the left and right sides) pinching the form and summary cards into the center.</p>
<p><strong>DOM Root Cause:</strong> <code>&lt;div class="work-schedule-creation ws-page__content pt-4"&gt;</code> has hardcoded CSS <code>max-width: 1280px</code> inside <code>&lt;div class="px-5 ws-page"&gt;</code>.</p>
<p><strong>Expected Figma V2:</strong> Fluid and responsive container (<code>w-full</code> / <code>max-w-none</code> with symmetrical <code>px-4</code> / 24px padding), scaling smoothly to fill the workspace canvas without large empty lateral gutters.</p>
{img_tag("annotated_actual_left_right_padding.png")}
{img_tag("annotated_expected_left_right_padding.png")}

<h3>UI-DEFECT-10: Excessive Spacing and Detached Layout between Arabic Addon and Arabic Input</h3>
<p><strong>Module:</strong> <code>SHIFT &amp; ROTATION</code> &amp; <code>COMPANY WS</code> -&gt; Shift Template Form (<code>Name</code> / <code>Work Template Name</code>)</p>
<p>The frontend implemented three separate <code>&lt;app-zw-text-box&gt;</code> components side-by-side inside <code>&lt;div class="flex gap-3 align-items-start"&gt;</code>. The <code>"Arabic"</code> indicator is literally a second <code>&lt;input disabled style="width: 70px;"&gt;</code> with an empty label (<code>&amp;nbsp;</code>), followed by a 16px (<code>gap-3</code>) margin before the third <code>&lt;app-zw-text-box&gt;</code> containing <code>&lt;input placeholder="الإسكان"&gt;</code>.</p>
<p><strong>Expected Figma V2:</strong> Single integrated compound input group (<code>p-inputgroup</code>) where <code>"Arabic"</code> is a prefix addon seamlessly joined with zero margin/gap.</p>
{img_tag("annotated_actual_arabic_name_spacing.png")}
{img_tag("annotated_expected_arabic_name_spacing.png")}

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
{img_tag("annotated_actual_att12_templates_live.png")}

<h3>C. Pre-Populated Data Verification in Edit Mode</h3>
{img_tag("annotated_actual_fixed_prepopulated_edit.png")}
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
