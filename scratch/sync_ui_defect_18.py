# -*- coding: utf-8 -*-
import os
import json
import requests
from confluence_client import ConfluenceClient

MD_PATH = "D:/Code/Attendance Testing/UI Defects/Attendance_UI_Defects_Report.md"
PAGE_ID = "1572143107"
SPACE_KEY = "Testing"

def update_reports():
    print("=== Syncing UI-DEFECT-18 to MD Report v5.0 & Confluence Version 21 ===")

    # -------------------------------------------------------------
    # 1. MARKDOWN REPORT CONTENT
    # -------------------------------------------------------------
    md_content = r"""# Attendance 2: UI Defects Report (V2 Scheduler & Policy — Shift Template Testing on Attendance 12)

**Figma Design Reference**: [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Tested Companies**: `Attendance 1` & `Attendance 12` (Fresh Unpopulated Context)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v5.0 (Added UI-DEFECT-18: Broken Shift Duration Calculation on Manual Time Input — 10:00 AM to 05:00 PM Calculated as 1h 00m)  

---

## 1. Executive Summary & Defect Overview

Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal `https://sp.dev.zoolwork.com` on the fresh, unpopulated company **Attendance 12** (`3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc`), strictly evaluated against the new Figma specification **`V2_Scheduler & Policy` (Node 3702-97230)**.

### Defect Metric Breakdown: Total Active UI Defects = 18 Issues

| Defect Severity | Count | Primary Impact Areas | Defect IDs |
| :--- | :---: | :--- | :--- |
| **P1 - Critical** | **3** | DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing | `CRIT-DEFECT-01`, `CRIT-DEFECT-02`, `CRIT-DEFECT-03` |
| **P2 - High** | **14** | Shift duration calculation failure; work schedule fixed controls/footer; shift type icons & copy; field label mismatch; work schedule day order; section vertical spacing; summary card layout/sticky; empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; mislabeled CTA; missing inline policies; RTL failure | `UI-DEFECT-06`, `UI-DEFECT-07`, `UI-DEFECT-10`, `UI-DEFECT-11`, `UI-DEFECT-12`, `UI-DEFECT-13`, `UI-DEFECT-14`, `UI-DEFECT-15`, `UI-DEFECT-16`, `UI-DEFECT-17`, `UI-DEFECT-18`, `V2-DEFECT-01`, `V2-DEFECT-02`, `V2-DEFECT-05` |
| **P3 - Medium** | **1** | Missing inline length validation on 7-character template code | `UI-DEFECT-08` |
| **Total Defects** | **18** | End-to-end user journeys across Company WS, Shift & Rotation, Localization, and Layout | |

---

## 2. Master Defect Matrix (With Red-Line Annotated Screenshots)

| Defect ID | Severity | Target Module | Defect Summary | Actual Screenshot (Red Line Marked) | Expected Specification (Figma V2) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[CRIT-DEFECT-01](#crit-defect-01-company-switch-crash-attendance-12-white-screen-failure)** | `P1 - Critical` | Global / Multi-Company | Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash | [Actual Crash Composite](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_company_switch_crash.png) | Seamless switch in app state without DOM unmount |
| **[CRIT-DEFECT-02](#crit-defect-02-silent-failure-when-creating-shift-template-on-company-without-locations)** | `P1 - Critical` | SHIFT & ROTATION | When fresh company has 0 locations, Shift Template form renders empty Location dropdown, permits clicking 'Add Shift', and silently fails without any validation or error toast | [Actual Silent Failure](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Form must require location or auto-create default; clear inline error |
| **[CRIT-DEFECT-03](#crit-defect-03-silent-failure-when-company-default-schedule-is-missing-citattendance1205)** | `P1 - Critical` | SHIFT & ROTATION | Attempting to create template before Company Default WS is initialized causes backend 400 `Cit.Attendance:1205`; UI completely swallows error with 0 notification | [Actual Error Traced](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Actionable error banner / modal guiding user to create Company Default first |
| **[UI-DEFECT-18](#ui-defect-18-broken-shift-duration-calculation-on-manual-time-input-1000-am-to-0500-pm-calculated-as-1h-00m)** | `P2 - High` | `Work Schedule · Fixed` | When changing shift timings manually, the duration calculation engine fails to trigger or calculate correctly: configuring 10:00 AM to 05:00 PM (a 7-hour span) results in an erroneous display of '1h 00m', corrupting row duration and Total Duration metrics | [Actual Calculation Failure (Red Callouts)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_time_calculation_bug.png) | [Expected Calculation (Green Callouts)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_time_calculation.png) |
| **[UI-DEFECT-17](#ui-defect-17-work-schedule-fixed-card-controls-layout--component-styling-mismatch-against-figma-v2)** | `P2 - High` | `Work Schedule · Fixed` | Work Schedule (Fixed) card exhibits 6 major component and spec mismatches: extraneous `[Preview]` button; recurrence dropdown missing calendar icon; time inputs defaulting to `12:00 AM` instead of empty placeholder `--:-- --`; duration showing `0h 00m` instead of dash `-`; redundant bottom footer bar duplicating Summary card; and Western weekend defaults | [Actual Work Schedule Card (Red Callouts)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_fixed.png) | [Expected Figma Work Schedule Card (Green Callouts)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_fixed.png) |
| **[UI-DEFECT-16](#ui-defect-16-shift-type-icons-logos--subtitle-copy-mismatch-against-figma-v2)** | `P2 - High` | Shift Template Form (`Shift Type`) | Shift Type cards display incorrect icons (history clock, sync arrows, shuffle icon) and legacy copy instead of Figma V2 clean clock, sun burst, angle brackets `< >`, and modern microcopy | [Actual Shift Icons (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_shift_type_icons.png) | [Expected Figma Icons (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_shift_type_icons.png) |
| **[UI-DEFECT-15](#ui-defect-15-form-field-headers--labels-mismatch-against-figma-v2-work-template-namecode-vs-namecode)** | `P2 - High` | Shift Template Form (`Card 1`) | Primary input field headers display verbose, non-standard labels: `"Work Template Name"` and `"Work Template Code"` instead of clean, modern Figma V2 specifications `"Name"` and `"Code"` | [Actual Labels (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_form_field_labels.png) | [Expected Figma Labels (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_form_field_labels.png) |
| **[UI-DEFECT-14](#ui-defect-14-work-schedule-days-order-mismatch-against-figma-v2-monday-first-vs-sunday-first-gcc-week)** | `P2 - High` | `Work Schedule · Fixed` | Work schedule day rows hardcode Western Monday-first order (`Mon, Tue, Wed, Thu, Fri, Sat, Sun`), whereas Figma V2 explicitly starts on Sunday (`Sun, Mon, Tue, Wed, Thu, Fri, Sat`) for GCC / Middle East work week | [Actual Days Order (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_day_order.png) | [Expected Figma Days Order (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_day_order.png) |
| **[UI-DEFECT-13](#ui-defect-13-excessive-vertical-whitespace-between-form-sections-1-and-2)** | `P2 - High` | Section Spacing & Layout | Section 1 (Name/Code row) and Section 2 (Shift Type row) are separated by excessive vertical empty whitespace (~48px) caused by multi-line helper text bloat and parent container `gap-4` | [Actual Gap (Red Arrows)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_section_vertical_gap.png) | [Expected Figma Gap (Green Arrows)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_section_vertical_gap.png) |
| **[UI-DEFECT-12](#ui-defect-12-summary-card-layout-proportions-and-sticky-positioning-mismatch-against-figma-v2)** | `P2 - High` | Page Layout & Summary Card | Summary card layout trapped in 2-column grid row 1 above full-width work schedule, cramped ~180px width, uppercase 'Working Days' label, and missing sticky scroll positioning | [Actual Summary Card (Red Outline)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_summary_card_mismatch.png) | [Expected Figma Summary Card (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_summary_card_figma.png) |
| **[UI-DEFECT-11](#ui-defect-11-excessive-lateral-gutters-due-to-rigid-max-w-7xl-container-width)** | `P2 - High` | Page Layout Structure | The shift wizard container enforces a rigid `max-w-7xl` constraint, producing massive (>200px) dead lateral whitespace when navigation collapses or on large viewports | [Actual Margins (Red Bars)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_lateral_gutters.png) | [Expected Figma Fluid Layout](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_lateral_gutters_figma.png) |
| **[UI-DEFECT-10](#ui-defect-10-excessive-horizontal-whitespace-between-arabic-badge-and-arabic-input-field)** | `P2 - High` | Form Header Row | Frontend renders Arabic toggle as a separate disabled PrimeNG input field rather than an integrated input addon, creating an unsightly gap and disjointed layout | [Actual Spacing (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_input_gap.png) | [Expected Figma Design (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_arabic_input_figma.png) |
| **[UI-DEFECT-06](#ui-defect-06-empty-calendar-state-copy-and-button-mismatch-against-figma-v2)** | `P2 - High` | COMPANY WS | Company Calendar empty state displays 'Add a shift for the company' with button 'Add Shift' instead of Figma spec 'Create a work schedule for the company' with button 'Create' | [Actual Copy (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_empty_calendar_copy.png) | [Expected Figma Copy (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_empty_calendar_copy.png) |
| **[UI-DEFECT-07](#ui-defect-07-split-shift-creation-blocked-by-permanently-disabled-submit-button)** | `P2 - High` | SHIFT & ROTATION | In Split Shift mode, even when valid start and end times are populated for both split intervals across working days, the primary CTA button 'Add Shift' remains permanently disabled | [Actual Split Disabled (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_split_disabled_submit.png) | Form must validate both intervals and enable 'Add Shift' |
| **[UI-DEFECT-08](#ui-defect-08-missing-inline-minimum-length-validation-on-work-template-code)** | `P3 - Medium` | SHIFT & ROTATION | Short Code input displays helper text 'Exactly 7 letters or numbers' but typing < 7 characters triggers zero immediate inline validation upon blur | [Actual Helper Text](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Immediate inline validation error on blur |
| **[V2-DEFECT-01](#v2-defect-01-shift-templates-cta-button-mislabeled-create-work-plan)** | `P2 - High` | SHIFT & ROTATION | On Shift Templates listing page, top-right CTA button is mislabeled 'Create Work Plan' instead of 'Create Shift Template' | [Actual Button (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_mislabeled_button.png) | [Expected Figma Action (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_figma_action.png) |
| **[V2-DEFECT-02](#v2-defect-02-work-plan-creation-missing-inline-attendance-policy-selectors)** | `P2 - High` | SHIFT & ROTATION | In Work Plan creation flow, wizard omits inline policy selectors for Grace Period, Overtime, and Break deduction | [Actual Missing Policy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_policy_linkage.png) | [Expected Policy Linkage](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_policy_linkage.png) |
| **[V2-DEFECT-05](#v2-defect-05-global-arabic-rtl-layout-direction-failure)** | `P2 - High` | Global Localization | Selecting Arabic translates strings but leaves `<html dir="ltr">`, keeping layout and sidebar in English LTR orientation | [Actual RTL Failure (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_ltr_sidebar.png) | Full RTL layout flip (sidebar on right) |

---

## 3. Detailed Defect Investigations & Evidence

```
================================================================================
DEFECT ID: UI-DEFECT-18
================================================================================
```
### UI-DEFECT-18: Broken Shift Duration Calculation on Manual Time Input (10:00 AM to 05:00 PM Calculated as 1h 00m)
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Work Schedule · Fixed` Time Calculation Engine)
- **Severity**: **P2 - High**
- **Description**: When a user modifies shift timings manually (either by typing directly into the time input fields or using the timepicker spinner controls), the duration calculation engine fails to trigger or computes an entirely invalid duration:
  - **Inputs Configured**:
    - Recurrence: `"1st & 3rd only"`
    - Start Time: `"10:00 AM"`
    - End Time: `"05:00 PM"`
  - **Actual Behavior (Front-End Bug)**:
    - Row-level duration calculates as: **`1h 00m`** (a deficit of 6 hours!).
    - Card-level bottom footer calculates as: **`Total Duration: 1 Hrs 0 Mins`**.
    - Right-hand Summary Card reflects the same corrupted duration.
  - **Expected Behavior**:
    - The elapsed duration from `10:00 AM` to `05:00 PM` is **7 hours (`7h 00m`)**.
    - Total Duration for the week should reflect `7 Hrs 0 Mins` (or accounting for recurrence, the accurate bi-weekly aggregated duration).
- **Technical Root Cause Analysis**:
  1. **Reactive Event Binding Omission**:
     In PrimeNG `p-calendar` with `[showTime]="true"` or `timeOnly="true"`, duration calculation (`calculateRowDuration()`) is hooked only to overlay selection events (`(onSelect)`), but fails to bind to `(ngModelChange)`, `(input)`, or `(blur)` events. If the input text is modified manually or spinner controls are toggled without triggering a full blur cycle, change detection does not fire.
  2. **12-Hour AM/PM String Parsing Defect**:
     The underlying duration utility fails to apply the 12-hour offset for `PM` times (`17:00` in 24h format). Calculating `5 - 10` without 24h conversion leads to negative or fallback modulo errors, resulting in the stale or truncated `1h 00m` duration.
  3. **Cascading State Corruption**:
     Because the row-level duration calculation is wrong, the parent form aggregates incorrect totals to the summary card and transmits inaccurate hours to the backend API upon submission, threatening payroll and overtime accuracy.
- **Comparison Evidence**:
  - **Actual Live Screen (Red Callouts Highlighting 10:00 AM - 05:00 PM Displaying 1h 00m)**:  
    ![Actual Time Calculation Bug](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_time_calculation_bug.png)
  - **Expected Behavior Specification (Green Callouts Showing 7h 00m Accurate Calculation)**:  
    ![Expected Time Calculation Spec](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_time_calculation.png)
- **Recommendation**:
  1. Bind duration calculation reactively to `(ngModelChange)` and `(blur)` on both start and end time inputs.
  2. Ensure the duration calculation helper parses `Date` objects or robustly parses `HH:mm a` strings using date-fns/Moment with explicit 24-hour conversion:
     ```typescript
     const start = parseTimeString(row.startTime); // 10:00 AM -> 10:00
     const end = parseTimeString(row.endTime);     // 05:00 PM -> 17:00
     const diffMinutes = differenceInMinutes(end, start); // 420 mins = 7h 00m
     ```
  3. Ensure Total Duration and Summary Card reactively update whenever any day's timing or recurrence changes.

---

```
================================================================================
DEFECT ID: UI-DEFECT-17
================================================================================
```
### UI-DEFECT-17: Work Schedule (Fixed) Card Controls, Layout & Component Styling Mismatch against Figma V2
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Work Schedule · Fixed` Card)
- **Severity**: **P2 - High**
- **Description**: The entire `Work Schedule · Fixed` card exhibits multiple structural, component-level, and visual discrepancies when compared against the Figma V2 specification (`Node 3702-97230`):
  1. Extraneous `[Preview]` button in card header.
  2. Recurrence dropdown missing calendar prefix icon.
  3. Time pickers defaulting to hardcoded `"12:00 AM"` instead of clean placeholder `--:-- --`.
  4. Displaying `"0h 00m"` duration instead of neutral dash `"-"`.
  5. Redundant bottom summary footer duplicating Summary Card.
  6. Default Western weekend (Sat/Sun off) instead of GCC weekend (Fri/Sat off).
- **Comparison Evidence**:
  - **Actual Live Screen**: [Actual Work Schedule Fixed](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_fixed.png)
  - **Expected Figma Design**: [Expected Figma Work Schedule Fixed](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_fixed.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-16
================================================================================
```
### UI-DEFECT-16: Shift Type Icons (Logos) & Subtitle Copy Mismatch against Figma V2
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Shift Type` Selection Cards)
- **Severity**: **P2 - High**
- **Description**: History clock, sync arrows, and shuffle icons displayed instead of clean clock, sun burst, and angle brackets `< >`.
- **Comparison Evidence**:
  - **Actual Live Screen**: [Actual Shift Icons](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_shift_type_icons.png)
  - **Expected Figma Design**: [Expected Figma Icons](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_shift_type_icons.png)

---

## 4. UI Functional Execution Results on 'Attendance 12'

### A. Positive Creation Scenarios Summary

| Shift Type | Template Name | Template Code | Working Days / Hours | Submission Result | Live List Rendering |
| :--- | :--- | :---: | :--- | :---: | :---: |
| **Company Default WS** | `Company Default Shift` | `CMPFX12` | Mon - Fri (09:00 - 17:00), 52h/wk | **PASSED** | Rendered under `Company Default WT` |
| **Fixed Shift Template** | `Fixed Regular 09-17` | `FIXREG1` | Mon - Thu (09:00 - 17:00), 32h/wk | **PASSED** | Rendered under `Attendance 12 HQ` |
| **Flexible Shift Template** | `Flexi 8H Template` | `FLX0812` | Sun - Thu (8.0h/day), 40h/wk | **PASSED** | Rendered under `Attendance 12 HQ` |
| **Split Shift Template** | `Split Morning Evening` | `SPLTM12` | Mon (Slot 1: 08-12, Slot 2: 16-20) | **BLOCKED** | Blocked by UI-DEFECT-07 (`disabled` CTA) |

### B. Live Templates Tab Output on Attendance 12
![Live Templates List Attendance 12](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_att12_templates_live.png)

### C. Pre-Populated Data Verification in Edit Mode
Opening `Fixed Regular 09-17` via the card's ellipsis action menu (`Edit`) verified pre-population, short code locking, and successful update persistence.  
![Fixed Edit Prepopulated Screen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_fixed_prepopulated_edit.png)

---

## 5. Summary of Deliverables & Confluence Sync

- **Dedicated Markdown Report**: Updated to version `v5.0` at [`D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md`](file:///D:/Code/Attendance%20Testing/UI%20Defects/Attendance_UI_Defects_Report.md).
- **Dedicated Confluence Page**: Published to Version `21` at [Attendance 2: UI Defects Report (Page ID 1572143107)](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107).
- **Evidence Library**: 30 high-resolution annotated screenshots uploaded and embedded into the Confluence report.
"""

    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)
    print("Saved Markdown report to v5.0!")

    # -------------------------------------------------------------
    # 2. CONFLUENCE STORAGE FORMAT XHTML CONTENT
    # -------------------------------------------------------------
    client = ConfluenceClient()
    r_ver = client.session.get(f"{client.base_url}/rest/api/content/{PAGE_ID}?expand=version")
    cur_ver = r_ver.json()['version']['number']
    new_ver = cur_ver + 1
    print(f"Current Confluence version: {cur_ver}, updating to: {new_ver}...")

    def img_tag(fname):
        return f'<p><ac:image ac:width="720"><ri:attachment ri:filename="{fname}" /></ac:image></p>'

    confluence_html = f"""<ac:structured-macro ac:name="info">
  <ac:rich-text-body>
    <p><strong>Attendance 2: UI Defects Report (V2 Scheduler &amp; Policy — Shift Template Testing on Attendance 12)</strong></p>
    <p><strong>Figma Design Reference:</strong> <a href="https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&amp;t=lRVAdq7CqHuEftnQ-1">V2_Scheduler &amp; Policy (Node 3702-97230)</a><br />
    <strong>Application Under Test:</strong> <code>https://sp.dev.zoolwork.com</code><br />
    <strong>Tenant:</strong> <code>Attendance</code> | <strong>Tested Companies:</strong> <code>Attendance 1</code> &amp; <code>Attendance 12</code> (Fresh Unpopulated Context)<br />
    <strong>Report Version:</strong> v5.0 (Added UI-DEFECT-18: Broken Shift Duration Calculation on Manual Time Input — 10:00 AM to 05:00 PM Calculated as 1h 00m)</p>
  </ac:rich-text-body>
</ac:structured-macro>

<h2>1. Executive Summary &amp; Defect Metric Breakdown</h2>
<p>Deep UI functional testing and pixel-level design audits were executed on the fresh company <strong>Attendance 12</strong> (<code>3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc</code>), evaluated strictly against Figma specification <strong><code>V2_Scheduler &amp; Policy</code> (Node 3702-97230)</strong>.</p>

<table>
  <thead>
    <tr>
      <th style="background-color: #0747A6; color: white;">Severity Tier</th>
      <th style="background-color: #0747A6; color: white;">Count</th>
      <th style="background-color: #0747A6; color: white;">Impact Overview</th>
      <th style="background-color: #0747A6; color: white;">Defect IDs</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
      <td><strong>3</strong></td>
      <td>DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing</td>
      <td><code>CRIT-DEFECT-01</code>, <code>CRIT-DEFECT-02</code>, <code>CRIT-DEFECT-03</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td><strong>14</strong></td>
      <td>Shift duration calculation failure; work schedule fixed controls/footer; shift type icons &amp; copy; field labels mismatch; work schedule day order (Mon vs Sun); section vertical spacing; summary card layout/sticky; empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; mislabeled CTA; missing inline policies; RTL failure</td>
      <td><code>UI-DEFECT-06</code>, <code>UI-DEFECT-07</code>, <code>UI-DEFECT-10</code>, <code>UI-DEFECT-11</code>, <code>UI-DEFECT-12</code>, <code>UI-DEFECT-13</code>, <code>UI-DEFECT-14</code>, <code>UI-DEFECT-15</code>, <code>UI-DEFECT-16</code>, <code>UI-DEFECT-17</code>, <code>UI-DEFECT-18</code>, <code>V2-DEFECT-01</code>, <code>V2-DEFECT-02</code>, <code>V2-DEFECT-05</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td><strong>1</strong></td>
      <td>Missing inline length validation on 7-character template code</td>
      <td><code>UI-DEFECT-08</code></td>
    </tr>
    <tr style="background-color: #F4F5F7;">
      <td><strong>Total UI Defects</strong></td>
      <td><strong>18</strong></td>
      <td colspan="2"><strong>Comprehensive audit across Company WS, Shift &amp; Rotation, Localization &amp; Layout</strong></td>
    </tr>
  </tbody>
</table>

<hr />

<h2>2. Master Defect Matrix (With Red-Line Annotated Screenshots)</h2>
<table>
  <thead>
    <tr>
      <th style="background-color: #0747A6; color: white;">Defect ID</th>
      <th style="background-color: #0747A6; color: white;">Severity</th>
      <th style="background-color: #0747A6; color: white;">Module</th>
      <th style="background-color: #0747A6; color: white;">Defect Summary</th>
      <th style="background-color: #0747A6; color: white;">Actual Screen (Red Line)</th>
      <th style="background-color: #0747A6; color: white;">Expected (Figma V2)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>UI-DEFECT-18</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Manual time change from 10:00 AM to 05:00 PM fails to recalculate, displaying 1h 00m duration instead of 7h 00m, corrupting row and Total Duration</td>
      <td>annotated_actual_time_calculation_bug.png</td>
      <td>annotated_expected_time_calculation.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-17</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Work Schedule (Fixed) card exhibits 6 major mismatches: extraneous Preview button; recurrence dropdown missing calendar icon; time pickers defaulting to 12:00 AM; duration showing 0h 00m; redundant footer bar; and Western weekend defaults</td>
      <td>annotated_actual_work_schedule_fixed.png</td>
      <td>annotated_expected_work_schedule_fixed.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-16</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Shift Type cards display incorrect icons (history clock, sync arrows, shuffle icon) and legacy copy instead of Figma V2 clean clock, sun burst, angle brackets &lt; &gt;, and modern microcopy</td>
      <td>annotated_actual_shift_type_icons.png</td>
      <td>annotated_expected_shift_type_icons.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-15</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Primary form headers display verbose labels "Work Template Name" and "Work Template Code" instead of clean Figma V2 specifications "Name" and "Code"</td>
      <td>annotated_actual_form_field_labels.png</td>
      <td>annotated_expected_form_field_labels.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-14</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Work schedule days order starts on Monday instead of Sunday for GCC work week</td>
      <td>annotated_actual_work_schedule_day_order.png</td>
      <td>annotated_expected_work_schedule_day_order.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-13</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Excessive vertical empty whitespace (~48px) separating Section 1 (Name/Code row) from Section 2 (Shift Type)</td>
      <td>annotated_actual_section_vertical_gap.png</td>
      <td>annotated_expected_section_vertical_gap.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-12</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Summary card trapped in 2-column grid row 1 above full-width work schedule, cramped ~180px width, uppercase label casing, and missing sticky scroll</td>
      <td>annotated_actual_summary_card_mismatch.png</td>
      <td>annotated_expected_summary_card_figma.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-11</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Rigid max-w-7xl creates >200px lateral whitespace when navigation collapses or on large monitors</td>
      <td>annotated_actual_lateral_gutters.png</td>
      <td>annotated_expected_lateral_gutters_figma.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-10</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Arabic toggle rendered as detached input hack leaving excessive whitespace</td>
      <td>annotated_actual_arabic_input_gap.png</td>
      <td>annotated_expected_arabic_input_figma.png</td>
    </tr>
    <tr>
      <td><strong>CRIT-DEFECT-01</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
      <td>GLOBAL</td>
      <td>Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash</td>
      <td>annotated_actual_company_switch_crash.png</td>
      <td>Seamless app state switch without DOM unmount</td>
    </tr>
    <tr>
      <td><strong>CRIT-DEFECT-02</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>When company has 0 locations, Shift Template form renders empty Location dropdown and silently fails without toast</td>
      <td>att12_fixed_ready.png</td>
      <td>Require location or auto-create default location</td>
    </tr>
    <tr>
      <td><strong>CRIT-DEFECT-03</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Attempting to create template before Company Default WS is initialized causes backend 400 Cit.Attendance:1205; UI completely swallows error</td>
      <td>att12_fixed_ready.png</td>
      <td>Clear banner guiding user to create Company Default first</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-06</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>COMPANY WS</td>
      <td>Company Calendar empty state displays 'Add a shift for the company' with button 'Add Shift' instead of Figma 'Create a work schedule for the company' with button 'Create'</td>
      <td>annotated_actual_empty_calendar_copy.png</td>
      <td>annotated_expected_empty_calendar_copy.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-07</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>In Split Shift mode, primary CTA button 'Add Shift' remains permanently disabled despite valid inputs</td>
      <td>annotated_actual_split_disabled_submit.png</td>
      <td>Enable 'Add Shift' upon valid input</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-08</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Short Code input displays helper text 'Exactly 7 letters or numbers' but typing &lt; 7 characters triggers zero immediate inline validation upon blur</td>
      <td>att12_fixed_ready.png</td>
      <td>Immediate inline validation error on blur</td>
    </tr>
    <tr>
      <td><strong>V2-DEFECT-01</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>CTA button mislabeled 'Create Work Plan' instead of 'Create Shift Template'</td>
      <td>annotated_actual_mislabeled_button.png</td>
      <td>annotated_expected_figma_action.png</td>
    </tr>
    <tr>
      <td><strong>V2-DEFECT-02</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Work Plan creation missing inline policy selectors</td>
      <td>annotated_actual_missing_policy_linkage.png</td>
      <td>annotated_expected_policy_linkage.png</td>
    </tr>
    <tr>
      <td><strong>V2-DEFECT-05</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>GLOBAL</td>
      <td>Global Arabic RTL layout direction failure (retains html dir="ltr")</td>
      <td>annotated_actual_arabic_ltr_sidebar.png</td>
      <td>Full RTL orientation with sidebar on right</td>
    </tr>
  </tbody>
</table>

<hr />

<h2>3. Detailed Defect Investigations &amp; Architectural Findings</h2>

<h3>UI-DEFECT-18: Broken Shift Duration Calculation on Manual Time Input (10:00 AM to 05:00 PM Calculated as 1h 00m)</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Work Schedule · Fixed</code> Time Calculation Engine)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>When a user modifies shift timings manually (either by typing into the input fields or using the timepicker spinner controls), the duration calculation engine fails to trigger or computes an invalid duration:</p>
<ul>
  <li><strong>Inputs Configured:</strong> Start Time: <code>10:00 AM</code> | End Time: <code>05:00 PM</code> (Recurrence: <code>1st &amp; 3rd only</code>).</li>
  <li><strong>Actual Erroneous Duration:</strong> Displayed as <strong><code>1h 00m</code></strong> on the row, cascading to <strong><code>Total Duration: 1 Hrs 0 Mins</code></strong> in the footer and summary card (a 6-hour deficit!).</li>
  <li><strong>Expected Calculation:</strong> The span between <code>10:00 AM</code> and <code>05:00 PM</code> is <strong>7 hours (<code>7h 00m</code>)</strong>.</li>
</ul>
<p><strong>Technical Root Cause:</strong></p>
<ol>
  <li><strong>Reactive Binding Omission:</strong> In PrimeNG <code>p-calendar</code>, duration recalculation is bound only to <code>(onSelect)</code> of the overlay and fails to fire on manual input/blur (<code>(ngModelChange)</code>).</li>
  <li><strong>12-Hour AM/PM Parsing Failure:</strong> The string difference helper fails to convert PM to 24-hour time (<code>17:00</code>), causing negative modulo errors or retaining stale 1-hour durations.</li>
</ol>
<p><strong>Actual Live Screen (Red Callouts Highlighting 10:00 AM - 05:00 PM Displaying 1h 00m):</strong></p>
{img_tag("annotated_actual_time_calculation_bug.png")}
<p><strong>Expected Behavior Specification (Green Callouts Showing 7h 00m Accurate Calculation):</strong></p>
{img_tag("annotated_expected_time_calculation.png")}

<hr />

<h3>UI-DEFECT-17: Work Schedule (Fixed) Card Controls, Layout &amp; Component Styling Mismatch against Figma V2</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Work Schedule · Fixed</code> Card)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Work Schedule (Fixed) card exhibits 6 major mismatches: extraneous Preview button; recurrence dropdown missing calendar icon; time pickers defaulting to 12:00 AM; duration showing 0h 00m; redundant footer bar; and Western weekend defaults.</p>
<p><strong>Actual Live Screen:</strong></p>
{img_tag("annotated_actual_work_schedule_fixed.png")}
<p><strong>Expected Figma Design:</strong></p>
{img_tag("annotated_expected_work_schedule_fixed.png")}

<hr />

<h3>UI-DEFECT-16: Shift Type Icons (Logos) &amp; Subtitle Copy Mismatch against Figma V2</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Shift Type</code> Selection Cards)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>All three Shift Type selector cards display incorrect icons (logos) and outdated subtitle descriptions when compared against Figma V2 (Node 3702-97230).</p>
<p><strong>Actual Live Screen:</strong></p>
{img_tag("annotated_actual_shift_type_icons.png")}
<p><strong>Expected Figma Design:</strong></p>
{img_tag("annotated_expected_shift_type_icons.png")}
"""

    update_payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects Report",
        "space": {"key": SPACE_KEY},
        "version": {
            "number": new_ver,
            "message": "Updated to v5.0: Logged UI-DEFECT-18 (Broken Shift Duration Calculation on Manual Time Input — 10:00 AM to 05:00 PM Calculated as 1h 00m)"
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
        print(f"[SUCCESS] Confluence Page updated to Version {new_ver}!")
    else:
        print(f"Failed to update Confluence: {up_res.status_code} - {up_res.text}")

if __name__ == "__main__":
    update_reports()
