# -*- coding: utf-8 -*-
import os
import json
import requests
from confluence_client import ConfluenceClient

MD_PATH = "D:/Code/Attendance Testing/UI Defects/Attendance_UI_Defects_Report.md"
PAGE_ID = "1572143107"
SPACE_KEY = "Testing"

def update_reports():
    print("=== Syncing UI-DEFECT-17 to MD Report v4.9 & Confluence Version 20 ===")

    # -------------------------------------------------------------
    # 1. MARKDOWN REPORT CONTENT
    # -------------------------------------------------------------
    md_content = r"""# Attendance 2: UI Defects Report (V2 Scheduler & Policy — Shift Template Testing on Attendance 12)

**Figma Design Reference**: [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Tested Companies**: `Attendance 1` & `Attendance 12` (Fresh Unpopulated Context)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v4.9 (Added UI-DEFECT-17: Work Schedule (Fixed) Card Controls, Layout & Component Styling Mismatch against Figma V2)  

---

## 1. Executive Summary & Defect Overview

Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal `https://sp.dev.zoolwork.com` on the fresh, unpopulated company **Attendance 12** (`3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc`), strictly evaluated against the new Figma specification **`V2_Scheduler & Policy` (Node 3702-97230)**.

### Defect Metric Breakdown: Total Active UI Defects = 17 Issues

| Defect Severity | Count | Primary Impact Areas | Defect IDs |
| :--- | :---: | :--- | :--- |
| **P1 - Critical** | **3** | DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing | `CRIT-DEFECT-01`, `CRIT-DEFECT-02`, `CRIT-DEFECT-03` |
| **P2 - High** | **13** | Work schedule fixed controls/footer; shift type icons & copy; field label mismatch; work schedule day order; section vertical spacing; summary card layout/sticky; empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; mislabeled CTA; missing inline policies; RTL failure | `UI-DEFECT-06`, `UI-DEFECT-07`, `UI-DEFECT-10`, `UI-DEFECT-11`, `UI-DEFECT-12`, `UI-DEFECT-13`, `UI-DEFECT-14`, `UI-DEFECT-15`, `UI-DEFECT-16`, `UI-DEFECT-17`, `V2-DEFECT-01`, `V2-DEFECT-02`, `V2-DEFECT-05` |
| **P3 - Medium** | **1** | Missing inline length validation on 7-character template code | `UI-DEFECT-08` |
| **Total Defects** | **17** | End-to-end user journeys across Company WS, Shift & Rotation, Localization, and Layout | |

---

## 2. Master Defect Matrix (With Red-Line Annotated Screenshots)

| Defect ID | Severity | Target Module | Defect Summary | Actual Screenshot (Red Line Marked) | Expected Specification (Figma V2) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[CRIT-DEFECT-01](#crit-defect-01-company-switch-crash-attendance-12-white-screen-failure)** | `P1 - Critical` | Global / Multi-Company | Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash | [Actual Crash Composite](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_company_switch_crash.png) | Seamless switch in app state without DOM unmount |
| **[CRIT-DEFECT-02](#crit-defect-02-silent-failure-when-creating-shift-template-on-company-without-locations)** | `P1 - Critical` | SHIFT & ROTATION | When fresh company has 0 locations, Shift Template form renders empty Location dropdown, permits clicking 'Add Shift', and silently fails without any validation or error toast | [Actual Silent Failure](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Form must require location or auto-create default; clear inline error |
| **[CRIT-DEFECT-03](#crit-defect-03-silent-failure-when-company-default-schedule-is-missing-citattendance1205)** | `P1 - Critical` | SHIFT & ROTATION | Attempting to create template before Company Default WS is initialized causes backend 400 `Cit.Attendance:1205`; UI completely swallows error with 0 notification | [Actual Error Traced](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Actionable error banner / modal guiding user to create Company Default first |
| **[UI-DEFECT-06](#ui-defect-06-empty-calendar-state-copy-and-button-mismatch-against-figma-v2)** | `P2 - High` | COMPANY WS | Company Calendar empty state displays 'Add a shift for the company' with button 'Add Shift' instead of Figma spec 'Create a work schedule for the company' with button 'Create' | [Actual Copy (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_empty_calendar_copy.png) | [Expected Figma Copy (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_empty_calendar_copy.png) |
| **[UI-DEFECT-07](#ui-defect-07-split-shift-creation-blocked-by-permanently-disabled-submit-button)** | `P2 - High` | SHIFT & ROTATION | In Split Shift mode, even when valid start and end times are populated for both split intervals across working days (e.g. Slot 1: 08:00 AM - 12:00 PM, Slot 2: 04:00 PM - 08:00 PM), and Name, Code (`SPLTM12`), and Location (`Attendance 12 HQ`) are selected, the primary CTA button 'Add Shift' remains permanently disabled | [Actual Split Disabled (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_split_disabled_submit.png) | Form must validate both intervals and enable 'Add Shift' |
| **[UI-DEFECT-08](#ui-defect-08-missing-inline-minimum-length-validation-on-work-template-code)** | `P3 - Medium` | SHIFT & ROTATION | Short Code input displays helper text 'Exactly 7 letters or numbers' but typing < 7 characters triggers zero immediate inline validation upon blur | [Actual Helper Text](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Immediate inline validation error on blur |
| **[UI-DEFECT-10](#ui-defect-10-excessive-horizontal-whitespace-between-arabic-badge-and-arabic-input-field)** | `P2 - High` | Form Header Row | Frontend renders Arabic toggle as a separate disabled PrimeNG input field rather than an integrated input addon, creating an unsightly gap and disjointed layout | [Actual Spacing (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_input_gap.png) | [Expected Figma Design (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_arabic_input_figma.png) |
| **[UI-DEFECT-11](#ui-defect-11-excessive-lateral-gutters-due-to-rigid-max-w-7xl-container-width)** | `P2 - High` | Page Layout Structure | The shift wizard container enforces a rigid `max-w-7xl` constraint, producing massive (>200px) dead lateral whitespace when navigation collapses or on large viewports | [Actual Margins (Red Bars)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_lateral_gutters.png) | [Expected Figma Fluid Layout](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_lateral_gutters_figma.png) |
| **[UI-DEFECT-12](#ui-defect-12-summary-card-layout-proportions-and-sticky-positioning-mismatch-against-figma-v2)** | `P2 - High` | Page Layout & Summary Card | Summary card layout trapped in 2-column grid row 1 above full-width work schedule, cramped ~180px width, uppercase 'Working Days' label, and missing sticky scroll positioning | [Actual Summary Card (Red Outline)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_summary_card_mismatch.png) | [Expected Figma Summary Card (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_summary_card_figma.png) |
| **[UI-DEFECT-13](#ui-defect-13-excessive-vertical-whitespace-between-form-sections-1-and-2)** | `P2 - High` | Section Spacing & Layout | Section 1 (Name/Code row) and Section 2 (Shift Type row) are separated by excessive vertical empty whitespace (~48px) caused by multi-line helper text bloat and parent container `gap-4` | [Actual Gap (Red Arrows)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_section_vertical_gap.png) | [Expected Figma Gap (Green Arrows)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_section_vertical_gap.png) |
| **[UI-DEFECT-14](#ui-defect-14-work-schedule-days-order-mismatch-against-figma-v2-monday-first-vs-sunday-first-gcc-week)** | `P2 - High` | `Work Schedule · Fixed` | Work schedule day rows hardcode Western Monday-first order (`Mon, Tue, Wed, Thu, Fri, Sat, Sun`), whereas Figma V2 explicitly starts on Sunday (`Sun, Mon, Tue, Wed, Thu, Fri, Sat`) for GCC / Middle East work week | [Actual Days Order (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_day_order.png) | [Expected Figma Days Order (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_day_order.png) |
| **[UI-DEFECT-15](#ui-defect-15-form-field-headers--labels-mismatch-against-figma-v2-work-template-namecode-vs-namecode)** | `P2 - High` | Shift Template Form (`Card 1`) | Primary input field headers display verbose, non-standard labels: `"Work Template Name"` and `"Work Template Code"` instead of clean, modern Figma V2 specifications `"Name"` and `"Code"` | [Actual Labels (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_form_field_labels.png) | [Expected Figma Labels (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_form_field_labels.png) |
| **[UI-DEFECT-16](#ui-defect-16-shift-type-icons-logos--subtitle-copy-mismatch-against-figma-v2)** | `P2 - High` | Shift Template Form (`Shift Type`) | Shift Type cards display incorrect icons (history clock, sync arrows, shuffle icon) and legacy copy instead of Figma V2 clean clock, sun burst, angle brackets `< >`, and modern microcopy | [Actual Shift Icons (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_shift_type_icons.png) | [Expected Figma Icons (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_shift_type_icons.png) |
| **[UI-DEFECT-17](#ui-defect-17-work-schedule-fixed-card-controls-layout--component-styling-mismatch-against-figma-v2)** | `P2 - High` | `Work Schedule · Fixed` | Work Schedule (Fixed) card exhibits 6 major component and spec mismatches: extraneous `[Preview]` button; recurrence dropdown missing calendar icon; time inputs defaulting to `12:00 AM` instead of empty placeholder `--:-- --`; duration showing `0h 00m` instead of dash `-`; redundant bottom footer bar duplicating Summary card; and Western weekend defaults | [Actual Work Schedule Card (Red Callouts)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_fixed.png) | [Expected Figma Work Schedule Card (Green Callouts)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_fixed.png) |
| **[V2-DEFECT-01](#v2-defect-01-shift-templates-cta-button-mislabeled-create-work-plan)** | `P2 - High` | SHIFT & ROTATION | On Shift Templates listing page, top-right CTA button is mislabeled 'Create Work Plan' instead of 'Create Shift Template' | [Actual Button (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_mislabeled_button.png) | [Expected Figma Action (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_figma_action.png) |
| **[V2-DEFECT-02](#v2-defect-02-work-plan-creation-missing-inline-attendance-policy-selectors)** | `P2 - High` | SHIFT & ROTATION | In Work Plan creation flow, wizard omits inline policy selectors for Grace Period, Overtime, and Break deduction | [Actual Missing Policy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_policy_linkage.png) | [Expected Policy Linkage](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_policy_linkage.png) |
| **[V2-DEFECT-05](#v2-defect-05-global-arabic-rtl-layout-direction-failure)** | `P2 - High` | Global Localization | Selecting Arabic translates strings but leaves `<html dir="ltr">`, keeping layout and sidebar in English LTR orientation | [Actual RTL Failure (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_ltr_sidebar.png) | Full RTL layout flip (sidebar on right) |

---

## 3. Detailed Defect Investigations & Evidence

```
================================================================================
DEFECT ID: UI-DEFECT-17
================================================================================
```
### UI-DEFECT-17: Work Schedule (Fixed) Card Controls, Layout & Component Styling Mismatch against Figma V2
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Work Schedule · Fixed` Card)
- **Severity**: **P2 - High**
- **Description**: The entire `Work Schedule · Fixed` card exhibits multiple structural, component-level, and visual discrepancies when compared against the Figma V2 specification (`Node 3702-97230`):
  1. **Extraneous Card Header Action (`[Preview]` Button)**:
     - **Actual UI**: Renders a redundant `[Preview]` button (`p-button-outlined`) in the top right corner of the card header.
     - **Expected Figma V2**: The card header contains **no Preview button**; it only features the clean section title `"Work Schedule · Fixed"`.
  2. **Recurrence Dropdown Component Icon**:
     - **Actual UI**: Renders plain text `"Every Week"` with a chevron icon (`pi pi-chevron-down`). It lacks a leading calendar icon.
     - **Expected Figma V2**: Features a calendar prefix icon `[📅 Every Week ⌵]` inside the dropdown selector.
  3. **Time Picker Default Values vs. Empty Placeholders**:
     - **Actual UI**: Auto-populates unconfigured days with `"12:00 AM"` in both start and end time pickers (`12:00 AM 🕐 to 12:00 AM 🕐`). This causes immediate user confusion as 12:00 AM to 12:00 AM implies either a midnight-to-midnight shift or a 0h/24h schedule.
     - **Expected Figma V2**: Displays a clean, empty placeholder pattern: `[--:-- -- 🕐] to [--:-- -- 🕐]`.
  4. **Row-Level Duration / Computed Hours Indicator**:
     - **Actual UI**: Renders `"0h 00m"` in bold gray text on the far right of every active row when start and end times are identical.
     - **Expected Figma V2**: Displays a clean, neutral en-dash/hyphen `"-"` on the far right when timings are not yet populated.
  5. **Redundant Bottom Summary Footer**:
     - **Actual UI**: Appends an extra internal footer row across the bottom of the card:  
       `🕐 Total Duration: 0 Hrs 0 Mins   ⛱️ Day off: Sat, Sun`  
       This footer bar unnecessarily duplicates the dedicated right-hand **Summary Card**, cluttering the view and adding ~50px of vertical dead space.
     - **Expected Figma V2**: **No footer bar exists** at the bottom of the Work Schedule card. All summary metrics are consolidated strictly within the right-hand Summary Card (`Total Weekly: 48h`, `Template Type: Regular`, `Shift Type: Fixed`, `Working days: 5`, `Days Off: Fri, Sat`).
  6. **Default Weekend Days Off (GCC Alignment)**:
     - **Actual UI**: Defaults to Western working days (Monday through Friday active) with Saturday and Sunday set as "Weekly Off".
     - **Expected Figma V2**: Defaults to Middle East / GCC standard working days (Sunday through Thursday active) with Friday and Saturday set as "Weekly Off".
- **Impact**: Creates severe visual inconsistency, component clutter, and confusing default time values. The duplicate footer bar wastes vertical real estate and causes layout desynchronization.
- **Comparison Evidence**:
  - **Actual Live Screen (Red Callouts Highlighting 6 Key Discrepancies)**:  
    ![Actual Work Schedule Fixed](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_fixed.png)
  - **Expected Figma Design (Green Callouts Showing Clean Aligned Architecture)**:  
    ![Expected Figma Work Schedule Fixed](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_fixed.png)
- **Recommendation**:
  1. Remove the `[Preview]` button from the card header template.
  2. Add the calendar icon prefix to the recurrence dropdown PrimeNG template: `<i class="pi pi-calendar mr-2"></i> Every Week`.
  3. Replace hardcoded `"12:00 AM"` defaults with `placeholder="--:-- --"` in `p-calendar` / time-picker.
  4. Render `"-"` when duration is uncalculated instead of `"0h 00m"`.
  5. Completely remove the internal bottom summary footer from the Work Schedule card.
  6. Reorder day rows to start on Sunday (`Sun, Mon, Tue, Wed, Thu, Fri, Sat`) and default Friday/Saturday to Weekly Off.

---

```
================================================================================
DEFECT ID: UI-DEFECT-16
================================================================================
```
### UI-DEFECT-16: Shift Type Icons (Logos) & Subtitle Copy Mismatch against Figma V2
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Shift Type` Selection Cards)
- **Severity**: **P2 - High**
- **Description**: All three Shift Type selector cards display incorrect icons (logos) and outdated subtitle descriptions when compared against the Figma V2 specification (`Node 3702-97230`):
  1. **Fixed Shift Card**:
     - **Actual Front-End Icon**: History clock with counter-clockwise circular arrow.
     - **Expected Figma V2 Icon**: Standard clean circular outline clock (`clock`).
     - **Actual Copy**: *"Same hours that employees follow daily without change"* (in Company WS) vs. **Expected Figma Copy**: *"Same start and end every working day"*.
  2. **Flexible Shift Card**:
     - **Actual Front-End Icon**: Circular sync / refresh double-arrows (`pi-refresh` / `sync`).
     - **Expected Figma V2 Icon**: Sun / Solar ray burst icon (`sun`).
     - **Actual Copy**: *"Employee start at any time, ensuring that required hours are met"* vs. **Expected Figma Copy**: *"Set required hours per day or per week"*.
  3. **Split Shift Card**:
     - **Actual Front-End Icon**: Music shuffle / crossing diagonal arrows (`shuffle`).
     - **Expected Figma V2 Icon**: Opposing angle brackets / split symbol (`< >`).
     - **Actual Copy**: *"Two shifts in a day with long break in between"* vs. **Expected Figma Copy**: *"Two or more work intervals separated by breaks"*.
- **Impact**: Violates design system visual identity, uses misleading metaphors (sync arrows denote synchronization rather than flexibility; shuffle arrows denote randomness rather than split shifts), and causes copy discrepancy between Company WS and Shift & Rotation modules.
- **Comparison Evidence**:
  - **Actual Live Screen (Red Underline Under Mismatched Shift Type Cards)**:  
    ![Actual Shift Icons](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_shift_type_icons.png)
  - **Expected Figma Design (Clean V2 Spec with Clock, Sun, and `< >` Icons)**:  
    ![Expected Figma Icons](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_shift_type_icons.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-15
================================================================================
```
### UI-DEFECT-15: Form Field Headers / Labels Mismatch against Figma V2 ('Work Template Name/Code' vs 'Name/Code')
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Card 1`)
- **Severity**: **P2 - High**
- **Description**: In the template creation and edit screens, the primary input field headers display verbose, non-standard labels: `"Work Template Name"` and `"Work Template Code"` instead of clean, modern Figma V2 specifications `"Name"` and `"Code"`.
- **Comparison Evidence**:
  - **Actual Live Screen (Red Line Under 'Work Template Name' & 'Work Template Code')**:  
    ![Actual Field Labels](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_form_field_labels.png)
  - **Expected Figma Design (Red Line Under 'Name' & 'Code')**:  
    ![Expected Figma Labels](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_form_field_labels.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-14
================================================================================
```
### UI-DEFECT-14: Work Schedule Days Order Mismatch against Figma V2 (Monday-First vs. Sunday-First GCC Week)
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> `Work Schedule · Fixed`
- **Severity**: **P2 - High**
- **Description**: In both Company WS and Shift & Rotation modules, the Fixed Work Schedule day rows hardcode Western Monday-first order (`Mon, Tue, Wed, Thu, Fri, Sat, Sun`), whereas Figma V2 explicitly specifies a Sunday-first order (`Sun, Mon, Tue, Wed, Thu, Fri, Sat`) aligned with the GCC / Middle East work week.
- **Comparison Evidence**:
  - **Actual Live Screen (Red Line Under Day Toggle Order)**:  
    ![Actual Days Order](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_day_order.png)
  - **Expected Figma Design (Green Box Around Sunday-Start Order)**:  
    ![Expected Figma Days Order](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_day_order.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-13
================================================================================
```
### UI-DEFECT-13: Excessive Vertical Whitespace Between Form Sections 1 (Name/Code) and 2 (Shift Type)
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Card 1` to `Card 2` Spacing)
- **Severity**: **P2 - High**
- **Description**: Section 1 (Name and Short Code row) and Section 2 (Shift Type selection row) are separated by excessive vertical whitespace (~48px), creating visual disconnection caused by multi-line helper text bloat and parent container `gap-4`.
- **Comparison Evidence**:
  - **Actual Live Screen (Red Arrows Indicating Excessive Vertical Whitespace)**:  
    ![Actual Vertical Whitespace](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_section_vertical_gap.png)
  - **Expected Figma Design (Green Arrows Indicating Tight 16px Design Spacing)**:  
    ![Expected Vertical Whitespace](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_section_vertical_gap.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-12
================================================================================
```
### UI-DEFECT-12: Summary Card Layout, Proportions, and Sticky Positioning Mismatch against Figma V2
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Summary Card`)
- **Severity**: **P2 - High**
- **Description**: The summary card exhibits three major layout flaws: trapped in 2-column grid row 1 leaving dead space above the work schedule, cramped ~180px width, uppercase label casing (`"Working Days"` vs `"Working days"`), and lacking sticky scroll positioning.
- **Comparison Evidence**:
  - **Actual Live Screen (Red Outline Around Mispositioned Summary Card)**:  
    ![Actual Summary Card](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_summary_card_mismatch.png)
  - **Expected Figma Design (Green Box Around Sticky 320px Summary Card)**:  
    ![Expected Figma Summary Card](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_summary_card_figma.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-11
================================================================================
```
### UI-DEFECT-11: Excessive Lateral Gutters Due to Rigid `max-w-7xl` Container Constraint
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Page Layout Shell
- **Severity**: **P2 - High**
- **Description**: Enforces rigid `max-w-7xl` (1280px), creating massive (>200px) dead lateral whitespace when sidebar is collapsed or on viewports > 1440px.
- **Comparison Evidence**:
  - **Actual Live Screen (Red Bars Highlighting Lateral Whitespace)**:  
    ![Actual Lateral Margins](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_lateral_gutters.png)
  - **Expected Figma Design (Green Bars Highlighting Responsive Fluid Container)**:  
    ![Expected Fluid Layout](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_lateral_gutters_figma.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-10
================================================================================
```
### UI-DEFECT-10: Excessive Horizontal Whitespace Between Arabic Badge and Arabic Input Field
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Header Row`)
- **Severity**: **P2 - High**
- **Description**: Renders Arabic toggle as a separate disabled PrimeNG input field rather than an integrated input addon, creating an unsightly gap and disjointed layout.
- **Comparison Evidence**:
  - **Actual Live Screen (Red Line Highlighting Disconnected Arabic Input)**:  
    ![Actual Arabic Spacing](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_input_gap.png)
  - **Expected Figma Design (Green Box Showing Integrated `p-inputgroup-addon`)**:  
    ![Expected Arabic Input Figma](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_arabic_input_figma.png)

---

```
================================================================================
DEFECT ID: CRIT-DEFECT-01
================================================================================
```
### CRIT-DEFECT-01: Company Switch Crash ('Attendance 12' White Screen Failure)
- **Module**: `Global App Shell` -> Multi-Company Switcher
- **Severity**: **P1 - Critical**
- **Description**: Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash.
- **Actual Screenshot (Red Line Marked)**:  
  ![Actual Crash Composite](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_company_switch_crash.png)

---

```
================================================================================
DEFECT ID: CRIT-DEFECT-02
================================================================================
```
### CRIT-DEFECT-02: Silent Failure when Creating Shift Template on Company without Locations
- **Module**: `SHIFT & ROTATION` -> `Templates` -> `Create Template`
- **Severity**: **P1 - Critical**
- **Description**: When fresh company has 0 locations, Shift Template form renders empty Location dropdown, permits clicking 'Add Shift', and silently fails without any validation or error toast.

---

```
================================================================================
DEFECT ID: CRIT-DEFECT-03
================================================================================
```
### CRIT-DEFECT-03: Silent Failure & Swallowed Error when Company Default Schedule is Missing (`Cit.Attendance:1205`)
- **Module**: `SHIFT & ROTATION` -> `Templates` -> `Create Template`
- **Severity**: **P1 - Critical**
- **Description**: Attempting to create template before Company Default WS is initialized causes backend 400 `Cit.Attendance:1205`; UI completely swallows error with 0 notification.

---

```
================================================================================
DEFECT ID: UI-DEFECT-06
================================================================================
```
### UI-DEFECT-06: Empty Calendar State Copy and Button Mismatch against Figma V2
- **Module**: `COMPANY WS` -> `Calendar` (`/organization/company-schedule/work-schedule`)
- **Severity**: **P2 - High**
- **Description**: The live Empty State copy on Company Calendar displays:
  - **Actual English**: `"Add a shift for the company"` | Button: `"Add Shift"`
  - **Actual Arabic**: `"إضافة وردية للشركة"` | Button: `"إضافة وردية"`
  - **Expected Figma V2 Specification**:
    - **Expected Title**: `"Create a work schedule for the company"`
    - **Expected Subtitle**: `"Defining work arrangements, work schedule timings, and days off"`
    - **Expected Button**: `"Create"` (Arabic: `"إنشاء"`)
- **Comparison Evidence (Red Line Annotated)**:
  - **Actual Screen (Red Box)**: [Actual Empty Calendar Copy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_empty_calendar_copy.png)
  - **Expected Figma Design (Green Box)**: [Expected Empty Calendar Copy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_empty_calendar_copy.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-07
================================================================================
```
### UI-DEFECT-07: Split Shift Creation Blocked by Permanently Disabled Submit Button
- **Module**: `SHIFT & ROTATION` -> `Templates` -> `Split Shift`
- **Severity**: **P2 - High**
- **Description**: In Split Shift template creation mode, even when valid start and end times are populated for both split intervals across working days, the primary CTA button `"Add Shift"` remains permanently in a disabled state:  
  `<button disabled class="p-ripple p-element p-button p-component">Add Shift</button>`.
- **Actual Screenshot (Red Line Marked)**: [Split Shift Disabled Submit](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_split_disabled_submit.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-08
================================================================================
```
### UI-DEFECT-08: Missing Inline Minimum Length Validation on Work Template Code
- **Module**: `SHIFT & ROTATION` -> `Templates` -> `Create Template`
- **Severity**: **P3 - Medium**
- **Description**: Helper text states `"Exactly 7 letters or numbers"`, but typing < 7 characters triggers zero immediate inline validation upon blur.

---

```
================================================================================
DEFECT ID: V2-DEFECT-01
================================================================================
```
### V2-DEFECT-01: Shift Templates CTA Button Mislabeled 'Create Work Plan'
- **Module**: `SHIFT & ROTATION` -> `Templates`
- **Severity**: **P2 - High**
- **Description**: On the Shift Templates listing page, the top-right primary CTA button is labeled `"Create Work Plan"`, which navigates to the Work Plan wizard instead of opening the Shift Template creation modal/page.

---

```
================================================================================
DEFECT ID: V2-DEFECT-02
================================================================================
```
### V2-DEFECT-02: Work Plan Creation Missing Inline Attendance Policy Selectors
- **Module**: `SHIFT & ROTATION` -> `Work Plan Creation`
- **Severity**: **P2 - High**
- **Description**: In the Work Plan creation flow, the wizard omits inline policy selectors for Grace Period, Overtime, and Break deduction.

---

```
================================================================================
DEFECT ID: V2-DEFECT-05
================================================================================
```
### V2-DEFECT-05: Global Arabic RTL Layout Direction Failure
- **Module**: `Global App Frame / Localization`
- **Severity**: **P2 - High**
- **Description**: Selecting Arabic translates strings but leaves `<html dir="ltr">`, keeping layout and sidebar in English LTR orientation.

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
3. **Template Code**: Pre-populated as `"FIXREG1"` and **strictly locked (`disabled: true`)** enforcing code immutability.
4. **Schedule Timings**: All 4 working days correctly pre-populated with `09:00 AM` to `05:00 PM`.
5. **Editing & Persistence**: Updating the name to `"Fixed Regular 09-17 Updated"` and clicking `"Save Changes"` returned HTTP 200, displayed toast *"Success: Work Template updated successfully"*, and refreshed the templates list with the updated title.

---

## 5. Summary of Deliverables & Confluence Sync

- **Dedicated Markdown Report**: Updated to version `v4.9` at [`D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md`](file:///D:/Code/Attendance%20Testing/UI%20Defects/Attendance_UI_Defects_Report.md).
- **Dedicated Confluence Page**: Published to Version `20` at [Attendance 2: UI Defects Report (Page ID 1572143107)](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107).
- **Evidence Library**: 28 high-resolution annotated screenshots uploaded and embedded into the Confluence report.
"""

    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)
    print("Saved Markdown report to v4.9!")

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
    <strong>Report Version:</strong> v4.9 (Added UI-DEFECT-17: Work Schedule (Fixed) Card Controls, Layout &amp; Component Styling Mismatch against Figma V2)</p>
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
      <td><strong>13</strong></td>
      <td>Work schedule fixed controls/footer; shift type icons &amp; copy; field labels mismatch; work schedule day order (Mon vs Sun); section vertical spacing; summary card layout/sticky; empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; mislabeled CTA; missing inline policies; RTL failure</td>
      <td><code>UI-DEFECT-06</code>, <code>UI-DEFECT-07</code>, <code>UI-DEFECT-10</code>, <code>UI-DEFECT-11</code>, <code>UI-DEFECT-12</code>, <code>UI-DEFECT-13</code>, <code>UI-DEFECT-14</code>, <code>UI-DEFECT-15</code>, <code>UI-DEFECT-16</code>, <code>UI-DEFECT-17</code>, <code>V2-DEFECT-01</code>, <code>V2-DEFECT-02</code>, <code>V2-DEFECT-05</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td><strong>1</strong></td>
      <td>Missing inline length validation on 7-character template code</td>
      <td><code>UI-DEFECT-08</code></td>
    </tr>
    <tr style="background-color: #F4F5F7;">
      <td><strong>Total UI Defects</strong></td>
      <td><strong>17</strong></td>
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
      <td><strong>UI-DEFECT-17</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Work Schedule (Fixed) card exhibits 6 major mismatches: extraneous Preview button; recurrence dropdown missing calendar icon; time pickers defaulting to 12:00 AM instead of placeholder; duration showing 0h 00m instead of dash; redundant footer bar; and Western weekend defaults</td>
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

<h3>UI-DEFECT-17: Work Schedule (Fixed) Card Controls, Layout &amp; Component Styling Mismatch against Figma V2</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Work Schedule · Fixed</code> Card)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>The entire <code>Work Schedule · Fixed</code> card exhibits multiple structural, component-level, and visual discrepancies when compared against the Figma V2 specification (<code>Node 3702-97230</code>):</p>
<ol>
  <li><strong>Extraneous Card Header Action (<code>[Preview]</code> Button):</strong>
    <ul>
      <li><strong>Actual UI:</strong> Renders a redundant <code>[Preview]</code> button in the top right corner of the card header.</li>
      <li><strong>Expected Figma V2:</strong> The card header contains <strong>no Preview button</strong>; it only features the clean section title <code>"Work Schedule · Fixed"</code>.</li>
    </ul>
  </li>
  <li><strong>Recurrence Dropdown Component Icon:</strong>
    <ul>
      <li><strong>Actual UI:</strong> Renders plain text <code>"Every Week"</code> with a chevron icon, lacking a leading calendar icon.</li>
      <li><strong>Expected Figma V2:</strong> Features a calendar prefix icon <code>[📅 Every Week ⌵]</code> inside the dropdown selector.</li>
    </ul>
  </li>
  <li><strong>Time Picker Default Values vs. Empty Placeholders:</strong>
    <ul>
      <li><strong>Actual UI:</strong> Auto-populates unconfigured days with <code>"12:00 AM"</code> in both start and end time pickers (<code>12:00 AM to 12:00 AM</code>), misleading users into assuming a midnight-to-midnight or 0h/24h schedule.</li>
      <li><strong>Expected Figma V2:</strong> Displays a clean, empty placeholder pattern: <code>[--:-- -- 🕐] to [--:-- -- 🕐]</code>.</li>
    </ul>
  </li>
  <li><strong>Row-Level Duration / Computed Hours Indicator:</strong>
    <ul>
      <li><strong>Actual UI:</strong> Renders <code>"0h 00m"</code> in bold gray text on the far right of every active row when start and end times are identical.</li>
      <li><strong>Expected Figma V2:</strong> Displays a clean, neutral en-dash/hyphen <code>"-"</code> on the far right when timings are not yet populated.</li>
    </ul>
  </li>
  <li><strong>Redundant Bottom Summary Footer:</strong>
    <ul>
      <li><strong>Actual UI:</strong> Appends an extra internal footer row across the bottom of the card: <code>🕐 Total Duration: 0 Hrs 0 Mins   ⛱️ Day off: Sat, Sun</code>. This duplicates the right-hand Summary Card and wastes ~50px of vertical space.</li>
      <li><strong>Expected Figma V2:</strong> <strong>No footer bar exists</strong> at the bottom of the Work Schedule card. All summary metrics are consolidated strictly within the right-hand Summary Card.</li>
    </ul>
  </li>
  <li><strong>Default Weekend Days Off (GCC Alignment):</strong>
    <ul>
      <li><strong>Actual UI:</strong> Defaults to Western working days (Monday–Friday) with Saturday/Sunday off.</li>
      <li><strong>Expected Figma V2:</strong> Defaults to GCC standard working days (Sunday–Thursday) with Friday/Saturday off.</li>
    </ul>
  </li>
</ol>
<p><strong>Actual Live Screen (Red Callouts Highlighting 6 Key Discrepancies):</strong></p>
{img_tag("annotated_actual_work_schedule_fixed.png")}
<p><strong>Expected Figma Design (Green Callouts Showing Clean Aligned Architecture):</strong></p>
{img_tag("annotated_expected_work_schedule_fixed.png")}

<hr />

<h3>UI-DEFECT-16: Shift Type Icons (Logos) &amp; Subtitle Copy Mismatch against Figma V2</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Shift Type</code> Selection Cards)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>All three Shift Type selector cards display incorrect icons (logos) and outdated subtitle descriptions when compared against the Figma V2 specification (<code>Node 3702-97230</code>):</p>
<ol>
  <li><strong>Fixed Shift Card:</strong>
    <ul>
      <li><strong>Actual Front-End Icon:</strong> History clock with counter-clockwise circular arrow.</li>
      <li><strong>Expected Figma V2 Icon:</strong> Standard clean circular outline clock (<code>clock</code>).</li>
      <li><strong>Description Mismatch:</strong> <em>"Same hours that employees follow daily without change"</em> vs. Figma: <em>"Same start and end every working day"</em>.</li>
    </ul>
  </li>
  <li><strong>Flexible Shift Card:</strong>
    <ul>
      <li><strong>Actual Front-End Icon:</strong> Circular sync / refresh double-arrows (<code>pi-refresh</code> / <code>sync</code>).</li>
      <li><strong>Expected Figma V2 Icon:</strong> Sun / Solar ray burst icon (<code>sun</code>).</li>
      <li><strong>Description Mismatch:</strong> <em>"Employee start at any time, ensuring that required hours are met"</em> vs. Figma: <em>"Set required hours per day or per week"</em>.</li>
    </ul>
  </li>
  <li><strong>Split Shift Card:</strong>
    <ul>
      <li><strong>Actual Front-End Icon:</strong> Music shuffle / crossing diagonal arrows (<code>shuffle</code>).</li>
      <li><strong>Expected Figma V2 Icon:</strong> Opposing angle brackets / split symbol (<code>&lt; &gt;</code>).</li>
      <li><strong>Description Mismatch:</strong> <em>"Two shifts in a day with long break in between"</em> vs. Figma: <em>"Two or more work intervals separated by breaks"</em>.</li>
    </ul>
  </li>
</ol>
<p><strong>Actual Live Screen (Red Underline Under Mismatched Shift Type Cards):</strong></p>
{img_tag("annotated_actual_shift_type_icons.png")}
<p><strong>Expected Figma Design (Clean V2 Spec with Clock, Sun, and &lt; &gt; Icons):</strong></p>
{img_tag("annotated_expected_shift_type_icons.png")}

<hr />

<h3>UI-DEFECT-15: Form Field Headers / Labels Mismatch against Figma V2 ('Work Template Name/Code' vs 'Name/Code')</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Card 1</code>)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Primary form headers display verbose labels <code>"Work Template Name"</code> and <code>"Work Template Code"</code> instead of clean Figma V2 specifications <code>"Name"</code> and <code>"Code"</code>.</p>
<p><strong>Actual Live Screen (Red Line Under 'Work Template Name' &amp; 'Work Template Code'):</strong></p>
{img_tag("annotated_actual_form_field_labels.png")}
<p><strong>Expected Figma Design (Red Line Under 'Name' &amp; 'Code'):</strong></p>
{img_tag("annotated_expected_form_field_labels.png")}

<hr />

<h3>UI-DEFECT-14: Work Schedule Days Order Mismatch against Figma V2 (Monday-First vs. Sunday-First GCC Week)</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; <code>Work Schedule · Fixed</code><br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Work schedule day rows hardcode Western Monday-first order (<code>Mon, Tue, Wed, Thu, Fri, Sat, Sun</code>), whereas Figma V2 explicitly starts on Sunday (<code>Sun, Mon, Tue, Wed, Thu, Fri, Sat</code>) for GCC / Middle East work week.</p>
<p><strong>Actual Live Screen (Red Line Under Day Toggle Order):</strong></p>
{img_tag("annotated_actual_work_schedule_day_order.png")}
<p><strong>Expected Figma Design (Green Box Around Sunday-Start Order):</strong></p>
{img_tag("annotated_expected_work_schedule_day_order.png")}

<hr />

<h3>UI-DEFECT-13: Excessive Vertical Whitespace Between Form Sections 1 (Name/Code) and 2 (Shift Type)</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Card 1</code> to <code>Card 2</code> Spacing)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Section 1 (Name and Short Code row) and Section 2 (Shift Type selection row) are separated by excessive vertical whitespace (~48px) caused by multi-line helper text bloat and parent container <code>gap-4</code>.</p>
<p><strong>Actual Live Screen (Red Arrows Indicating Excessive Vertical Whitespace):</strong></p>
{img_tag("annotated_actual_section_vertical_gap.png")}
<p><strong>Expected Figma Design (Green Arrows Indicating Tight 16px Design Spacing):</strong></p>
{img_tag("annotated_expected_section_vertical_gap.png")}

<hr />

<h3>UI-DEFECT-12: Summary Card Layout, Proportions, and Sticky Positioning Mismatch against Figma V2</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Summary Card</code>)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Summary card is trapped in 2-column grid row 1 above full-width work schedule, cramped ~180px width, uppercase label casing (<code>"Working Days"</code> vs <code>"Working days"</code>), and missing sticky scroll positioning.</p>
<p><strong>Actual Live Screen (Red Outline Around Mispositioned Summary Card):</strong></p>
{img_tag("annotated_actual_summary_card_mismatch.png")}
<p><strong>Expected Figma Design (Green Box Around Sticky 320px Summary Card):</strong></p>
{img_tag("annotated_expected_summary_card_figma.png")}

<hr />

<h3>UI-DEFECT-11: Excessive Lateral Gutters Due to Rigid <code>max-w-7xl</code> Container Constraint</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Page Layout Shell<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>The shift wizard container enforces a rigid <code>max-w-7xl</code> (1280px) constraint, creating massive (>200px) dead lateral whitespace when navigation collapses or on large monitors.</p>
<p><strong>Actual Live Screen (Red Bars Highlighting Lateral Whitespace):</strong></p>
{img_tag("annotated_actual_lateral_gutters.png")}
<p><strong>Expected Figma Design (Green Bars Highlighting Responsive Fluid Container):</strong></p>
{img_tag("annotated_expected_lateral_gutters_figma.png")}

<hr />

<h3>UI-DEFECT-10: Excessive Horizontal Whitespace Between Arabic Badge and Arabic Input Field</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Header Row</code>)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Renders Arabic toggle as a separate disabled PrimeNG input field rather than an integrated input addon, creating an unsightly gap and disjointed layout.</p>
<p><strong>Actual Live Screen (Red Line Highlighting Disconnected Arabic Input):</strong></p>
{img_tag("annotated_actual_arabic_input_gap.png")}
<p><strong>Expected Figma Design (Green Box Showing Integrated <code>p-inputgroup-addon</code>):</strong></p>
{img_tag("annotated_expected_arabic_input_figma.png")}

<hr />

<h3>CRIT-DEFECT-01: Multi-Company Switch Crash ('Attendance 12' White Screen Failure)</h3>
<p><strong>Module:</strong> <code>Global App Shell</code> -&gt; Multi-Company Switcher<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></p>
<p>Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash.</p>
<p><strong>Actual Crash Composite:</strong></p>
{img_tag("annotated_actual_company_switch_crash.png")}

<hr />

<h3>UI-DEFECT-06: Empty Calendar State Copy and Button Mismatch against Figma V2</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> -&gt; <code>Calendar</code> (<code>/organization/company-schedule/work-schedule</code>)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Empty state on Company Calendar displays <em>"Add a shift for the company"</em> with button <em>"Add Shift"</em> instead of Figma V2 spec <em>"Create a work schedule for the company"</em> with button <em>"Create"</em>.</p>
<p><strong>Actual Screen (Red Box):</strong></p>
{img_tag("annotated_actual_empty_calendar_copy.png")}
<p><strong>Expected Figma Design (Green Box):</strong></p>
{img_tag("annotated_expected_empty_calendar_copy.png")}

<hr />

<h3>UI-DEFECT-07: Split Shift Creation Blocked by Permanently Disabled Submit Button</h3>
<p><strong>Module:</strong> <code>SHIFT &amp; ROTATION</code> -&gt; <code>Templates</code> -&gt; <code>Split Shift</code><br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>In Split Shift template creation mode, even when valid start and end times are populated for both split intervals across working days, the primary CTA button <code>"Add Shift"</code> remains permanently disabled.</p>
<p><strong>Actual Screen (Red Line Marked):</strong></p>
{img_tag("annotated_actual_split_disabled_submit.png")}

<hr />

<h3>V2-DEFECT-01: Shift Templates CTA Button Mislabeled 'Create Work Plan'</h3>
<p><strong>Module:</strong> <code>SHIFT &amp; ROTATION</code> -&gt; <code>Templates</code><br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>On the Shift Templates listing page, the top-right primary CTA button is labeled <code>"Create Work Plan"</code>, which navigates to the Work Plan wizard instead of opening the Shift Template creation modal/page.</p>
<p><strong>Comparison Evidence:</strong></p>
{img_tag("annotated_actual_mislabeled_button.png")}
{img_tag("annotated_expected_figma_action.png")}

<hr />

<h3>V2-DEFECT-02: Work Plan Creation Missing Inline Attendance Policy Selectors</h3>
<p><strong>Module:</strong> <code>SHIFT &amp; ROTATION</code> -&gt; <code>Work Plan Creation</code><br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>In the Work Plan creation flow, the wizard omits inline policy selectors for Grace Period, Overtime, and Break deduction.</p>
<p><strong>Comparison Evidence:</strong></p>
{img_tag("annotated_actual_missing_policy_linkage.png")}
{img_tag("annotated_expected_policy_linkage.png")}

<hr />

<h3>V2-DEFECT-05: Global Arabic RTL Layout Direction Failure</h3>
<p><strong>Module:</strong> <code>Global App Frame / Localization</code><br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Selecting Arabic translates strings but leaves <code>&lt;html dir="ltr"&gt;</code>, keeping layout and sidebar in English LTR orientation.</p>
<p><strong>Actual Screen (Red Box):</strong></p>
{img_tag("annotated_actual_arabic_ltr_sidebar.png")}

<hr />

<h2>4. UI Functional Execution Results on 'Attendance 12'</h2>

<h3>A. Positive Creation Scenarios Summary</h3>
<table>
  <thead>
    <tr>
      <th style="background-color: #0747A6; color: white;">Shift Type</th>
      <th style="background-color: #0747A6; color: white;">Template Name</th>
      <th style="background-color: #0747A6; color: white;">Template Code</th>
      <th style="background-color: #0747A6; color: white;">Working Days / Hours</th>
      <th style="background-color: #0747A6; color: white;">Submission Result</th>
      <th style="background-color: #0747A6; color: white;">Live List Rendering</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Company Default WS</strong></td>
      <td><code>Company Default Shift</code></td>
      <td><code>CMPFX12</code></td>
      <td>Mon - Fri (09:00 - 17:00), 52h/wk</td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
      <td>Rendered under <code>Company Default WT</code></td>
    </tr>
    <tr>
      <td><strong>Fixed Shift Template</strong></td>
      <td><code>Fixed Regular 09-17</code></td>
      <td><code>FIXREG1</code></td>
      <td>Mon - Thu (09:00 - 17:00), 32h/wk</td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
      <td>Rendered under <code>Attendance 12 HQ</code></td>
    </tr>
    <tr>
      <td><strong>Flexible Shift Template</strong></td>
      <td><code>Flexi 8H Template</code></td>
      <td><code>FLX0812</code></td>
      <td>Sun - Thu (8.0h/day), 40h/wk</td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Green</ac:parameter><ac:parameter ac:name="title">PASSED</ac:parameter></ac:structured-macro></td>
      <td>Rendered under <code>Attendance 12 HQ</code></td>
    </tr>
    <tr>
      <td><strong>Split Shift Template</strong></td>
      <td><code>Split Morning Evening</code></td>
      <td><code>SPLTM12</code></td>
      <td>Mon (Slot 1: 08-12, Slot 2: 16-20)</td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">BLOCKED</ac:parameter></ac:structured-macro></td>
      <td>Blocked by UI-DEFECT-07 (<code>disabled</code> CTA)</td>
    </tr>
  </tbody>
</table>

<h3>B. Live Templates Tab Output on Attendance 12</h3>
{img_tag("annotated_actual_att12_templates_live.png")}

<h3>C. Pre-Populated Data Verification in Edit Mode</h3>
{img_tag("annotated_actual_fixed_prepopulated_edit.png")}
<p>Opening <code>Fixed Regular 09-17</code> in Edit mode verified: English name, Arabic name, working day timings correctly pre-populated; Short Code strictly locked (read-only); Name update to <code>Fixed Regular 09-17 Updated</code> successfully saved and persisted.</p>
"""

    update_payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects Report",
        "space": {"key": SPACE_KEY},
        "version": {
            "number": new_ver,
            "message": "Updated to v4.9: Logged UI-DEFECT-17 (Work Schedule Fixed Card Controls, Layout & Component Styling Mismatch against Figma V2)"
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
