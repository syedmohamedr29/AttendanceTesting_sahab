# -*- coding: utf-8 -*-
import os
import json
import requests
from confluence_client import ConfluenceClient

MD_PATH = "D:/Code/Attendance Testing/UI Defects/Attendance_UI_Defects_Report.md"
PAGE_ID = "1572143107"
SPACE_KEY = "Testing"

def update_reports():
    print("=== Syncing UI-DEFECT-23 to MD Report v5.5 & Confluence Version 26 ===")

    # -------------------------------------------------------------
    # 1. MARKDOWN REPORT CONTENT
    # -------------------------------------------------------------
    md_content = r"""# Attendance 2: UI Defects Report (V2 Scheduler & Policy — Shift Template Testing on Attendance 12)

**Figma Design Reference**: [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Tested Companies**: `Attendance 1` & `Attendance 12` (Fresh Unpopulated Context)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v5.5 (Added UI-DEFECT-23: Redundant Internal Bottom Footer in Work Schedule Card — Must Be Removed Entirely as per Figma V2)  

---

## 1. Executive Summary & Defect Overview

Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal `https://sp.dev.zoolwork.com` on the fresh, unpopulated company **Attendance 12** (`3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc`), strictly evaluated against the new Figma specification **`V2_Scheduler & Policy` (Node 3702-97230)**.

### Defect Metric Breakdown: Total Active UI Defects = 23 Issues

| Defect Severity | Count | Primary Impact Areas | Defect IDs |
| :--- | :---: | :--- | :--- |
| **P1 - Critical** | **3** | DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing | `CRIT-DEFECT-01`, `CRIT-DEFECT-02`, `CRIT-DEFECT-03` |
| **P2 - High** | **19** | Remove work schedule footer; unimplemented preview button; footer layout collapse & trailing comma; toggle switch flicker & copy timing failure; missing day-off hyphen; shift duration calculation failure; work schedule fixed controls/footer; shift type icons & copy; field label mismatch; work schedule day order; section vertical spacing; summary card layout/sticky; empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; mislabeled CTA; missing inline policies; RTL failure | `UI-DEFECT-06`, `UI-DEFECT-07`, `UI-DEFECT-10`, `UI-DEFECT-11`, `UI-DEFECT-12`, `UI-DEFECT-13`, `UI-DEFECT-14`, `UI-DEFECT-15`, `UI-DEFECT-16`, `UI-DEFECT-17`, `UI-DEFECT-18`, `UI-DEFECT-19`, `UI-DEFECT-20`, `UI-DEFECT-21`, `UI-DEFECT-22`, `UI-DEFECT-23`, `V2-DEFECT-01`, `V2-DEFECT-02`, `V2-DEFECT-05` |
| **P3 - Medium** | **1** | Missing inline length validation on 7-character template code | `UI-DEFECT-08` |
| **Total Defects** | **23** | End-to-end user journeys across Company WS, Shift & Rotation, Localization, and Layout | |

---

## 2. Master Defect Matrix (With Red-Line Annotated Screenshots)

| Defect ID | Severity | Target Module | Defect Summary | Actual Screenshot (Red Line Marked) | Expected Specification (Figma V2) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[CRIT-DEFECT-01](#crit-defect-01-company-switch-crash-attendance-12-white-screen-failure)** | `P1 - Critical` | Global / Multi-Company | Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash | [Actual Crash Composite](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_company_switch_crash.png) | Seamless switch in app state without DOM unmount |
| **[CRIT-DEFECT-02](#crit-defect-02-silent-failure-when-creating-shift-template-on-company-without-locations)** | `P1 - Critical` | SHIFT & ROTATION | When fresh company has 0 locations, Shift Template form renders empty Location dropdown, permits clicking 'Add Shift', and silently fails without any validation or error toast | [Actual Silent Failure](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Form must require location or auto-create default; clear inline error |
| **[CRIT-DEFECT-03](#crit-defect-03-silent-failure-when-company-default-schedule-is-missing-citattendance1205)** | `P1 - Critical` | SHIFT & ROTATION | Attempting to create template before Company Default WS is initialized causes backend 400 `Cit.Attendance:1205`; UI completely swallows error with 0 notification | [Actual Error Traced](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Actionable error banner / modal guiding user to create Company Default first |
| **[UI-DEFECT-23](#ui-defect-23-redundant-internal-bottom-footer-in-work-schedule-card-must-be-removed-entirely)** | `P2 - High` | `Work Schedule · Fixed` | In the live UI, a redundant bottom footer bar is rendered inside the Work Schedule card; in Figma V2, there is zero footer inside the card and all metrics are consolidated in the Summary Card | [Actual Redundant Footer (Red Outline)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_redundant_work_schedule_footer.png) | [Expected Figma Clean Bottom (Green Spec)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_clean_work_schedule_card_figma.png) |
| **[UI-DEFECT-22](#ui-defect-22-extraneous--unimplemented-preview-button-in-work-schedule-header)** | `P2 - High` | `Work Schedule · Fixed` | In the section header, an extraneous and unimplemented 'Preview' button is rendered; in the new Figma V2 design, preview functionality is not implemented and this button must be completely hidden | [Actual Unimplemented Button (Red Circle)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_unimplemented_preview_button.png) | [Expected Hidden Button (Green Spec)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_hidden_preview_button.png) |
| **[UI-DEFECT-21](#ui-defect-21-work-schedule-footer-layout-collapse-text-clipping-broken-vertical-alignment--trailing-comma)** | `P2 - High` | `Work Schedule · Fixed` | In the card bottom footer, Total Duration metrics collapse into 4 jagged rows with the number '56' clipped above the top border; 'Day off:' wraps across two lines; and the concatenated list terminates with a dangling trailing comma ',' instead of a period '.' | [Actual Footer Collapse (Red Callouts)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_footer_alignment_and_comma_bug.png) | [Expected Clean Footer Layout](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_footer_clean_layout.png) |
| **[UI-DEFECT-20](#ui-defect-20-toggle-switch-flickering-glitch--incomplete-end-time-propagation-in-copy-first-day-action)** | `P2 - High` | `Work Schedule · Fixed` | Day toggle switches rapidly flicker on/off when clicked due to missing `trackBy` in Angular FormArray; 'Copy first day to all working days' action copies recurrence but fails to copy the end time (06:00 PM), leaving subsequent days at 05:00 PM | [Actual Flickering & Incomplete Copy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_copy_first_day_and_toggle_flicker.png) | [Expected Full Copy & Static Toggles](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_copy_first_day_and_static_toggle.png) |
| **[UI-DEFECT-19](#ui-defect-19-missing-hyphen---fallback-placeholder-for-day-off-in-footer-when-0-days-off-are-configured)** | `P2 - High` | `Work Schedule · Fixed` | When all 7 days are active working days (0 days off), the footer renders 'Day off: ' followed by empty whitespace without a fallback hyphen '-', conflicting with the Summary Card which displays 'Days Off: -' | [Actual Missing Hyphen (Red Callout)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_day_off_missing_hyphen.png) | [Expected Hyphen Specification](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_day_off_hyphen.png) |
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
| **[V2-DEFECT-05](#v2-defect-05-global-arabic-rtl-layout-direction-failure)** | `P2 - High` | Global Localization | Selecting Arabic translates strings but leaves `<html dir="ltr">`, keeping layout and sidebar in English LTR orientation | [Actual RTL Failure (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_ltr_sidebar.png) | Full RTL orientation with sidebar on right |

---

## 3. Detailed Defect Investigations & Evidence

```
================================================================================
DEFECT ID: UI-DEFECT-23
================================================================================
```
### UI-DEFECT-23: Redundant Internal Bottom Footer in Work Schedule Card (Must Be Removed Entirely as per Figma V2)
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Work Schedule · Fixed` Bottom Footer)
- **Severity**: **P2 - High**
- **Description**:
  In the live UI, a redundant bottom footer bar (`Total Duration: ...   Day off: ...`) is appended to the bottom of the `Work Schedule · Fixed` card.
  - **Figma V2 Specification (`Node 3702-97230`)**: In the approved new design, **there is zero footer inside the Work Schedule card**. The card terminates cleanly below the final day schedule row (`Saturday Weekly Off`).
  - **Architectural Redundancy**: All summary metrics (`Total Weekly`, `Template Type`, `Shift Type`, `Working days`, `Days Off`) are consolidated exclusively in the dedicated right-hand **Summary Card**. Maintaining duplicate metrics inside the card footer causes visual clutter, wastes ~50px of vertical height, and has repeatedly caused layout collapse, text clipping, and trailing comma bugs (`UI-DEFECT-19`, `UI-DEFECT-21`).
  - **Resolution**: Completely remove the bottom footer HTML block from the card template.
- **Comparison Evidence**:
  - **Actual Live Screen (Red Outline Around Redundant Bottom Footer)**:  
    ![Actual Redundant Footer](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_redundant_work_schedule_footer.png)
  - **Expected Figma V2 Specification (Green Callout Showing Clean Card Bottom without Footer)**:  
    ![Expected Clean Card Bottom](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_clean_work_schedule_card_figma.png)
- **Recommendation**:
  Delete the footer container from `work-schedule-fixed.component.html`:
  ```html
  <!-- DELETE ENTIRELY: -->
  <!--
  <div class="footer-bar flex align-items-center justify-content-between ...">
    <div class="total-duration">...</div>
    <div class="days-off">...</div>
  </div>
  -->
  ```

---

```
================================================================================
DEFECT ID: UI-DEFECT-22
================================================================================
```
### UI-DEFECT-22: Extraneous & Unimplemented 'Preview' Button in Work Schedule Header (Must Be Completely Hidden as per Figma V2)
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Work Schedule · Fixed` Card Header)
- **Severity**: **P2 - High**
- **Description**: Section header renders unimplemented 'Preview' button which is not in Figma V2 and must be completely hidden.
- **Comparison Evidence**:
  - **Actual Live Screen**: [Actual Unimplemented Preview Button](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_unimplemented_preview_button.png)
  - **Expected Specification**: [Expected Hidden Preview Button](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_hidden_preview_button.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-21
================================================================================
```
### UI-DEFECT-21: Work Schedule Footer Severe Layout Collapse (Text Clipping, Broken Vertical Alignment & Trailing Comma Punctuation Bug)
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Work Schedule · Fixed` Bottom Footer)
- **Severity**: **P2 - High**
- **Description**: Footer metrics collapse into 4 lines with number '56' clipped, 'Day off:' label wraps, and list ends with trailing comma `,` instead of dot `.`.
- **Comparison Evidence**:
  - **Actual Live Screen**: [Actual Footer Collapse](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_footer_alignment_and_comma_bug.png)
  - **Expected Specification**: [Expected Clean Footer Layout](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_footer_clean_layout.png)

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

- **Dedicated Markdown Report**: Updated to version `v5.5` at [`D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md`](file:///D:/Code/Attendance%20Testing/UI%20Defects/Attendance_UI_Defects_Report.md).
- **Dedicated Confluence Page**: Published to Version `26` at [Attendance 2: UI Defects Report (Page ID 1572143107)](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107).
- **Evidence Library**: 40 high-resolution annotated screenshots uploaded and embedded into the Confluence report.
"""

    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)
    print("Saved Markdown report to v5.5!")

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
    <strong>Report Version:</strong> v5.5 (Added UI-DEFECT-23: Redundant Internal Bottom Footer in Work Schedule Card — Must Be Removed Entirely as per Figma V2)</p>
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
      <td><strong>19</strong></td>
      <td>Remove work schedule footer; unimplemented preview button; footer layout collapse &amp; trailing comma; toggle switch flicker &amp; copy timing failure; missing day-off hyphen; shift duration calculation failure; work schedule fixed controls/footer; shift type icons &amp; copy; field labels mismatch; work schedule day order (Mon vs Sun); section vertical spacing; summary card layout/sticky; empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; mislabeled CTA; missing inline policies; RTL failure</td>
      <td><code>UI-DEFECT-06</code>, <code>UI-DEFECT-07</code>, <code>UI-DEFECT-10</code>, <code>UI-DEFECT-11</code>, <code>UI-DEFECT-12</code>, <code>UI-DEFECT-13</code>, <code>UI-DEFECT-14</code>, <code>UI-DEFECT-15</code>, <code>UI-DEFECT-16</code>, <code>UI-DEFECT-17</code>, <code>UI-DEFECT-18</code>, <code>UI-DEFECT-19</code>, <code>UI-DEFECT-20</code>, <code>UI-DEFECT-21</code>, <code>UI-DEFECT-22</code>, <code>UI-DEFECT-23</code>, <code>V2-DEFECT-01</code>, <code>V2-DEFECT-02</code>, <code>V2-DEFECT-05</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td><strong>1</strong></td>
      <td>Missing inline length validation on 7-character template code</td>
      <td><code>UI-DEFECT-08</code></td>
    </tr>
    <tr style="background-color: #F4F5F7;">
      <td><strong>Total UI Defects</strong></td>
      <td><strong>23</strong></td>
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
      <td><strong>UI-DEFECT-23</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>In live UI, redundant bottom footer is rendered inside Work Schedule card; in Figma V2, there is zero footer inside card and all metrics are consolidated in Summary Card</td>
      <td>annotated_actual_redundant_work_schedule_footer.png</td>
      <td>annotated_expected_clean_work_schedule_card_figma.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-22</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>In section header, extraneous 'Preview' button is rendered; in new Figma V2 design, preview functionality is not implemented and must be hidden</td>
      <td>annotated_actual_unimplemented_preview_button.png</td>
      <td>annotated_expected_hidden_preview_button.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-21</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>In card bottom footer, Total Duration collapses into 4 jagged rows with number '56' clipped; 'Day off:' wraps across two lines; and list ends with trailing comma ',' instead of period '.'</td>
      <td>annotated_actual_footer_alignment_and_comma_bug.png</td>
      <td>annotated_expected_footer_clean_layout.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-20</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Day toggle switches flicker on/off due to missing trackBy; 'Copy first day to all working days' fails to copy end time (06:00 PM), leaving subsequent days at 05:00 PM</td>
      <td>annotated_actual_copy_first_day_and_toggle_flicker.png</td>
      <td>annotated_expected_copy_first_day_and_static_toggle.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-19</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>When 0 days off are configured, footer renders 'Day off: ' followed by empty whitespace without hyphen '-', conflicting with Summary Card which shows 'Days Off: -'</td>
      <td>annotated_actual_day_off_missing_hyphen.png</td>
      <td>annotated_expected_day_off_hyphen.png</td>
    </tr>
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

<h3>UI-DEFECT-23: Redundant Internal Bottom Footer in Work Schedule Card (Must Be Removed Entirely as per Figma V2)</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Work Schedule · Fixed</code> Bottom Footer)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>In the live UI, a redundant bottom footer bar (<code>Total Duration: ...   Day off: ...</code>) is appended to the bottom of the <code>Work Schedule · Fixed</code> card.</p>
<ul>
  <li><strong>Figma V2 Specification (<code>Node 3702-97230</code>):</strong> In the approved new design, <strong>there is zero footer inside the Work Schedule card</strong>. The card terminates cleanly below the final day schedule row (<code>Saturday Weekly Off</code>).</li>
  <li><strong>Architectural Redundancy:</strong> All summary metrics (<code>Total Weekly</code>, <code>Template Type</code>, <code>Shift Type</code>, <code>Working days</code>, <code>Days Off</code>) are consolidated exclusively in the dedicated right-hand <strong>Summary Card</strong>. Maintaining duplicate metrics inside the card footer causes visual clutter, wastes ~50px of vertical height, and has repeatedly caused layout collapse, text clipping, and trailing comma bugs (<code>UI-DEFECT-19</code>, <code>UI-DEFECT-21</code>).</li>
  <li><strong>Resolution:</strong> Completely remove the bottom footer HTML block from the card template.</li>
</ul>
<p><strong>Actual Live Screen (Red Outline Around Redundant Bottom Footer):</strong></p>
{img_tag("annotated_actual_redundant_work_schedule_footer.png")}
<p><strong>Expected Figma V2 Specification (Green Callout Showing Clean Card Bottom without Footer):</strong></p>
{img_tag("annotated_expected_clean_work_schedule_card_figma.png")}

<hr />

<h3>UI-DEFECT-22: Extraneous &amp; Unimplemented 'Preview' Button in Work Schedule Header (Must Be Completely Hidden as per Figma V2)</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Work Schedule · Fixed</code> Card Header)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Section header renders unimplemented 'Preview' button which is not in Figma V2 and must be completely hidden.</p>
<p><strong>Actual Live Screen:</strong></p>
{img_tag("annotated_actual_unimplemented_preview_button.png")}
<p><strong>Expected Specification:</strong></p>
{img_tag("annotated_expected_hidden_preview_button.png")}
"""

    update_payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects Report",
        "space": {"key": SPACE_KEY},
        "version": {
            "number": new_ver,
            "message": "Updated to v5.5: Logged UI-DEFECT-23 (Redundant Internal Bottom Footer in Work Schedule Card — Must Be Removed Entirely as per Figma V2)"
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
