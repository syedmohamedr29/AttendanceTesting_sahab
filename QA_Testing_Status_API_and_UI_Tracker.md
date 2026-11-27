# Attendance Module — QA Testing, Defect & Bug-Fix Status Tracker

> **Last Updated:** 27-Nov-2026  
> **Target Environment:** Sahab DEV (`sp.dev.zoolwork.com` / `attendance2.dev.zoolwork.com` / `company8.dev.zoolwork.com`)  
> **API Master Report:** [`Attendance2_Defects_Gaps_and_Architecture_Inconsistencies_Report.md`](file:///d:/Code/Attendance%20Testing/Attendance2_Defects_Gaps_and_Architecture_Inconsistencies_Report.md)  
> **UI Master Report:** [`Attendance_UI_Defects_Report.md`](file:///d:/Code/Attendance%20Testing/UI%20Defects/Attendance_UI_Defects_Report.md) (`v42.0` / Confluence v91)  
> **Master Test Case Workbook:** [`AttendanceTestCases_Master_Consolidated.xlsx`](file:///d:/Code/Attendance%20Testing/AttendanceTestCases_Master_Consolidated.xlsx)

---

## 1. Executive Status Snapshot

| Testing Stream | Tested Scope | Bug-Fix & Re-Test Status | Active Open Defects | Pending Scope |
| :--- | :--- | :--- | :---: | :--- |
| **API Testing** | **Company Setup & Work Template Creation $\rightarrow$ Scheduler** *(Phases 1, 2A, 2B)* | **Earlier Oct/Nov batches partially fixed** *(21 historical bugs verified fixed)*. **Current 102 active rows are `❌ Not Fixed` — Dev fixes & QA re-testing still pending.** | **102 Active Matrix Rows** *(up to `DEFECT-20261120-01`)* | **Attendance Exemptions** (`30 TCs`), **Phase 3 Att Log Pipeline** (`196 TCs`, Pending KT), remaining **Scheduler** (`105 TCs`) & **CDWT Manual DTO** (`52 TCs`) |
| **UI Testing** | **Company Work Template Creation $\rightarrow$ Policy** *(plus initial Shift/Work Plan checks)* | **Bug fixes & UI re-testing NOT yet completed.** All 104 UI bugs remain active/open. | **104 Active UI Defects** *(`15 P1`, `70 P2`, `19 P3`)* | **Shifts & Rotation** *(full UI)*, **Scheduler** *(Roster UI)*, **Attendance Exemptions UI**, **Attendance Log UI**, **Payroll Attendance Data UI**, **Self-Service UI** |

```mermaid
flowchart LR
    subgraph API["API Testing Scope"]
        A1["Phase 1: Company Setup, CDWT, Holidays, Policies ✅ Executed"] --> A2["Phase 2A: Location WT, Rotation, Work Plans, Assignments ✅ Executed"]
        A2 --> A3["Phase 2B: Scheduler / Roster 🔄 42/147 Executed"]
        A3 --> A4["Exemptions & Phase 3 Att Log ⏸️ Pending / KT Deferred"]
    end

    subgraph UI["UI Testing Scope"]
        U1["Company Schedule / CDWT & Holidays ✅ Executed"] --> U2["Attendance Policies: Break, Grace, Overtime ✅ Executed"]
        U2 --> U3["Shifts & Rotation / Scheduler / Exemptions ⬜ Pending Full UI"]
        U3 --> U4["Attendance Log & Payroll Data UI ⏸️ Pending KT / UI"]
    end
```

---

## 2. API Testing Status & Bug-Fix Breakdown (Company Work Template Creation $\rightarrow$ Scheduler)

### 2.1 Completed API Test Suites (`AttendanceTestCases_Master_Consolidated.xlsx`)

| # | Module / Sheet | Total TCs | Executed | Passed | Failed | Not-Run | Coverage & Defect Status |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | **WT - Company Default** | 150 | 150 | 146 | 4 | 0 | **100.0%** *(97.3% Pass)* |
| 2 | **WT - Location Shifts** | 112 | 111 | 94 | 17 | 1 | **99.1%** *(6 defects `DEFECT-20261116-01..06`)* |
| 3 | **WT - Roster & Rotation** | 36 | 36 | 35 | 1 | 0 | **100.0%** *(1 defect `DEFECT-20261117-06`)* |
| 4 | **Holiday Calendar - Company** | 83 | 83 | 62 | 19 | 0 | **100.0%** *(`DEFECT-20261116-07..12`, `1117-01..02`)* |
| 5 | **Holiday Calendar - Location** | 50 | 50 | 46 | 4 | 0 | **100.0%** *(`DEFECT-20261117-03..05`)* |
| 6 | **Holiday Calendar - Test Cases** | 313 | 313 | 305 | 8 | 0 | **100.0%** *(97.4% Pass)* |
| 7 | **Attendance Policies** | 225 | 225 | 204 | 21 | 0 | **100.0%** *(90.7% Pass)* |
| 8 | **Policies - DTO Validations** | 78 | 78 | 62 | 16 | 0 | **100.0%** *(79.5% Pass)* |
| 9 | **Work Plans** | 167 | 167 | 126 | 41 | 0 | **100.0%** *(`DEFECT-20261112-01..13`)* |
| 10 | **Work Assignments** | 182 | 182 | 174 | 8 | 0 | **100.0%** *(`DEFECT-20261114-01..04`)* |
| 11 | **User Scenarios (Add Here)** | 138 | 138 | 129 | 9 | 0 | **100.0%** *(93.5% Pass)* |
| 12 | **Work Plans - Regular API RTM** | 1,813 | 1,496 | 1,348 | 148 | 315 | **82.5%** *(6 blocked by quota/0-emp)* |
| 13 | **Scheduler (Roster)** | 147 | 42 | 35 | 7 | 105 | **28.6%** *(Live audit completed; `DEFECT-20261117-07..11` logged)* |

### 2.2 API Bug Fixes & Re-Testing Status

- **Are all API bug fixes done and re-tested?** **No — only early validation/crash batches were fixed; the main 102 active API defects remain `❌ Not Fixed` and pending developer fix + QA re-test.**
  - **Verified Fixed in Earlier Re-Tests (28-Oct to 05-Nov-2026):**
    - **7 Day-2 DTO/Invariant Fixes** (`DEFECT-20261027-01` to `-07`): Missing `locationId` 500 crash, `CreatedBy` DTO cleanup, negative grace/break mins, `Location` header deadlock, split overlap 500 crash, 7-day calendar math 500 crash.
    - **4 Day-3 Middleware/Rule Fixes** (`DEFECT-20261028-01, -02, -03, -07`): Flexi >24h limit, `ValidationException` 500 crashes across 13 scenarios, active CDWT archive/delete guard, negative durations.
    - **10 Early Holiday Calendar Validation Fixes** (04-Nov-2026: `DEFECT-20261103-04..07, -09..14`) + **1 Closed By Design** (`DEFECT-20261110-02`).
  - **Still Open (`❌ Not Fixed` — Pending Dev Fix & Re-Test):**
    - All **102 rows** in the active Confluence Tracking Matrix (Section 21 of `Attendance2_Defects_Gaps_and_Architecture_Inconsistencies_Report.md`, covering **Work Templates, Multi-Tenancy `TenantName: {}` / `CreatedBy`, Holiday Calendars, Attendance Policies, Work Plans, Work Assignments, Roster/Rotation, and Scheduler** up through `DEFECT-20261120-01`) are **`❌ Not Fixed`**.
    - Critical open API blockers include:
      - Inverted `?state=active|deleted` filter on Work Plans (`DEFECT-20261112-03`)
      - Duplicate active location defaults & deleting active default (`DEFECT-20261112-04`)
      - `PATCH /workplans` retaining stale `Policies[]` & policy validation bypasses (`DEFECT-20261112-05`, `-06`)
      - Fresh company Holiday Calendar deadlock `Cit.Attendance:Validation` (`DEFECT-20261117-01`) & `GET /holidaylist?state=foo` HTTP 500 (`DEFECT-20261117-03`)
      - Publishing empty holiday calendars (`DEFECT-20261103-15`) & multi-category holiday collision (`DEFECT-20261120-01`)
      - Scheduler duplicate areas, cross-location supervisor scoping bypass, and `PATCH /workplans/roster/{id}` deserialization bug (`DEFECT-20261117-07..11`)

### 2.3 Pending API Testing Modules

| Module / Sheet | Total TCs | Executed | Status |
| :--- | :---: | :---: | :--- |
| **Attendance Exemptions** | 30 | 0 | ⚪ **Pending Execution** *(Pending Dev Drop)* |
| **CDWT - Manual DTO Validations** | 53 | 1 | ⚪ **52 Pending Manual Execution** *(1 Fail: `DEFECT-20261029-02`)* |
| **Scheduler (Roster) — Remaining Cases** | 147 | 42 | 🔄 **105 Not-Run** *(42/147 audited)* |
| **Att Log - Upload (KT)** | 36 | 0 | ⏸️ **Deferred (Pending KT Walkthrough)** |
| **Att Log - Finalise (KT)** | 19 | 0 | ⏸️ **Deferred (Pending KT Walkthrough)** |
| **Att Log - Edits (KT)** | 99 | 0 | ⏸️ **Deferred (Pending KT Walkthrough)** |
| **Att Log - Issues (KT)** | 23 | 0 | ⏸️ **Deferred (Pending KT Walkthrough)** |
| **Att Log - Monthly L4-L5 (KT)** | 19 | 0 | ⏸️ **Deferred (Pending KT Walkthrough)** |
| **Self-Service (`My Attendance` / `My Team`)** | — | 0 | ⚪ **Pending API Test Suite** *(15 endpoints cataloged in guide)* |

---

## 3. UI Testing Status & Bug-Fix Breakdown (Company Work Template Creation $\rightarrow$ Policy)

### 3.1 Completed UI Testing & Logged Defects (`104 Total UI Defects`)

- **UI Bug-Fix & Re-Test Status:** **Pending Dev Fixes** — All **104 UI defects** (`15 P1 - CRITICAL`, `70 P2 - HIGH`, `19 P3 - MEDIUM`) logged in [`Attendance_UI_Defects_Report.md`](file:///d:/Code/Attendance%20Testing/UI%20Defects/Attendance_UI_Defects_Report.md) (`v42.0` / Confluence Page `1572143107` Version 91) remain open for remediation and QA re-verification.

| UI Module / Flow Tested | Defect ID Range | Total Defects | Key Critical / High Issues |
| :--- | :--- | :---: | :--- |
| **Global Shell, Multi-Company & RTL Layout** | `CRIT-DEFECT-01`, `UI-DEFECT-10..11`, `UI-25`, `UI-30`, `UI-38`, `V2-DEFECT-05` | **7** | Company switch white screen crash (`CRIT-01`), global Arabic `dir="ltr"` sidebar failure (`V2-05`), unlocalized error toasts (`UI-30`, `UI-38`). |
| **Company Work Schedule / CDWT** *(Fixed, Flexible, Split, Edit, Calendar)* | `CRIT-DEFECT-02..03`, `UI-DEFECT-06..08`, `UI-12..24`, `UI-26..29`, `UI-31..37`, `UI-39..45` | **36** | Flexible `'Per week'` serialization crash (`UI-36`), 0-location & missing CDWT silent failures (`CRIT-02`, `CRIT-03`), Split Shift disabled submit (`UI-07`), duration/rounding bugs (`UI-18`, `UI-32..34`), Edit Shift & Version History issues (`UI-41..45`). |
| **Holiday Calendar** *(Company List & Location Customized Plan)* | `UI-DEFECT-46..71` | **26** | Edit Holiday missing English Name (`UI-60`), 2027+ future year datepicker lockout (`UI-63`), Location calendar submit dead-click (`UI-71`), past date selection & Arabic date localization gaps. |
| **Attendance Policy** *(Overtime, Grace Period, Break)* | `UI-DEFECT-72..104` | **33** | **Break (11):** Total duration stuck at `0 Mins` (`UI-79`), Edit fails to deactivate old ledger (`UI-85`), Delete dead-click (`UI-87`), Arabic & toast mismatches.<br>**Grace Period (12):** Edit `1505` self-conflict (`UI-96`), Delete dead-click (`UI-97`), Arabic name blank on Edit (`UI-95`), Deduct `0` input bug (`UI-91`), Weekly default (`UI-89`), mandatory leave deduction (`UI-101`).<br>**Overtime (8):** Edit `1505` self-conflict (`UI-99`), Delete dead-click (`UI-100`), Ledger duplicate active rows (`UI-102`), Buffer inline validation (`UI-104`), Create toast & Arabic gaps (`UI-98`, `UI-103`).<br>**Global Policy (2):** `Create` CTA label (`UI-76`), silent rule validation (`UI-75`). |
| **Initial Shifts & Work Plan Spot Checks** | `V2-DEFECT-01`, `V2-DEFECT-02` | **2** | Mislabeled `'Create Work Plan'` CTA on Templates tab (`V2-01`), missing inline policy selectors on Work Plan creation (`V2-02`). |
| **TOTAL UI DEFECTS LOGGED** | `CRIT-01..03`, `UI-06..104`, `V2-01..05` | **104** | **15 P1 Critical · 70 P2 High · 19 P3 Medium** |

### 3.2 Pending Other Modules for UI Testing

Based on the live portal sidebar navigation (`Organization -> My Company` and `Attendance & Shifts`) and the end-to-end architecture flow:

| Portal Module / Screen | UI Testing Status | Pending UI Scenarios to Execute |
| :--- | :---: | :--- |
| **Shifts & Rotation** (`/attendance/ShiftsRotation`) | 🟡 **Partial / Pending Full UI** | Full E2E UI testing of Location Shift Templates (Fixed/Flexi/Split/Rotation), Regular Work Plans CRUD & default toggle, Rotation Work Plans & Teams wizard, Work Assignments & employee removal UI. *(Only initial `V2-DEFECT-01..02` logged so far.)* |
| **Scheduler** (`/attendance/Scheduler`) | ⬜ **Pending UI Testing** | UI flows for Roster Shift Templates, Roster Boards creation & areas, supervisor assignments, Monthly Schedule Planner grid, Day-Off toggling, and Publishing. *(API audit started with 42 TCs; full UI flow pending.)* |
| **Configuration — Attendance Exemptions** | ⬜ **Pending UI Testing** | UI screens for employee attendance exemptions/exceptions (matching pending 30 API TCs). |
| **Attendance Log** (`/attendance/AttendanceLog`) | ⏸️ **Pending UI & Pending KT** | Monthly attendance CSV upload UI, Daily Processing status, Attendance Issues resolution drawer, Manual Attendance Edits UI, Finalise lock flow. |
| **Payroll Attendance Data** | ⏸️ **Pending UI & Pending KT** | Pending, Upcoming, and Completed Payroll Attendance Data tabs, calculations, and export reconciliation UI. |
| **Self-Service (`My Attendance` / `My Team`)** | ⬜ **Pending UI Testing** | Employee check-in/out logs, regularization/issue views, and manager team attendance screens. |
