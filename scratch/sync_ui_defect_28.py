# -*- coding: utf-8 -*-
import os
import json
import requests
import sys
sys.path.append("d:/Code/Attendance Testing/scratch")
from confluence_client import ConfluenceClient

MD_PATH = "D:/Code/Attendance Testing/UI Defects/Attendance_UI_Defects_Report.md"
PAGE_ID = "1572143107"
SPACE_KEY = "Testing"

def update_reports():
    print("=== Syncing UI-DEFECT-28 to MD Report v6.0 & Confluence Version 31 ===")

    # -------------------------------------------------------------
    # 1. MARKDOWN REPORT CONTENT
    # -------------------------------------------------------------
    md_content = r"""# Attendance 2: UI Defects Report (V2 Scheduler & Policy — Shift Template Testing on Attendance 12)

**Figma Design Reference**: [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Tested Companies**: `Attendance 1` & `Attendance 12` (Fresh Unpopulated Context)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v6.0 (Added UI-DEFECT-28: Calendar Landing View Table Header & Component Styling Inconsistencies against Figma V2 — Missing Header Fill, Missing Dividers, Flat Off-Day Cells)  

---

## 1. Executive Summary & Defect Overview

Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal `https://sp.dev.zoolwork.com` on the fresh, unpopulated company **Attendance 12** (`3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc`), strictly evaluated against the new Figma specification **`V2_Scheduler & Policy` (Node 3702-97230)**.

### Defect Metric Breakdown: Total Active UI Defects = 28 Issues

| Defect Severity | Count | Primary Impact Areas | Defect IDs |
| :--- | :---: | :--- | :--- |
| **P1 - Critical** | **3** | DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing | `CRIT-DEFECT-01`, `CRIT-DEFECT-02`, `CRIT-DEFECT-03` |
| **P2 - High** | **24** | Calendar landing header colors & off-day styling; post-creation toast copy mismatch; frontend payload serialization (tenantName, dayEnum string, recurrence string); global responsiveness breakdown (< 992px); missing alternating summary & banner card; remove work schedule footer; unimplemented preview button; footer layout collapse & trailing comma; toggle switch flicker & copy timing failure; missing day-off hyphen; shift duration calculation failure; work schedule fixed controls/footer; shift type icons & copy; field label mismatch; work schedule day order; section vertical spacing; summary card layout/sticky; empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; mislabeled CTA; missing inline policies; RTL failure | `UI-DEFECT-06`, `UI-DEFECT-07`, `UI-DEFECT-10`, `UI-DEFECT-11`, `UI-DEFECT-12`, `UI-DEFECT-13`, `UI-DEFECT-14`, `UI-DEFECT-15`, `UI-DEFECT-16`, `UI-DEFECT-17`, `UI-DEFECT-18`, `UI-DEFECT-19`, `UI-DEFECT-20`, `UI-DEFECT-21`, `UI-DEFECT-22`, `UI-DEFECT-23`, `UI-DEFECT-24`, `UI-DEFECT-25`, `UI-DEFECT-26`, `UI-DEFECT-27`, `UI-DEFECT-28`, `V2-DEFECT-01`, `V2-DEFECT-02`, `V2-DEFECT-05` |
| **P3 - Medium** | **1** | Missing inline length validation on 7-character template code | `UI-DEFECT-08` |
| **Total Defects** | **28** | End-to-end user journeys across Company WS, Shift & Rotation, Localization, Layout, and API Integration | |

---

## 2. Master Defect Matrix (With Red-Line Annotated Screenshots)

| Defect ID | Severity | Target Module | Defect Summary | Actual Screenshot (Red Line Marked) | Expected Specification (Figma V2) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[UI-DEFECT-28](#ui-defect-28-calendar-landing-view-table-header--component-styling-inconsistencies-against-figma-v2)** | `P2 - High` | `Company Calendar` | Calendar landing 5-week schedule matrix displays unstyled pure white table header row missing Figma V2 #F8FAFC neutral fill, missing top and bottom divider lines, flat borderless Off cells, and redundant subtitle | [Actual Landing Colors](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_landing_calendar_color_inconsistency.png) | [Expected Figma V2 Landing](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_landing_calendar_figma.png) |
| **[UI-DEFECT-27](#ui-defect-27-post-creation-toast-notification-title--copy-inconsistency-against-figma-v2)** | `P2 - High` | `Company WS & Templates` | Toast notification displays generic title 'Success' and informal body 'Schedule created!' instead of Figma V2 specification 'Shift created successfully' and 'Shift has been created successfully' | [Actual Toast Inconsistency](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_toast_message_inconsistency.png) | [Expected Figma V2 Toast](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_toast_message_figma.png) |
| **[UI-DEFECT-26](#ui-defect-26-frontend-payload-serialization-inconsistencies-tenantname-dayenum-as-string-recurrenceofmonth-as-string-array)** | `P2 - High` | `API / UI Integration` | Frontend injects extraneous 'tenantName' object into request body; serializes 'dayEnum' as string abbreviation ("Mon") instead of integer (1..7); and serializes 'recurrenceOfMonth' as string array (["First".."Fifth"]) instead of integer array ([1..5]) | [Actual Payload Defects](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_payload_serialization_defects.png) | [Zoomed Enums Proof](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_payload_enums_zoomed.png) |
| **[UI-DEFECT-25](#ui-defect-25-global-responsiveness-breakpoint-failure-across-all-functions---992px-viewports)** | `P2 - High` | `Global & All Modules` | Viewports < 992px trigger flex-direction: column dropping Summary Card below fold; navigation sidebar vanishes without a mobile hamburger menu; and input rows compress without wrapping | [Actual Responsiveness Failure](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_responsiveness_layout_collapse.png) | Responsive fluid layout with sticky mobile summary bar & collapsible drawer menu |
| **[UI-DEFECT-24](#ui-defect-24-missing-alternating-summary-card-metadata-row--missing-contextual-recurrence-notification-banner-card-in-work-schedule)** | `P2 - High` | `Summary Card` & `Work Schedule` | When alternating recurrence is configured (e.g. '2nd & 4th only'), the Summary Card omits the 'Alternating' row and the Work Schedule card omits the informational notification banner card | [Actual Missing Alternating & Banner](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_alternating_and_banner.png) | [Expected Alternating Summary & Banner](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_alternating_summary_and_banner.png) |
| **[UI-DEFECT-23](#ui-defect-23-redundant-internal-bottom-footer-in-work-schedule-card-must-be-removed-entirely-as-per-figma-v2)** | `P2 - High` | `Work Schedule · Fixed` | In the live UI, a redundant bottom footer bar is rendered inside the Work Schedule card; in Figma V2, there is zero footer inside the card and all metrics are consolidated in the Summary Card | [Actual Redundant Footer](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_redundant_work_schedule_footer.png) | [Expected Clean Card Bottom](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_clean_work_schedule_card_figma.png) |
| **[UI-DEFECT-22](#ui-defect-22-extraneous--unimplemented-preview-button-in-work-schedule-header-must-be-completely-hidden-as-per-figma-v2)** | `P2 - High` | `Work Schedule · Fixed` | Section header renders unimplemented 'Preview' button which is not in Figma V2 and must be completely hidden | [Actual Unimplemented Preview Button](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_unimplemented_preview_button.png) | [Expected Hidden Preview Button](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_hidden_preview_button.png) |
| **[UI-DEFECT-21](#ui-defect-21-work-schedule-footer-severe-layout-collapse-text-clipping-broken-vertical-alignment--trailing-comma-punctuation-bug)** | `P2 - High` | `Work Schedule · Fixed` | Footer metrics collapse into 4 lines with number '56' clipped, 'Day off:' label wraps, and list ends with trailing comma `,` instead of dot `.` | [Actual Footer Collapse](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_footer_alignment_and_comma_bug.png) | [Expected Clean Footer Layout](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_footer_clean_layout.png) |
| **[UI-DEFECT-20](#ui-defect-20-toggle-switch-flickering-glitch--incomplete-end-time-propagation-in-copy-first-day-action)** | `P2 - High` | `Work Schedule · Fixed` | Day toggle switches flicker on/off due to missing trackBy; 'Copy first day to all working days' fails to copy end time (06:00 PM), leaving subsequent days at 05:00 PM | [Actual Toggle Flicker & Copy Bug](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_copy_first_day_and_toggle_flicker.png) | [Expected Static Toggle & Full Time Copy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_copy_first_day_and_static_toggle.png) |
| **[UI-DEFECT-19](#ui-defect-19-missing-hyphen---fallback-placeholder-for-day-off-in-footer-when-0-days-off-are-configured)** | `P2 - High` | `Work Schedule · Fixed` | When 0 days off are configured, footer renders 'Day off: ' followed by empty whitespace without hyphen '-', conflicting with Summary Card which shows 'Days Off: -' | [Actual Missing Hyphen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_day_off_missing_hyphen.png) | [Expected Hyphen Placeholder](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_day_off_hyphen.png) |
| **[UI-DEFECT-18](#ui-defect-18-broken-shift-duration-calculation-on-manual-time-input-1000-am---0500-pm-calculated-as-1h-00m)** | `P2 - High` | `Work Schedule · Fixed` | Manual time change from 10:00 AM to 05:00 PM fails to recalculate, displaying 1h 00m duration instead of 7h 00m, corrupting row and Total Duration | [Actual Time Calculation Bug](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_time_calculation_bug.png) | [Expected Time Calculation](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_time_calculation.png) |
| **[UI-DEFECT-17](#ui-defect-17-work-schedule-fixed-card-controls-layout--component-styling-mismatch-against-figma-v2)** | `P2 - High` | `Work Schedule · Fixed` | Work Schedule (Fixed) card exhibits 6 major mismatches: extraneous Preview button; recurrence dropdown missing calendar icon; time pickers defaulting to 12:00 AM; duration showing 0h 00m; redundant footer bar; and Western weekend defaults | [Actual Work Schedule Fixed](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_fixed.png) | [Expected Work Schedule Fixed](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_fixed.png) |
| **[UI-DEFECT-16](#ui-defect-16-shift-type-icons-logos--subtitle-copy-mismatch-against-figma-v2)** | `P2 - High` | `Shift Type Selection` | Shift Type cards display incorrect icons (history clock, sync arrows, shuffle icon) and legacy copy instead of Figma V2 clean clock, sun burst, angle brackets < >, and modern microcopy | [Actual Shift Type Icons](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_shift_type_icons.png) | [Expected Shift Type Icons](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_shift_type_icons.png) |
| **[UI-DEFECT-15](#ui-defect-15-form-field-headers--labels-mismatch-work-template-namecode-vs-namecode)** | `P2 - High` | `Shift Template Form` | Primary form headers display verbose labels "Work Template Name" and "Work Template Code" instead of clean Figma V2 specifications "Name" and "Code" | [Actual Form Labels](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_form_field_labels.png) | [Expected Form Labels](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_form_field_labels.png) |
| **[UI-DEFECT-14](#ui-defect-14-work-schedule-days-order-mismatch-monday-first-vs-sunday-first-gcc-work-week)** | `P2 - High` | `Work Schedule (Fixed)` | Work schedule days order starts on Monday instead of Sunday for GCC work week | [Actual Days Order](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_day_order.png) | [Expected Days Order](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_day_order.png) |
| **[UI-DEFECT-13](#ui-defect-13-excessive-vertical-spacing-between-form-sections-1-namecode-and-2-shift-type)** | `P2 - High` | `Shift Template Form` | Excessive vertical empty whitespace (~48px) separating Section 1 (Name/Code row) from Section 2 (Shift Type) | [Actual Gap](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_section_vertical_gap.png) | [Expected Gap](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_section_vertical_gap.png) |
| **[UI-DEFECT-12](#ui-defect-12-summary-card-layout-proportions--sticky-positioning-mismatch-against-figma-v2)** | `P2 - High` | `Summary Card` | Summary card trapped in 2-column grid row 1 above full-width work schedule, cramped ~180px width, uppercase label casing, and missing sticky scroll | [Actual Summary Card](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_summary_card_mismatch.png) | [Expected Summary Card](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_summary_card_figma.png) |
| **[UI-DEFECT-11](#ui-defect-11-excessive-left--right-gutters--rigid-1280px-max-width)** | `P2 - High` | `Global Layout` | Rigid max-w-7xl creates >200px lateral whitespace when navigation collapses or on large monitors | [Actual Lateral Gutters](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_lateral_gutters.png) | [Expected Lateral Gutters](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_lateral_gutters_figma.png) |
| **[UI-DEFECT-10](#ui-defect-10-excessive-spacing-between-arabic-badge-and-arabic-input)** | `P2 - High` | `Localization` | Arabic toggle rendered as detached input hack leaving excessive whitespace | [Actual Arabic Input](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_input_gap.png) | [Expected Arabic Input](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_arabic_input_figma.png) |
| **[CRIT-DEFECT-01](#crit-defect-01-company-switch-crash-attendance-12-white-screen-failure)** | `P1 - Critical` | `Global / Multi-Company` | Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash | [Actual Crash Composite](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_company_switch_crash.png) | Seamless switch in app state without DOM unmount |
| **[CRIT-DEFECT-02](#crit-defect-02-silent-submission-failure-when-company-has-0-locations)** | `P1 - Critical` | `Shift Template Form` | When company has 0 locations, Shift Template form renders empty Location dropdown and silently fails without toast | [Actual Screen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/att12_fixed_ready.png) | Form should require location or auto-create default location |
| **[CRIT-DEFECT-03](#crit-defect-03-silent-failure--swallowed-error-when-company-default-schedule-is-missing)** | `P1 - Critical` | `Shift Template Form` | Attempting to create template before Company Default WS is initialized causes backend 400 Cit.Attendance:1205; UI completely swallows error | [Actual Screen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/att12_fixed_ready.png) | Clear user-facing banner guiding user to create Company Default first |
| **[UI-DEFECT-06](#ui-defect-06-empty-calendar-copy--button-mismatch-against-figma-v2)** | `P2 - High` | `Company Calendar` | Empty state displays 'Add a shift for the company' with button 'Add Shift' instead of Figma 'Create a work schedule for the company' with button 'Create' | [Actual Copy Mismatch](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_empty_calendar_copy.png) | [Expected Figma V2 Copy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_empty_calendar_copy.png) |
| **[UI-DEFECT-07](#ui-defect-07-split-shift-creation-blocked-cta-button-permanently-disabled)** | `P2 - High` | `Split Shift Form` | In Split Shift mode, primary CTA button 'Add Shift' remains permanently disabled despite valid inputs | [Actual Disabled CTA](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_split_disabled_submit.png) | Enable 'Add Shift' upon valid input |
| **[UI-DEFECT-08](#ui-defect-08-missing-immediate-inline-length-validation-on-template-code)** | `P3 - Medium` | `Shift Template Form` | Short Code input displays helper text 'Exactly 7 letters or numbers' but typing < 7 characters triggers zero immediate inline validation upon blur | [Actual Screen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/att12_fixed_ready.png) | Immediate inline validation error on blur |
| **[V2-DEFECT-01](#v2-defect-01-shift-templates-cta-button-mislabeled-create-work-plan)** | `P2 - High` | `Shift Templates Tab` | CTA button mislabeled 'Create Work Plan' instead of 'Create Shift Template' | [Actual Screen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_mislabeled_button.png) | [Expected Figma V2 Action](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_figma_action.png) |
| **[V2-DEFECT-02](#v2-defect-02-work-plan-wizard-missing-inline-policy-selectors)** | `P2 - High` | `Work Plan Creation` | Work Plan creation missing inline policy selectors (Grace Period, OT, Break deduction) | [Actual Screen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_policy_linkage.png) | [Expected Figma Linkage](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_policy_linkage.png) |
| **[V2-DEFECT-05](#v2-defect-05-global-arabic-rtl-direction-failure)** | `P2 - High` | `Global Localization` | Global Arabic RTL layout direction failure (retains html dir="ltr") | [Actual LTR Screen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_ltr_sidebar.png) | Full RTL orientation with sidebar on right |

---

## 3. Detailed Defect Investigations & Evidence

```
================================================================================
DEFECT ID: UI-DEFECT-28
================================================================================
```
### UI-DEFECT-28: Calendar Landing View Table Header & Component Styling Inconsistencies against Figma V2
- **Module**: `COMPANY CALENDAR / WORK SCHEDULE LANDING VIEW` -> 5-Week Schedule Matrix Table
- **Severity**: **P2 - High**
- **Description**:
  Comparing the Calendar Landing page (`/organization/company-schedule/work-schedule`) against the approved Figma V2 specification reveals several critical color, boundary, and styling inconsistencies in the 5-week schedule matrix:
  1. **Table Header Row Color & Divider Lines**:
     - *Figma V2 Expected*: The day header row (`SUN  MON  TUE  WED  THU  FRI  SAT`) is enclosed in a structured band with subtle light neutral background fill (`#F8FAFC` / `#F1F5F9`), a clear top divider line (`#E2E8F0`), and a bottom divider line (`#E2E8F0`). Day titles are rendered in slate grey (`#64748B`).
     - *Live UI Actual*: The table header row is pure unstyled white (`#FFFFFF`) with zero background fill, no top border, and no bottom divider line. The day labels float in blank white space without container boundaries.
  2. **Flat Unstyled Off-Day Cells**:
     - *Figma V2 Expected*: Off-day cells are rendered as clearly defined rounded pill containers with shaded grey fill (`#F8FAFC`), subtle borders, and centered neutral grey text (`#94A3B8`).
     - *Live UI Actual*: Off-day cells are completely flat and hollow white text without borders or background tint, giving the appearance of missing or broken content.
  3. **Weekend Column Misconfiguration (GCC vs Western)**:
     - *Figma V2 Expected*: Friday (`FRI`) and Saturday (`SAT`) are configured as the Off days (Saudi/GCC standard).
     - *Live UI Actual*: Sunday (`SUN`) and Saturday (`SAT`) are rendered as Off days due to hardcoded Western weekend defaults.
  4. **Redundant Header Subtitle Text**:
     - *Figma V2 Expected*: Clean, minimalist header with only title `Calendar` and tab navigation.
     - *Live UI Actual*: Extraneous descriptive paragraph block (*"Calendar information provides details about the company's working schedule..."*) pushing the table down unnecessarily.
- **Comparison Evidence**:
  - **Actual Live Screen (Missing Header Fill, Flat Off Pills & Western Weekend)**:  
    ![Actual Landing Colors](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_landing_calendar_color_inconsistency.png)
  - **Expected Figma V2 Specification (Structured Header Band & Shaded Off Pills)**:  
    ![Expected Figma V2 Landing](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_landing_calendar_figma.png)
- **Recommendation**:
  Update table header and off-cell CSS in `calendar-landing.component.scss`:
  ```scss
  .schedule-table-header {
    background-color: #F8FAFC; // Neutral tint per Figma V2
    border-top: 1px solid #E2E8F0;
    border-bottom: 1px solid #E2E8F0;
    
    th {
      color: #64748B;
      font-weight: 600;
      font-size: 0.75rem;
      letter-spacing: 0.05em;
      text-transform: uppercase;
      padding: 10px 0;
    }
  }

  .slot-cell.is-off {
    background-color: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 8px;
    color: #94A3B8;
  }
  ```

---

```
================================================================================
DEFECT ID: UI-DEFECT-27
================================================================================
```
### UI-DEFECT-27: Post-Creation Toast Notification Title & Copy Inconsistency against Figma V2
- **Module**: `COMPANY WS` & `SHIFT & ROTATION` -> Post-Creation Toast Notification
- **Severity**: **P2 - High**
- **Description**: Toast notification displays generic title 'Success' and informal body 'Schedule created!' instead of Figma V2 specification 'Shift created successfully' and 'Shift has been created successfully'.
- **Comparison Evidence**:
  - **Actual Live Screen**: [Actual Toast Inconsistency](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_toast_message_inconsistency.png)
  - **Expected Specification**: [Expected Figma V2 Toast](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_toast_message_figma.png)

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

- **Dedicated Markdown Report**: Updated to version `v6.0` at [`D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md`](file:///D:/Code/Attendance%20Testing/UI%20Defects/Attendance_UI_Defects_Report.md).
- **Dedicated Confluence Page**: Published to Version `31` at [Attendance 2: UI Defects Report (Page ID 1572143107)](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107).
- **Evidence Library**: 49 high-resolution annotated screenshots uploaded and embedded into the Confluence report.
"""

    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"[SUCCESS] Markdown Report saved to {MD_PATH}")

    # -------------------------------------------------------------
    # 2. CONFLUENCE HTML GENERATION & PUBLISHING
    # -------------------------------------------------------------
    client = ConfluenceClient()
    r_ver = client.session.get(f"{client.base_url}/rest/api/content/{PAGE_ID}?expand=version")
    curr_ver = r_ver.json()["version"]["number"]
    new_ver = curr_ver + 1
    print(f"Current Confluence version: {curr_ver} -> Updating to: {new_ver}")

    def img_tag(filename, width="700"):
        return f'<ac:image ac:width="{width}"><ri:attachment ri:filename="{filename}" /></ac:image>'

    confluence_html = f"""<p><strong>Figma Design Reference:</strong> <a href="https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&amp;t=lRVAdq7CqHuEftnQ-1">V2_Scheduler &amp; Policy (Node 3702-97230)</a><br />
<strong>Application Under Test:</strong> <code>https://sp.dev.zoolwork.com</code><br />
<strong>Tenant:</strong> <code>Attendance</code> | <strong>Tested Companies:</strong> <code>Attendance 1</code> &amp; <code>Attendance 12</code> (Fresh Unpopulated Context)<br />
<strong>Report Document Version:</strong> <strong>v6.0</strong> (Added UI-DEFECT-28: Calendar Landing View Table Header &amp; Component Styling Inconsistencies against Figma V2 — Missing Header Fill, Missing Dividers, Flat Off-Day Cells)</p>

<ac:structured-macro ac:name="info">
  <ac:parameter ac:name="title">UI Defect Audit Summary: Attendance 2.0 (Attendance 12 Testing Suite)</ac:parameter>
  <ac:rich-text-body>
    <p>This report documents functional and visual UI defects identified during the testing of Attendance 2 on the newly created, unpopulated tenant <strong>Attendance 12</strong> (Company ID: <code>3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc</code>), strictly compared against the new design specification <strong>V2_Scheduler &amp; Policy</strong> (Node 3702-97230).</p>
  </ac:rich-text-body>
</ac:structured-macro>

<h2>1. Executive Summary &amp; Defect Metric Overview</h2>
<p>Total Active UI Defects Identified: <strong>28 Issues</strong></p>

<table>
  <thead>
    <tr>
      <th style="background-color: #0747A6; color: white;">Defect Severity</th>
      <th style="background-color: #0747A6; color: white;">Count</th>
      <th style="background-color: #0747A6; color: white;">Primary Impact Areas</th>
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
      <td><strong>24</strong></td>
      <td>Calendar landing header colors &amp; off-day styling; post-creation toast copy mismatch; frontend payload serialization (tenantName, dayEnum string, recurrence string); global responsiveness breakdown (&lt; 992px); missing alternating summary &amp; banner card; remove work schedule footer; unimplemented preview button; footer layout collapse &amp; trailing comma; toggle switch flicker &amp; copy timing failure; missing day-off hyphen; shift duration calculation failure; work schedule fixed controls/footer; shift type icons &amp; copy; field labels mismatch; work schedule day order (Mon vs Sun); section vertical spacing; summary card layout/sticky; empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; mislabeled CTA; missing inline policies; RTL failure</td>
      <td><code>UI-DEFECT-06</code>, <code>UI-DEFECT-07</code>, <code>UI-DEFECT-10</code>, <code>UI-DEFECT-11</code>, <code>UI-DEFECT-12</code>, <code>UI-DEFECT-13</code>, <code>UI-DEFECT-14</code>, <code>UI-DEFECT-15</code>, <code>UI-DEFECT-16</code>, <code>UI-DEFECT-17</code>, <code>UI-DEFECT-18</code>, <code>UI-DEFECT-19</code>, <code>UI-DEFECT-20</code>, <code>UI-DEFECT-21</code>, <code>UI-DEFECT-22</code>, <code>UI-DEFECT-23</code>, <code>UI-DEFECT-24</code>, <code>UI-DEFECT-25</code>, <code>UI-DEFECT-26</code>, <code>UI-DEFECT-27</code>, <code>UI-DEFECT-28</code>, <code>V2-DEFECT-01</code>, <code>V2-DEFECT-02</code>, <code>V2-DEFECT-05</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td><strong>1</strong></td>
      <td>Missing inline length validation on 7-character template code</td>
      <td><code>UI-DEFECT-08</code></td>
    </tr>
    <tr style="background-color: #F4F5F7;">
      <td><strong>Total UI Defects</strong></td>
      <td><strong>28</strong></td>
      <td colspan="2"><strong>Comprehensive audit across Company WS, Shift &amp; Rotation, Localization, Layout &amp; API Integration</strong></td>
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
      <td><strong>UI-DEFECT-28</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>COMPANY CALENDAR</td>
      <td>Calendar landing 5-week schedule matrix displays unstyled pure white table header row missing Figma V2 #F8FAFC neutral fill, missing top and bottom divider lines, flat borderless Off cells, and redundant subtitle</td>
      <td>annotated_actual_landing_calendar_color_inconsistency.png</td>
      <td>annotated_expected_landing_calendar_figma.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-27</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>COMPANY WS &amp; TEMPLATES</td>
      <td>Toast notification displays generic title 'Success' and informal body 'Schedule created!' instead of Figma V2 specification 'Shift created successfully' and 'Shift has been created successfully'</td>
      <td>annotated_actual_toast_message_inconsistency.png</td>
      <td>annotated_expected_toast_message_figma.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-26</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>API / UI INTEGRATION</td>
      <td>Frontend injects extraneous 'tenantName' object into request body; serializes 'dayEnum' as string abbreviation ("Mon") instead of integer (1..7); and serializes 'recurrenceOfMonth' as string array (["First".."Fifth"]) instead of integer array ([1..5])</td>
      <td>annotated_actual_payload_serialization_defects.png</td>
      <td>annotated_actual_payload_enums_zoomed.png</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-25</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>GLOBAL &amp; ALL MODULES</td>
      <td>Viewports &lt; 992px trigger flex-direction: column dropping Summary Card below fold; navigation sidebar vanishes without hamburger menu; input pairs cramp horizontally</td>
      <td>annotated_actual_responsiveness_layout_collapse.png</td>
      <td>Responsive fluid container queries, sticky mobile summary bar &amp; collapsible drawer menu</td>
    </tr>
    <tr>
      <td><strong>UI-DEFECT-24</strong></td>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td>SUMMARY &amp; WORK SCHEDULE</td>
      <td>When alternating recurrence is configured (e.g. '2nd &amp; 4th only'), Summary Card omits 'Alternating' row and Work Schedule card omits informational notification banner card</td>
      <td>annotated_actual_missing_alternating_and_banner.png</td>
      <td>annotated_expected_alternating_summary_and_banner.png</td>
    </tr>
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
      <td>In card bottom footer, Total Duration collapses into 4 jagged rows with number '56' clipped; 'Day off:' label wraps; and list ends with trailing comma ',' instead of period '.'</td>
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

<h3>UI-DEFECT-28: Calendar Landing View Table Header &amp; Component Styling Inconsistencies against Figma V2</h3>
<p><strong>Module:</strong> <code>COMPANY CALENDAR / WORK SCHEDULE LANDING VIEW</code> -&gt; 5-Week Schedule Matrix Table<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Comparing the Calendar Landing page (<code>/organization/company-schedule/work-schedule</code>) against the approved Figma V2 specification reveals several critical color, boundary, and styling inconsistencies in the 5-week schedule matrix:</p>
<ol>
  <li><strong>Table Header Row Color &amp; Divider Lines:</strong>
    <ul>
      <li><em>Figma V2 Expected:</em> The day header row (<code>SUN  MON  TUE  WED  THU  FRI  SAT</code>) is enclosed in a structured band with subtle light neutral background fill (<code>#F8FAFC</code> / <code>#F1F5F9</code>), a clear top divider line (<code>#E2E8F0</code>), and a bottom divider line (<code>#E2E8F0</code>). Day titles are rendered in slate grey (<code>#64748B</code>).</li>
      <li><em>Live UI Actual:</em> The table header row is pure unstyled white (<code>#FFFFFF</code>) with zero background fill, no top border, and no bottom divider line. The day labels float in blank white space without container boundaries.</li>
    </ul>
  </li>
  <li><strong>Flat Unstyled Off-Day Cells:</strong>
    <ul>
      <li><em>Figma V2 Expected:</em> Off-day cells are rendered as clearly defined rounded pill containers with shaded grey fill (<code>#F8FAFC</code>), subtle borders, and centered neutral grey text (<code>#94A3B8</code>).</li>
      <li><em>Live UI Actual:</em> Off-day cells are completely flat and hollow white text without borders or background tint, giving the appearance of missing or broken content.</li>
    </ul>
  </li>
  <li><strong>Weekend Column Misconfiguration (GCC vs Western):</strong>
    <ul>
      <li><em>Figma V2 Expected:</em> Friday (<code>FRI</code>) and Saturday (<code>SAT</code>) are configured as the Off days (Saudi/GCC standard).</li>
      <li><em>Live UI Actual:</em> Sunday (<code>SUN</code>) and Saturday (<code>SAT</code>) are rendered as Off days due to hardcoded Western weekend defaults.</li>
    </ul>
  </li>
  <li><strong>Redundant Header Subtitle Text:</strong>
    <ul>
      <li><em>Figma V2 Expected:</em> Clean, minimalist header with only title <code>Calendar</code> and tab navigation.</li>
      <li><em>Live UI Actual:</em> Extraneous descriptive paragraph block (<em>"Calendar information provides details about the company's working schedule..."</em>) pushing the table down unnecessarily.</li>
    </ul>
  </li>
</ol>
<p><strong>Actual Live Screen (Missing Header Fill, Flat Off Pills &amp; Western Weekend):</strong></p>
{img_tag("annotated_actual_landing_calendar_color_inconsistency.png")}
<p><strong>Expected Figma V2 Specification (Structured Header Band &amp; Shaded Off Pills):</strong></p>
{img_tag("annotated_expected_landing_calendar_figma.png")}

<hr />

<h3>UI-DEFECT-27: Post-Creation Toast Notification Title &amp; Copy Inconsistency against Figma V2</h3>
<p><strong>Module:</strong> <code>COMPANY WS</code> &amp; <code>SHIFT &amp; ROTATION</code> -&gt; Post-Creation Toast Notification<br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></p>
<p>Toast notification displays generic title 'Success' and informal body 'Schedule created!' instead of Figma V2 specification 'Shift created successfully' and 'Shift has been created successfully'.</p>
<p><strong>Actual Live Screen:</strong></p>
{img_tag("annotated_actual_toast_message_inconsistency.png")}
<p><strong>Expected Specification:</strong></p>
{img_tag("annotated_expected_toast_message_figma.png")}
"""

    update_payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects Report",
        "space": {"key": SPACE_KEY},
        "version": {
            "number": new_ver,
            "message": "Updated to v6.0: Logged UI-DEFECT-28 (Calendar Landing View Table Header & Component Styling Inconsistencies against Figma V2 — Missing Header Fill, Missing Dividers, Flat Off-Day Cells)"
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
