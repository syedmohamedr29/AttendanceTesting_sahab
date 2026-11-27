# -*- coding: utf-8 -*-
import os

REPORT_PATH = r"D:\Code\Attendance Testing\UI Defects\Attendance_UI_Defects_Report.md"

md_content = r"""# Attendance 2: Frontend UI Defects, Visual Inconsistencies, Figma UX & English/Arabic Localization Audit Report

**Application Under Test**: `https://sp.dev.zoolwork.com` (Auth Server: `https://auth8.dev.zoolwork.com`)  
**Figma UX Design Reference**: [`V2_Attendance` (Node 109-2854)](https://www.figma.com/design/7CST636MN3fgxhnCk2qRlT/V2_Attendance?node-id=109-2854)  
**Tenant**: `Attendance` | **Test User**: `syed.mohamed@comm-it.in` | **Target Companies**: `Attendance 1`, `Attendance 11`  
**Audit Date**: November 18, 2026 | **Testing Tool**: Playwright Headless Chromium Engine & DOM Inspector  
**Report Document Version**: v2.0 (Figma UX & Bi-Lingual Localization Audit)

---

## 1. Executive Summary & UI Test Dashboard

During Frontend UI and UX Design Verification across the **Attendance & Shifts** product suite, comprehensive end-to-end navigational, functional, and localization audits were executed:
1. **Global Navigation & Multi-Company Switcher**
2. **Configuration** (`/attendance/Configuration` & `/attendance/Configuration/holidays`)
3. **Shifts & Rotation** (`/attendance/ShiftsRotation?view=overview`)
4. **Scheduler / Roster Planner** (`/attendance/Scheduler?tab=overview`)
5. **Attendance Log & Payroll Attendance Data** (`/attendance/AttendanceLog`, `/attendance/PayrollAttendanceData`)
6. **English vs. Arabic Localization & RTL Layout Direction**

### 1.1 UI Defect Summary Metrics

| Severity | Count | Status | Primary Impact |
| :--- | :---: | :---: | :--- |
| **P1 - Critical / Blocker** | 1 | Open | White Screen of Death (WSOD) on company switcher completely crashes Angular application |
| **P2 - High** | 4 | Open | Missing Work Schedule & Policy tiles; Arabic RTL direction failure; Form validation gaps; Figma UX discrepancies |
| **P3 - Medium** | 3 | Open | Sidebar navigation routing mismatch; English strings leaking into Arabic UI; Missing header language switcher widget |
| **Total UI Defects** | **8** | **Open** | **Directly affects navigation, multi-company isolation, Arabic UX, and Figma design alignment** |

---

## 2. Master UI & Localization Defect Quick-Reference Matrix

| Defect ID | Severity | Category | Summary / Issue Title | Actual Screenshot | Expected Reference |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **[UI-DEFECT-01](#ui-defect-01-company-switcher-crash-white-screen-of-death)** | `P1 - Critical` | Navigation / Switcher | Company Switcher Dropdown triggers JSON syntax error (`Unexpected token '<'`) due to 404 API and crashes Angular to blank white screen | [Actual WSOD Screenshot](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/post_att11_click.png) | [Expected Testing Flow](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/expected_attendance_testing_flow.png) |
| **[UI-DEFECT-02](#ui-defect-02-configuration-landing-page-missing-work-templates-and-policies)** | `P2 - High` | Figma UX Alignment | Configuration page only displays "Holidays" card; "Company Default Work Templates" and "Attendance Policies" are missing | [Actual Config Landing](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/ui_config_landing.png) | [Expected Work Schedule Grid](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/expected_fixed_schedule_grid.png) |
| **[UI-DEFECT-03](#ui-defect-03-sidebar-scheduler-navigation-routing-mismatch)** | `P3 - Medium` | Sidebar Routing | Sidebar "Scheduler" button navigates to ShiftsRotation overview instead of Scheduler Board Planner | [Actual Scheduler Main](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/04_scheduler_main.png) | [Expected Scheduler Board](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/ui_scheduler_overview_tab.png) |
| **[UI-DEFECT-04](#ui-defect-04-unhandled-javascript-null-pointer-exception-in-mainjs)** | `P3 - Medium` | Angular Runtime | Unhandled `TypeError: Cannot read properties of null (reading 'style')` thrown in `main.fa0ed839469773bf.js` | [Actual Console Log](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/audit_summary.txt) | [Sidebar Expanded](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/sidebar_expanded.png) |
| **[UI-DEFECT-05](#ui-defect-05-holiday-calendar-form-validation-and-required-field-indicators-gap)** | `P2 - High` | Form Validation | Add Holiday dialog missing mandatory asterisks (`*`) and client-side date range boundary validation | [Actual Holiday Dialog](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/ui_holiday_calendar_page.png) | [Expected Holiday Dropdown](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/expected_holiday_calendar_dropdown.png) |
| **[UI-DEFECT-06](#ui-defect-06-missing-rtl-layout-direction-in-arabic-mode)** | `P2 - High` | Localization (RTL) | Arabic mode fails to toggle RTL direction; `<html dir="ltr">` forces Arabic interface into Left-to-Right layout | [Actual Arabic Dashboard](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_02_dashboard.png) | [Figma V2_Attendance RTL Spec](https://www.figma.com/design/7CST636MN3fgxhnCk2qRlT/V2_Attendance?node-id=109-2854) |
| **[UI-DEFECT-07](#ui-defect-07-incomplete--flickering-arabic-translations)** | `P3 - Medium` | Localization (Translations) | Incomplete Arabic translations: English strings leaked on dashboard menu (`AttendanceLog`, `Scheduler`, `Reports`) | [Actual Arabic Menu](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_03_attendance_menu.png) | Standard Arabic Navigation Spec |
| **[UI-DEFECT-08](#ui-defect-08-missing-one-click-language-switcher-in-global-header)** | `P3 - Medium` | Localization (UX Controls) | Missing one-click Language Switcher widget in global portal header | [Actual Header State](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/01_dashboard.png) | Figma Header Spec (Globe Icon / Language Toggle) |

---

## 3. English vs. Arabic Localization & RTL Comparison

| Screen / Feature | English Interface (LTR) | Arabic Interface (RTL Defect State) | Defect Note |
| :--- | :--- | :--- | :--- |
| **1. Main Dashboard** | [01_dashboard.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/01_dashboard.png) | [arabic_02_dashboard.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_02_dashboard.png) | Text rendered in Arabic, but `dir="ltr"` keeps sidebar and content pinned to the left edge |
| **2. Attendance Sidebar Menu** | [sidebar_expanded.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/sidebar_expanded.png) | [arabic_03_attendance_menu.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_03_attendance_menu.png) | Leaks untranslated English strings: `AttendanceLog` and `Scheduler` on initial load |
| **3. Configuration Module** | [ui_config_landing.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/ui_config_landing.png) | [arabic_04_configuration.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_04_configuration.png) | Card text aligned to left; Missing Work Templates and Policy setup cards in both languages |
| **4. Holiday Calendar** | [ui_holiday_calendar_page.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/ui_holiday_calendar_page.png) | [arabic_05_holidays.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_05_holidays.png) | Table headers aligned left in Arabic mode due to LTR direction |
| **5. Shifts & Rotation** | [ui_shifts_overview_tab.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/ui_shifts_overview_tab.png) | [arabic_06_shifts.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_06_shifts.png) | Empty state text inverted |
| **6. Scheduler Board Planner** | [ui_scheduler_overview_tab.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/ui_scheduler_overview_tab.png) | [arabic_07_scheduler.png](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_07_scheduler.png) | Roster grid date sequence flows left-to-right instead of right-to-left |

---

## 4. Detailed Defect Reports

```
================================================================================
DEFECT ID: UI-DEFECT-01
================================================================================
```
### UI-DEFECT-01: Company Switcher Crash (White Screen of Death)

- **Module**: Multi-Company Switcher / Top Navigation Bar
- **Severity**: **P1 - Critical (Blocker)**
- **Affects Version**: `V1.73`
- **Impact**: Completely halts multi-company testing and operation. Whenever a user switches company context (e.g. from `Attendance 1` to `Attendance 11`), the entire application unmounts and presents a blank white screen, forcing a hard browser refresh.

#### Description
When clicking the active company selector dropdown in the top header and choosing another company (`Attendance 11`), the frontend issues an API call to update the active tenant company. The server responds with an HTML 404 Error page (`<!DOCTYPE html>...`). The Angular client tries to parse this response as JSON via `response.json()`, triggering an uncaught syntax error: `SyntaxError: Unexpected token '<', "<!DOCTYPE "... is not valid JSON`. This unhandled promise rejection destroys the Angular root component tree, wiping out all DOM elements (`body inner text length: 0`).

#### Steps to Reproduce
1. Log into `https://sp.dev.zoolwork.com` with tenant `Attendance` and user `syed.mohamed@comm-it.in`.
2. Wait for landing dashboard to load (`https://sp.dev.zoolwork.com/dashboard`).
3. Click the company button `Attendance 1` to open the dropdown menu.
4. In the dropdown list, click on `Attendance 11`.
5. Observe the screen immediately turns completely blank white.

#### Actual Result (with Live Screenshot)
- The entire page content disappears. The DOM `<body>` has 0 child text elements.
- **Actual Screenshot Evidence**:
  ![Company Switcher White Screen](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/post_att11_click.png)
- **Dropdown Open Before Click**:
  ![Company Dropdown Open](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/02_company_dropdown_open.png)
- **Console Error Trace**:
  ```text
  [ERROR] ERROR Unexpected token '<', "<!DOCTYPE "... is not valid JSON
  [ERROR] Failed to load resource: the server responded with a status of 404 (GET https://auth8.dev.zoolwork.com/Error?httpStatusCode=404)
  ```

#### Expected Result (with Design Reference)
- The company switcher should seamlessly switch the active company ID in `localStorage` and app state, reload the dashboard data for `Attendance 11`, and keep the top navigation and sidebar intact.
- **Expected Testing Architecture Flow**:
  ![Expected Testing Flow](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/expected_attendance_testing_flow.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-02
================================================================================
```
### UI-DEFECT-02: Configuration Landing Page Missing Work Templates and Policies

- **Module**: Attendance Configuration (`/attendance/Configuration`)
- **Severity**: **P2 - High**
- **Affects Version**: `V1.73`
- **Figma Design Reference**: [`V2_Attendance` (Node 109-2854)](https://www.figma.com/design/7CST636MN3fgxhnCk2qRlT/V2_Attendance?node-id=109-2854)
- **Impact**: Administrators cannot configure Company Default Work Templates (Fixed, Flexible, Split) or Attendance Policies (Grace Period, Overtime, Break) from the UI Configuration menu.

#### Description
On the `/attendance/Configuration` page, only a single card labeled **Holidays** ("Manage holiday plans by location and define public holidays") is rendered. The critical baseline prerequisite modules verified in Figma `V2_Attendance` and the backend API suite (Company Default Work Schedule Templates and Company Attendance Policies) are completely absent from the UI.

#### Actual Result (with Live Screenshot)
- Only the `Holidays` card is rendered. No tiles or tabs exist for Work Schedules or Attendance Policies.
- **Actual Screenshot Evidence**:
  ![Configuration Landing](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/ui_config_landing.png)

#### Expected Result (with Design Reference)
- The Configuration dashboard must provide accessible entry points for all three Phase 1 baseline modules:
  1. **Work Schedule Templates**: Fixed hours, flexible weekly/daily templates, and split shifts.
  2. **Holiday Calendars**: Company and location-based public holiday calendars.
  3. **Attendance Policies**: Grace period parameters, overtime thresholds, and break deduction rules.
- **Expected Design Reference**:
  ![Expected Work Schedule Grid](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/expected_fixed_schedule_grid.png)

---

```
================================================================================
DEFECT ID: UI-DEFECT-06
================================================================================
```
### UI-DEFECT-06: Missing RTL Layout Direction in Arabic Mode

- **Module**: Global Angular App Frame / Localization
- **Severity**: **P2 - High**
- **Affects Version**: `V1.73`
- **Impact**: Severe user experience degradation for Arabic-speaking users. Arabic text is misaligned, reading flow is inverted, and navigation icons point backwards.

#### Description
When the user switches culture to Arabic (`.AspNetCore.Culture = c=ar|uic=ar`, `currentLanguage = ar`), the root `<html>` element fails to toggle `dir="rtl"` and remains hardcoded to `dir="ltr" lang="en"`. Consequently, the entire Arabic interface is forced into a Left-to-Right orientation: the sidebar navigation remains on the left side of the screen instead of shifting to the right, Arabic text alignment is jagged and left-aligned, and navigational breadcrumbs and chevrons point in reverse.

#### Actual Result (with Live Screenshot)
- Application renders Arabic text within an LTR container.
- `<html dir="ltr" lang="en">` attribute remains unchanged.
- **Actual Screenshot Evidence**:
  ![Arabic Dashboard in LTR](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_02_dashboard.png)
  *(File location: `D:\Code\Attendance Testing\UI Defects\screenshots\arabic_02_dashboard.png`)*

#### Expected Result (with Figma UX Reference)
- In Arabic culture, the document root must dynamically switch to `<html dir="rtl" lang="ar">`.
- The sidebar navigation must shift to the right side of the screen.
- Arabic typography, tables, and form inputs must align to the right, following standard Middle Eastern UX standards.

---

```
================================================================================
DEFECT ID: UI-DEFECT-07
================================================================================
```
### UI-DEFECT-07: Incomplete & Flickering Arabic Translations

- **Module**: Sidebar Navigation / Localization Service
- **Severity**: **P3 - Medium**
- **Affects Version**: `V1.73`
- **Impact**: Creates an unpolished, broken bilingual experience where users encounter raw English development strings in an Arabic session.

#### Description
On initial dashboard load in Arabic mode, several sidebar navigation items fail to translate and display raw English strings:
- `AttendanceLog` is displayed in English instead of `سجل الحضور`.
- `Scheduler` is displayed in English instead of `المجدول` (or `مجدول الورديات`).
- Top header menu displays `Reports` in English instead of `التقارير`.
Only when navigating deeper into child pages (like `/attendance/Configuration`) do some keys re-render, demonstrating translation lifecycle lag and missing key definitions in the initial translation bundle.

#### Actual Result (with Live Screenshot)
- English strings leaked in Arabic navigation menu:
  ![Arabic Menu Leaking English](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/arabic_03_attendance_menu.png)
  *(File location: `D:\Code\Attendance Testing\UI Defects\screenshots\arabic_03_attendance_menu.png`)*

#### Expected Result
- All menu titles must be 100% translated prior to DOM rendering.
- `AttendanceLog` -> `سجل الحضور`
- `Scheduler` -> `المجدول`
- `Reports` -> `التقارير`

---

```
================================================================================
DEFECT ID: UI-DEFECT-08
================================================================================
```
### UI-DEFECT-08: Missing One-Click Language Switcher in Global Header

- **Module**: Global Topbar UX
- **Severity**: **P3 - Medium**
- **Affects Version**: `V1.73`
- **Figma Reference**: Top navigation bar language selector component in `V2_Attendance`.
- **Impact**: End-users cannot toggle between English and Arabic from within the active application session.

#### Description
Figma UX guidelines for `V2_Attendance` prescribe an accessible Language Switcher (Globe icon or `EN / العربية` toggle dropdown) in the top right header adjacent to the user profile avatar and notifications. In the live portal implementation, no language switcher widget is rendered in the header. Language can only be altered by manipulating backend cookies or re-authenticating through external OAuth query parameters.

#### Actual Result (with Live Screenshot)
- Topbar only shows Company Switcher, Search ('Ctrl K'), and Profile. Language toggle is missing.
- **Actual Screenshot Evidence**:
  ![Missing Header Language Switcher](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/01_dashboard.png)

#### Expected Result
- A prominent language dropdown must be visible in the header allowing one-click switching between English (`en`, LTR) and Arabic (`ar`, RTL) with immediate page redraw.
"""

with open(REPORT_PATH, "w", encoding="utf-8") as f:
    f.write(md_content)

print(f"Master MD Report updated successfully at: {REPORT_PATH}")
