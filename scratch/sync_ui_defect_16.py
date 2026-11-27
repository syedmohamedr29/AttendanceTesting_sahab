# -*- coding: utf-8 -*-
import os
import json
import requests
from confluence_client import ConfluenceClient

MD_PATH = "D:/Code/Attendance Testing/UI Defects/Attendance_UI_Defects_Report.md"
PAGE_ID = "1572143107"
SPACE_KEY = "Testing"

def update_reports():
    print("=== Syncing UI-DEFECT-16 to MD Report v4.8 & Confluence Version 19 ===")

    # -------------------------------------------------------------
    # 1. MARKDOWN REPORT CONTENT
    # -------------------------------------------------------------
    md_content = r"""# Attendance 2: UI Defects Report (V2 Scheduler & Policy — Shift Template Testing on Attendance 12)

**Figma Design Reference**: [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Tested Companies**: `Attendance 1` & `Attendance 12` (Fresh Unpopulated Context)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v4.8 (Added UI-DEFECT-16: Shift Type Icons & Subtitle Copy Mismatch against Figma V2)  

---

## 1. Executive Summary & Defect Overview

Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal `https://sp.dev.zoolwork.com` on the fresh, unpopulated company **Attendance 12** (`3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc`), strictly evaluated against the new Figma specification **`V2_Scheduler & Policy` (Node 3702-97230)**.

### Defect Metric Breakdown: Total Active UI Defects = 16 Issues

| Defect Severity | Count | Primary Impact Areas | Defect IDs |
| :--- | :---: | :--- | :--- |
| **P1 - Critical** | **3** | DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing | `CRIT-DEFECT-01`, `CRIT-DEFECT-02`, `CRIT-DEFECT-03` |
| **P2 - High** | **12** | Shift type icons & copy; field label mismatch; work schedule day order; section vertical spacing; summary card layout/sticky; empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; mislabeled CTA; missing inline policies; RTL failure | `UI-DEFECT-06`, `UI-DEFECT-07`, `UI-DEFECT-10`, `UI-DEFECT-11`, `UI-DEFECT-12`, `UI-DEFECT-13`, `UI-DEFECT-14`, `UI-DEFECT-15`, `UI-DEFECT-16`, `V2-DEFECT-01`, `V2-DEFECT-02`, `V2-DEFECT-05` |
| **P3 - Medium** | **1** | Missing inline length validation on 7-character template code | `UI-DEFECT-08` |
| **Total Defects** | **16** | End-to-end user journeys across Company WS, Shift & Rotation, Localization, and Layout | |

---

## 2. Master Defect Matrix (With Red-Line Annotated Screenshots)

| Defect ID | Severity | Target Module | Defect Summary | Actual Screenshot (Red Line Marked) | Expected Specification (Figma V2) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[CRIT-DEFECT-01](#crit-defect-01-company-switch-crash-attendance-12-white-screen-failure)** | `P1 - Critical` | Global / Multi-Company | Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash | [Actual Crash Composite](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_company_switch_crash.png) | Seamless switch in app state without DOM unmount |
| **[CRIT-DEFECT-02](#crit-defect-02-silent-failure-when-creating-shift-template-on-company-without-locations)** | `P1 - Critical` | SHIFT & ROTATION | When fresh company has 0 locations, Shift Template form renders empty Location dropdown, permits clicking 'Add Shift', and silently fails without any validation or error toast | [Actual Silent Failure](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Form must require location or auto-create default; clear inline error |
| **[CRIT-DEFECT-03](#crit-defect-03-silent-failure-when-company-default-schedule-is-missing-citattendance1205)** | `P1 - Critical` | SHIFT & ROTATION | Attempting to create template before Company Default WS is initialized causes backend 400 `Cit.Attendance:1205`; UI completely swallows error with 0 notification | [Actual Error Traced](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Actionable error banner / modal guiding user to create Company Default first |
| **[UI-DEFECT-06](#ui-defect-06-empty-calendar-state-copy-and-button-mismatch-against-figma-v2)** | `P2 - High` | COMPANY WS | Company Calendar empty state displays 'Add a shift for the company' with button 'Add Shift' instead of Figma spec 'Create a work schedule for the company' with button 'Create' | [Actual Copy (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_empty_calendar_copy.png) | [Expected Figma Copy (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_empty_calendar_copy.png) |
| **[UI-DEFECT-07](#ui-defect-07-split-shift-creation-blocked-by-permanently-disabled-submit-button)** | `P2 - High` | SHIFT & ROTATION | In Split Shift mode, even when valid start and end times are populated for both split intervals across working days (e.g. Slot 1: 08:00 AM - 12:00 PM, Slot 2: 04:00 PM - 08:00 PM), and Name, Code (`SPLTM12`), and Location (`Attendance 12 HQ`) are selected, the primary CTA button 'Add Shift' remains permanently disabled | [Actual Split Disabled (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_split_disabled_submit.png) | Form must validate both intervals and enable 'Add Shift' |
| **[UI-DEFECT-08](#ui-defect-08-missing-inline-minimum-length-validation-on-work-template-code)** | `P3 - Medium` | SHIFT & ROTATION | Helper text mandates 'Exactly 7 letters or numbers', but entering fewer characters (e.g. 'ABC') leaves field `ng-valid` without immediate client-side validation | [Actual Code Validation](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/attendance_12/att12_fixed_ready.png) | Immediate inline validation error when length != 7 |
| **[UI-DEFECT-10](#ui-defect-10-excessive-spacing-and-detached-layout-between-arabic-addon-and-arabic-input)** | `P2 - High` | SHIFT & ROTATION / COMPANY WS | Spacing between Arabic badge and Arabic input is excessive due to detached `<input disabled>` hack instead of seamless compound `p-inputgroup-addon` as per Figma | [Actual Spacing (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_name_spacing.png) | [Expected Figma Addon (Red Circle)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_arabic_name_spacing.png) |
| **[UI-DEFECT-11](#ui-defect-11-excessive-left-and-right-horizontal-gutters--rigid-max-width-trapping-content)** | `P2 - High` | COMPANY WS / SHIFT & ROTATION | Layout container enforces rigid `max-width: 1280px` inside `px-5`, creating excessive dead whitespace on left and right borders when sidebar collapses or on wide monitors | [Actual Gutters (Red Lines)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_left_right_padding.png) | [Expected Figma Fluid Layout](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_left_right_padding.png) |
| **[UI-DEFECT-12](#ui-defect-12-summary-card-layout-proportions--sticky-positioning-mismatch-against-figma-v2)** | `P2 - High` | COMPANY WS / SHIFT & ROTATION | Summary card suffers from broken 2-column layout integration, cramped width (~180px vs 280px), row-1 trapping above full-width work schedule, capitalization error, and lack of sticky positioning | [Actual Summary Card (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_summary_card_mismatch.png) | [Expected Figma Summary Card (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_summary_card_figma.png) |
| **[UI-DEFECT-13](#ui-defect-13-excessive-vertical-spacing-between-form-sections-1-namecode-and-2-shift-type)** | `P2 - High` | COMPANY WS / SHIFT & ROTATION | Excessive vertical empty space (~48px) separating the Name/Code row from the Shift Type selector cards inside Card 1 due to multi-line helper text and bloated gap-4 | [Actual Vertical Gap (Red Arrows)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_section_vertical_gap.png) | [Expected Figma Compact Margin (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_section_vertical_gap.png) |
| **[UI-DEFECT-14](#ui-defect-14-work-schedule-days-order-mismatch-against-figma-v2-monday-first-vs-sunday-first-gcc-week)** | `P2 - High` | COMPANY WS / SHIFT & ROTATION | Work schedule daily rows render in Western Monday-first order (Mon -> Sun) instead of Figma V2 GCC standard Sunday-first order (Sun -> Sat) | [Actual Day Order (Red Arrow)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_day_order.png) | [Expected Figma Day Order (Green Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_day_order.png) |
| **[UI-DEFECT-15](#ui-defect-15-form-field-headers--labels-mismatch-against-figma-v2-work-template-namecode-vs-namecode)** | `P2 - High` | COMPANY WS / SHIFT & ROTATION | Primary form headers display verbose labels 'Work Template Name' and 'Work Template Code' instead of clean Figma V2 specifications 'Name' and 'Code' | [Actual Field Labels (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_form_field_labels.png) | [Expected Figma Labels (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_form_field_labels.png) |
| **[UI-DEFECT-16](#ui-defect-16-shift-type-icons-logos--subtitle-copy-mismatch-against-figma-v2)** | `P2 - High` | COMPANY WS / SHIFT & ROTATION | All three Shift Type selector cards render incorrect icons (history clock, sync arrows, shuffle) and outdated copy instead of Figma V2 specs (clean clock, sun, angle brackets) | [Actual Shift Icons (Red Line)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_shift_type_icons.png) | [Expected Figma Icons (Clean Spec)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_shift_type_icons.png) |
| **[V2-DEFECT-01](#v2-defect-01-shift-templates-cta-button-mislabeled-create-work-plan)** | `P2 - High` | SHIFT & ROTATION | Action button on Shift Templates tab is mislabeled 'Create Work Plan' instead of 'Create Shift Template' | [Actual Button (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_mislabeled_button.png) | [Expected Figma Action (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_figma_action.png) |
| **[V2-DEFECT-02](#v2-defect-02-work-plan-creation-missing-inline-attendance-policy-selectors)** | `P2 - High` | SHIFT & ROTATION | Work Plan creation wizard omits inline attendance policy selectors (Grace Period, OT, Break) prescribed in Figma V2 | [Actual Missing Policy (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_policy_linkage.png) | [Expected Policy Linkage (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_policy_linkage.png) |
| **[V2-DEFECT-05](#v2-defect-05-global-arabic-rtl-layout-direction-failure)** | `P2 - High` | Global Localization | Arabic culture translates strings but fails to switch html dir to 'rtl' (retains dir='ltr' lang='en'); navigation sidebar remains pinned to left | [Actual Arabic (Red Box)](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_ltr_sidebar.png) | Figma V2 RTL Layout Spec (Right-pinned sidebar) |

---

## 3. Detailed Defect Investigations & Evidence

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
- **Recommendation**:
  Update the SVG asset definitions in `app-zw-svg-icon` and synchronize card copy to match Figma V2:
  ```html
  <!-- Fixed Card: Standard Clock SVG -->
  <!-- Flexible Card: Sun SVG with radiating rays -->
  <!-- Split Card: Opposing Angle Brackets < > SVG -->
  ```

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
- **Description**: In the Work Schedule daily rows, the frontend hardcodes Western Monday-first ordering (`Mon, Tue, Wed, Thu, Fri, Sat, Sun`) instead of the Middle East / GCC standard Sunday-first work week (`Sun, Mon, Tue, Wed, Thu, Fri, Sat`) specified in Figma V2 (`Node 3702-97230`).
- **Comparison Evidence**:
  - **Actual Live Screen (Red Vertical Arrow on Mon -> Sun Order)**:  
    ![Actual Day Order](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_day_order.png)
  - **Expected Figma Design (Green Box Highlighting Sunday-First Order)**:  
    ![Expected Figma Day Order](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_day_order.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-13
================================================================================
```
### UI-DEFECT-13: Excessive Vertical Spacing Between Form Sections 1 (Name/Code) and 2 (Shift Type)
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Card 1`)
- **Severity**: **P2 - High**
- **Description**: Inside Card 1 of the shift template creation form, there is excessive vertical empty whitespace (~48px) separating the `Work Template Name` / `Work Template Code` row (Section 1) from the `Shift Type` selector cards (Section 2) due to multi-line helper text bloat and a wide `gap-4` container.
- **Comparison Evidence**:
  - **Actual Live Screen (Red Arrows on ~48px Void)**:  
    ![Actual Vertical Gap](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_section_vertical_gap.png)
  - **Expected Figma Design (Green Box on Compact 16px Margin)**:  
    ![Expected Figma Gap](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_section_vertical_gap.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-12
================================================================================
```
### UI-DEFECT-12: Summary Card Layout, Proportions & Sticky Positioning Mismatch against Figma V2
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Shift Template Form (`Summary` Card)
- **Severity**: **P2 - High**
- **Description**: The Summary card on the right of the template creation form exhibits severe architectural and visual discrepancies when compared to the Figma V2 specification (`Node 3702-97230`): broken 2-column grid integration, cramped width (~180px vs 280px in Figma), row-1 trapping above full-width work schedule, capitalization error, and lack of sticky positioning.
- **Comparison Evidence**:
  - **Actual Live Portal (Red Box on Squeezed, Trapped Summary Card)**:  
    ![Actual Summary Card](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_summary_card_mismatch.png)
  - **Expected Figma Design (Green Box on Fluid, 2-Column Summary Card)**:  
    ![Expected Figma Summary Card](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_summary_card_figma.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-10
================================================================================
```
### UI-DEFECT-10: Excessive Spacing and Detached Layout between Arabic Addon and Arabic Input
- **Module**: `SHIFT & ROTATION` & `COMPANY WS` -> Shift Template Form (`Name` / `Work Template Name`)
- **Severity**: **P2 - High**
- **Description**: In the template creation and edit forms, the Arabic name field exhibits excessive spacing and unnatural separation between the `"Arabic"` indicator badge and the Arabic text input box (detached disabled input hack vs seamless compound <code>p-inputgroup-addon</code> as per Figma).
- **Comparison Evidence**:
  - **Actual Screen (Red Line Under Spacing)**:  
    ![Actual Arabic Spacing](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_name_spacing.png)
  - **Expected Figma Specification (Red Circled Compound Addon)**:  
    ![Expected Figma Addon](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_arabic_name_spacing.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-11
================================================================================
```
### UI-DEFECT-11: Excessive Left and Right Horizontal Gutters / Rigid Max-Width Trapping Content
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Layout Container (`/organization/company-schedule/work-schedule/create-work-schedule` & `/attendance/ShiftsRotation/templates/create`)
- **Severity**: **P2 - High**
- **Description**: Layout container traps cards within a rigid `max-width: 1280px` constraint combined with `.px-5 ws-page` (`padding: 0 32px`), causing massive, empty horizontal bands (>200px of dead white space on both the left and right sides) when sidebar collapses or on wide monitors.
- **Comparison Evidence**:
  - **Actual Live Portal (Red Lines on Lateral White Space)**:  
    ![Actual Gutters](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_left_right_padding.png)
  - **Expected Figma Design (Fluid Symmetrical Padding)**:  
    ![Expected Figma Layout](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_left_right_padding.png)

---

```
================================================================================
DEFECT ID: CRIT-DEFECT-01
================================================================================
```
### CRIT-DEFECT-01: Company Switch Crash (Attendance 12 White Screen Failure)
- **Module**: `Global / Multi-Company Switching`
- **Severity**: **P1 - Critical**
- **Description**: Switching company context in the top-header dropdown to `Attendance 12` triggers an unhandled HTTP 404 response in the Angular application router, resulting in total DOM destruction and an unrecoverable blank white screen.
- **Actual Screenshot (Red Box Around White Crash)**:  
  ![Actual Crash](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_company_switch_crash.png)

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
- **Description**: The input helper text explicitly states: `"Exactly 7 letters or numbers. It cannot be changed later."` However, typing fewer characters (e.g. `"ABC"`) does not trigger any client-side `ng-invalid` styling or validation message upon blur. The UI waits until submission or async short-code availability check, violating immediate inline validation principles.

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
- **Comparison Evidence**:
  - **Actual (Red Box)**: [Actual Button](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_mislabeled_button.png)
  - **Expected (Red Box)**: [Expected Figma Action](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_figma_action.png)

---

```
================================================================================
DEFECT ID: V2-DEFECT-02
================================================================================
```
### V2-DEFECT-02: Work Plan Creation Missing Inline Attendance Policy Selectors
- **Module**: `SHIFT & ROTATION` -> `Work Plan Creation`
- **Severity**: **P2 - High**
- **Description**: In the Work Plan creation flow, the wizard omits inline policy selectors for Grace Period, Overtime, and Break deduction, preventing users from linking attendance policies during plan assignment.
- **Comparison Evidence**:
  - **Actual (Red Box)**: [Actual Missing Policy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_policy_linkage.png)
  - **Expected (Red Box)**: [Expected Policy Linkage](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_policy_linkage.png)

---

```
================================================================================
DEFECT ID: V2-DEFECT-05
================================================================================
```
### V2-DEFECT-05: Global Arabic RTL Layout Direction Failure
- **Module**: `Global App Frame / Localization`
- **Severity**: **P2 - High**
- **Description**: When switching language to Arabic, strings translate correctly into Arabic, but the portal fails to set `<html dir="rtl">`. The entire layout, sidebar, and grid remain left-pinned in LTR orientation.
- **Actual Screenshot (Red Box)**:  
  ![Arabic RTL Failure](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_ltr_sidebar.png)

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

- **Dedicated Markdown Report**: Updated to version `v4.8` at [`D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md`](file:///D:/Code/Attendance%20Testing/UI%20Defects/Attendance_UI_Defects_Report.md).
- **Dedicated Confluence Page**: Published to Version `19` at [Attendance 2: UI Defects Report (Page ID 1572143107)](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107).
- **Evidence Library**: 26 high-resolution annotated screenshots uploaded and embedded into the Confluence report.
"""

    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)
    print("Saved Markdown report to v4.8!")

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
    <strong>Report Version:</strong> v4.8 (Added UI-DEFECT-16: Shift Type Icons &amp; Subtitle Copy Mismatch against Figma V2)</p>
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
      <td><strong>12</strong></td>
      <td>Shift type icons &amp; copy mismatch; field labels mismatch; work schedule day order; section vertical spacing; summary card layout/sticky; empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; mislabeled CTA; missing inline policies; RTL failure</td>
      <td><code>UI-DEFECT-06</code>, <code>UI-DEFECT-07</code>, <code>UI-DEFECT-10</code>, <code>UI-DEFECT-11</code>, <code>UI-DEFECT-12</code>, <code>UI-DEFECT-13</code>, <code>UI-DEFECT-14</code>, <code>UI-DEFECT-15</code>, <code>UI-DEFECT-16</code>, <code>V2-DEFECT-01</code>, <code>V2-DEFECT-02</code>, <code>V2-DEFECT-05</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td><strong>1</strong></td>
      <td>Missing inline length validation on 7-character template code</td>
      <td><code>UI-DEFECT-08</code></td>
    </tr>
    <tr style="background-color: #F4F5F7;">
      <td><strong>Total UI Defects</strong></td>
      <td><strong>16</strong></td>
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
      <th style="background-color: #0747A6; color: white;">Target Module</th>
      <th style="background-color: #0747A6; color: white;">Defect Summary</th>
      <th style="background-color: #0747A6; color: white;">Actual Screenshot (Red Line Marked)</th>
      <th style="background-color: #0747A6; color: white;">Expected Specification (Figma V2)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>CRIT-DEFECT-01</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
      <td>Global / Multi-Company</td>
      <td>Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash</td>
      <td>{img_tag("annotated_actual_company_switch_crash.png")}</td>
      <td>Seamless switch in app state without DOM unmount</td>
    </tr>
    <tr>
      <td><strong>CRIT-DEFECT-02</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>When fresh company has 0 locations, Shift Template form renders empty Location dropdown, permits clicking 'Add Shift', and silently fails without any validation or error toast</td>
      <td>{img_tag("att12_fixed_ready.png")}</td>
      <td>Form must require location or auto-create default; clear inline error</td>
    </tr>
    <tr>
      <td><strong>CRIT-DEFECT-03</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Attempting to create template before Company Default WS is initialized causes backend 400 <code>Cit.Attendance:1205</code>; UI completely swallows error with 0 notification</td>
      <td>{img_tag("att12_fixed_ready.png")}</td>
      <td>Actionable error banner / modal guiding user to create Company Default first</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-06</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>COMPANY WS</td>
      <td>Company Calendar empty state displays 'Add a shift for the company' with button 'Add Shift' instead of Figma spec 'Create a work schedule for the company' with button 'Create'</td>
      <td>{img_tag("annotated_actual_empty_calendar_copy.png")}</td>
      <td>{img_tag("annotated_expected_empty_calendar_copy.png")}</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-07</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>In Split Shift mode, even when valid start and end times are populated for both split intervals across working days (e.g. Slot 1: 08:00 AM - 12:00 PM, Slot 2: 04:00 PM - 08:00 PM), and Name, Code (<code>SPLTM12</code>), and Location (<code>Attendance 12 HQ</code>) are selected, the primary CTA button "Add Shift" remains permanently in a disabled state</td>
      <td>{img_tag("annotated_actual_split_disabled_submit.png")}</td>
      <td>Form must validate both intervals and enable 'Add Shift'</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-08</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Helper text mandates 'Exactly 7 letters or numbers', but entering fewer characters (e.g. 'ABC') leaves field <code>ng-valid</code> without immediate client-side validation</td>
      <td>{img_tag("att12_fixed_ready.png")}</td>
      <td>Immediate inline validation error when length != 7</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-10</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION / COMPANY WS</td>
      <td>Spacing between Arabic badge and Arabic input is excessive due to detached <code>&lt;input disabled&gt;</code> hack instead of seamless compound <code>p-inputgroup-addon</code> as per Figma</td>
      <td>{img_tag("annotated_actual_arabic_name_spacing.png")}</td>
      <td>{img_tag("annotated_expected_arabic_name_spacing.png")}</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-11</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>COMPANY WS / SHIFT &amp; ROTATION</td>
      <td>Layout container enforces rigid <code>max-width: 1280px</code> inside <code>px-5</code>, creating excessive dead whitespace on left and right borders when sidebar collapses or on wide monitors</td>
      <td>{img_tag("annotated_actual_left_right_padding.png")}</td>
      <td>{img_tag("annotated_expected_left_right_padding.png")}</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-12</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>COMPANY WS / SHIFT &amp; ROTATION</td>
      <td>Summary card suffers from broken 2-column layout integration, cramped width (~180px vs 280px), row-1 trapping above full-width work schedule, capitalization error, and lack of sticky positioning</td>
      <td>{img_tag("annotated_actual_summary_card_mismatch.png")}</td>
      <td>{img_tag("annotated_expected_summary_card_figma.png")}</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-13</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>COMPANY WS / SHIFT &amp; ROTATION</td>
      <td>Excessive vertical empty space (~48px) separating the Name/Code row from the Shift Type selector cards inside Card 1 due to multi-line helper text and bloated gap-4</td>
      <td>{img_tag("annotated_actual_section_vertical_gap.png")}</td>
      <td>{img_tag("annotated_expected_section_vertical_gap.png")}</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-14</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>COMPANY WS / SHIFT &amp; ROTATION</td>
      <td>Work schedule daily rows render in Western Monday-first order (Mon -> Sun) instead of Figma V2 GCC standard Sunday-first order (Sun -> Sat)</td>
      <td>{img_tag("annotated_actual_work_schedule_day_order.png")}</td>
      <td>{img_tag("annotated_expected_work_schedule_day_order.png")}</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-15</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>COMPANY WS / SHIFT &amp; ROTATION</td>
      <td>Primary form headers display verbose labels 'Work Template Name' and 'Work Template Code' instead of clean Figma V2 specifications 'Name' and 'Code'</td>
      <td>{img_tag("annotated_actual_form_field_labels.png")}</td>
      <td>{img_tag("annotated_expected_form_field_labels.png")}</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-16</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>COMPANY WS / SHIFT &amp; ROTATION</td>
      <td>All three Shift Type selector cards render incorrect icons (history clock, sync arrows, shuffle) and outdated copy instead of Figma V2 specs (clean clock, sun, angle brackets)</td>
      <td>{img_tag("annotated_actual_shift_type_icons.png")}</td>
      <td>{img_tag("annotated_expected_shift_type_icons.png")}</td>
    </tr>
    <tr>
      <td><strong>V2-DEFECT-01</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Action button on Shift Templates tab is mislabeled 'Create Work Plan' instead of 'Create Shift Template'</td>
      <td>{img_tag("annotated_actual_mislabeled_button.png")}</td>
      <td>{img_tag("annotated_expected_figma_action.png")}</td>
    </tr>
    <tr>
      <td><strong>V2-DEFECT-02</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SHIFT &amp; ROTATION</td>
      <td>Work Plan creation wizard omits inline attendance policy selectors (Grace Period, OT, Break) prescribed in Figma V2</td>
      <td>{img_tag("annotated_actual_missing_policy_linkage.png")}</td>
      <td>{img_tag("annotated_expected_policy_linkage.png")}</td>
    </tr>
    <tr>
      <td><strong>V2-DEFECT-05</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>Global Localization</td>
      <td>Arabic culture translates strings but fails to switch html dir to 'rtl' (retains dir='ltr' lang='en'); navigation sidebar remains pinned to left</td>
      <td>{img_tag("annotated_actual_arabic_ltr_sidebar.png")}</td>
      <td>Figma V2 RTL Layout Spec (Right-pinned sidebar)</td>
    </tr>
  </tbody>
</table>

<hr />

<h2>3. Detailed Defect Investigations &amp; Architectural Findings</h2>

<h3>UI-DEFECT-16: Shift Type Icons (Logos) &amp; Subtitle Copy Mismatch against Figma V2</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Shift Type</code> Selection Cards)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>All three Shift Type selector cards display incorrect icons (logos) and outdated subtitle descriptions when compared against the Figma V2 specification (<code>Node 3702-97230</code>):</p>
<ol>
  <li><strong>Fixed Shift Card:</strong>
    <ul>
      <li><strong>Actual Front-End Icon:</strong> History clock with counter-clockwise circular arrow.</li>
      <li><strong>Expected Figma V2 Icon:</strong> Standard clean circular outline clock (<code>clock</code>).</li>
      <li><strong>Description Mismatch:</strong> <em>"Same hours that employees follow daily without change"</em> (in Company WS) vs. Figma: <em>"Same start and end every working day"</em>.</li>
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
<p>In the Work Schedule daily rows, the frontend hardcodes Western Monday-first ordering (<code>Mon</code> &rarr; <code>Tue</code> &rarr; <code>Wed</code> &rarr; <code>Thu</code> &rarr; <code>Fri</code> &rarr; <code>Sat</code> &rarr; <code>Sun</code>) instead of the Middle East / GCC standard Sunday-first work week (<code>Sun</code> &rarr; <code>Mon</code> &rarr; <code>Tue</code> &rarr; <code>Wed</code> &rarr; <code>Thu</code> &rarr; <code>Fri</code> &rarr; <code>Sat</code>) specified in Figma V2 (<code>Node 3702-97230</code>).</p>
<p><strong>Actual Live Screen (Red Vertical Arrow on Mon &rarr; Sun Order):</strong></p>
{img_tag("annotated_actual_work_schedule_day_order.png")}
<p><strong>Expected Figma Design (Green Box Highlighting Sunday-First Order):</strong></p>
{img_tag("annotated_expected_work_schedule_day_order.png")}

<hr />

<h3>UI-DEFECT-13: Excessive Vertical Spacing Between Form Sections 1 (Name/Code) and 2 (Shift Type)</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Card 1</code>)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Inside Card 1 of the shift template creation form, there is excessive vertical empty whitespace (~48px) separating the <code>Work Template Name</code> / <code>Work Template Code</code> row (Section 1) from the <code>Shift Type</code> selector cards (Section 2) due to multi-line helper text bloat and a wide <code>gap-4</code> container.</p>
<p><strong>Actual Live Screen (Red Arrows on ~48px Void):</strong></p>
{img_tag("annotated_actual_section_vertical_gap.png")}
<p><strong>Expected Figma Design (Green Box on Compact 16px Margin):</strong></p>
{img_tag("annotated_expected_section_vertical_gap.png")}

<hr />

<h3>UI-DEFECT-12: Summary Card Layout, Proportions &amp; Sticky Positioning Mismatch against Figma V2</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Shift Template Form (<code>Summary</code> Card)<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>The Summary card suffers from broken 2-column grid integration, cramped width (~180px vs 280px in Figma), row-1 trapping above full-width work schedule, capitalization error, and lack of sticky positioning.</p>
<p><strong>Actual Live Portal (Red Box on Squeezed, Trapped Summary Card):</strong></p>
{img_tag("annotated_actual_summary_card_mismatch.png")}
<p><strong>Expected Figma Design (Green Box on Fluid, 2-Column Summary Card):</strong></p>
{img_tag("annotated_expected_summary_card_figma.png")}

<hr />

<h3>UI-DEFECT-10: Excessive Spacing and Detached Layout between Arabic Addon and Arabic Input</h3>
<p><strong>Module:</strong> <code>SHIFT &amp; ROTATION</code> &amp; <code>COMPANY WS</code> -&gt; Shift Template Form<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>In the template creation and edit forms, the Arabic name field exhibits excessive spacing and unnatural separation between the "Arabic" indicator badge and the Arabic text input box (detached disabled input hack vs seamless compound <code>p-inputgroup-addon</code> as per Figma).</p>
<p><strong>Actual Screen (Red Line Under Spacing):</strong></p>
{img_tag("annotated_actual_arabic_name_spacing.png")}
<p><strong>Expected Figma Specification (Red Circled Compound Addon):</strong></p>
{img_tag("annotated_expected_arabic_name_spacing.png")}

<hr />

<h3>UI-DEFECT-11: Excessive Left and Right Horizontal Gutters / Rigid Max-Width Trapping Content</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Layout Container<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Layout container traps cards within a rigid <code>max-width: 1280px</code> constraint combined with <code>.px-5 ws-page</code> (<code>padding: 0 32px</code>), causing massive, empty horizontal bands (&gt;200px of dead white space on both the left and right sides) when sidebar collapses or on wide monitors.</p>
<p><strong>Actual Live Portal (Red Lines on Lateral White Space):</strong></p>
{img_tag("annotated_actual_left_right_padding.png")}
<p><strong>Expected Figma Design (Fluid Symmetrical Padding):</strong></p>
{img_tag("annotated_expected_left_right_padding.png")}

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
      <td><span style="color: green;font-weight: bold;">PASSED</span></td>
      <td>Rendered under <code>Company Default WT</code></td>
    </tr>
    <tr>
      <td><strong>Fixed Shift Template</strong></td>
      <td><code>Fixed Regular 09-17</code></td>
      <td><code>FIXREG1</code></td>
      <td>Mon - Thu (09:00 - 17:00), 32h/wk</td>
      <td><span style="color: green;font-weight: bold;">PASSED</span></td>
      <td>Rendered under <code>Attendance 12 HQ</code></td>
    </tr>
    <tr>
      <td><strong>Flexible Shift Template</strong></td>
      <td><code>Flexi 8H Template</code></td>
      <td><code>FLX0812</code></td>
      <td>Sun - Thu (8.0h/day), 40h/wk</td>
      <td><span style="color: green;font-weight: bold;">PASSED</span></td>
      <td>Rendered under <code>Attendance 12 HQ</code></td>
    </tr>
    <tr>
      <td><strong>Split Shift Template</strong></td>
      <td><code>Split Morning Evening</code></td>
      <td><code>SPLTM12</code></td>
      <td>Mon (Slot 1: 08-12, Slot 2: 16-20)</td>
      <td><span style="color: red;font-weight: bold;">BLOCKED</span></td>
      <td>Blocked by UI-DEFECT-07 (disabled submit CTA)</td>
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
            "message": "Updated to v4.8: Logged UI-DEFECT-16 (Shift Type Icons & Subtitle Copy Mismatch against Figma V2)"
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
