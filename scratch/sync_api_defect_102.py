# -*- coding: utf-8 -*-
import openpyxl
import re

MD_PATH = 'Attendance2_Defects_Gaps_and_Architecture_Inconsistencies_Report.md'
EXCEL_PATH = 'AttendanceTestCases_Master_Consolidated.xlsx'

# 1. Update Markdown Master Report
with open(MD_PATH, 'r', encoding='utf-8') as f:
    content = f.read()

# Update banner
content = re.sub(
    r'Confluence Master Sync \[Rows 1 to \d+ Active — Version \d+\]',
    'Confluence Master Sync [Rows 1 to 102 Active — Version 32]',
    content
)

# Prepend to Section 2 Quick-Reference Matrix
sec2_target = '| Defect ID | Severity | Module | Short Summary | Affected Route / Target | Evidence Link |\n| :--- | :---: | :--- | :--- | :--- | :---: |\n'
sec2_row = '| [`DEFECT-20261120-01`](#-part-3u-senior-qa-live-audit-on-holiday-calendar-date-collision-20-november-2026--defect-20261120-01--confluence-row-102) | 🟠 P1 | Holiday Calendar (Multi-Category Collision) | **DOMAIN BUSINESS RULE INFLEXIBILITY:** `POST /holidaylist` and `PATCH` unconditionally block co-occurring holidays of different statutory/reporting categories (e.g. Public + Religious) on the same date with HTTP 400 `Cit.Attendance:1707`, preventing valid multi-holiday calendar configurations | `POST /holidaylist`, `PATCH /holidaylist/{id}` | [Evidence 74 / Row 102](file:///d:/Code/Attendance%20Testing/defect_evidence/evidence_74_holiday_overlap_1707_blocked.png) |\n'

if 'DEFECT-20261120-01' not in content:
    content = content.replace(sec2_target, sec2_target + sec2_row, 1)

# Append Section 21 detailed defect specification before final master table
sec21_text = """

---

## 21. 🏢 Part 3U: Senior QA Live Audit on Holiday Calendar Overlapping Rule (20 November 2026 — DEFECT-20261120-01 — Confluence Row 102)

<a id="-part-3u-senior-qa-live-audit-on-holiday-calendar-date-collision-20-november-2026--defect-20261120-01--confluence-row-102"></a>

> **Audit Execution Date:** **20 November 2026 (Live QA Audit — Holiday Calendar Overlapping Rule)**  
> **Target Microservices:** `SP.AttendanceSvc` (.NET 9 Web API) / MongoDB `Sahab.HolidayCalendars`  
> **Target Endpoint:** `POST /api/companies/{companyId}/holidaylist` & `PATCH /holidaylist/{id}`  
> **Confluence Master Tracking:** Published to Master Page [**`API issues - > Bug Fixes Testing`** (Page ID: `1567653890`)](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1567653890/API+issues+-+Bug+Fixes+Testing) as **Row 102 (Version 32 Active)**  

### Detailed Technical Defect Specification

#### Defect `DEFECT-20261120-01`: Domain Business Rule Inflexibility — Cit.Attendance:1707 Blocks Co-Occurring Holidays of Different Statutory Types on Same Calendar Date

- **Defect ID:** `DEFECT-20261120-01` | **Confluence Tracking:** **Row 102**
- **Severity:** 🟠 **P1 (Critical / Domain Business Rule Inflexibility)**
- **Module:** Holiday Calendar - Company & Location (`POST /api/companies/{companyId}/holidaylist`)
- **Microservices Involved:** `SP.AttendanceSvc` (.NET 9 Web API)
- **Visual Evidence:** [Evidence 74 (Holiday Overlap 1707 Blocked)](file:///d:/Code/Attendance%20Testing/defect_evidence/evidence_74_holiday_overlap_1707_blocked.png)
- **Related Test Cases:** `HC-COMB-33`, `HC-COMB-34`, `HC-DTO-69`, `HC-DTO-70`

##### 1. Defect Summary & Business Impact
In `POST /api/companies/{companyId}/holidaylist` and `PATCH /api/companies/{companyId}/holidaylist/{id}`, attempting to define multiple holidays of different categories (e.g. Public Holiday and Religious Holiday, or National Day and Founding Day) that share the same start date or overlap in date ranges is unconditionally rejected by the backend with `HTTP 400 Bad Request`:
```json
{
  "error": {
    "code": "Cit.Attendance:1707",
    "message": "Holidays cannot share a start date or overlap. Change the dates so they do not clash.",
    "details": null,
    "data": {
      "duplicateStartDate": "2026-11-01",
      "reason": "duplicate-startDate"
    },
    "validationErrors": null
  }
}
```
In real-world enterprise attendance and labor reporting, distinct statutory, religious, and company-specific holiday categories legitimately coincide on identical calendar dates. By treating all date co-occurrences as rigid database collisions, the backend prevents organizations from accurately recording dual-category holidays.

##### 2. Live Reproduction Steps & Payload
1. Prepare a `POST /holidaylist` payload with two distinct holiday types sharing the same start date (`2026-11-01`):
   ```json
   {
     "isActive": true,
     "shortCode": "HOL2026",
     "name": { "en": "Company Calendar 2026", "ar": "تقويم الشركة 2026" },
     "calendarType": 1,
     "year": 2026,
     "yearlyCalendar": {
       "year": 2026,
       "holidayLists": [
         {
           "holidayName": { "en": "National Day", "ar": "اليوم الوطني" },
           "holidayTypeId": "3a24e5e5-e1c2-8d87-a3e4-ed24b470243b",
           "startDate": "2026-11-01T00:00:00Z",
           "endDate": "2026-11-01T00:00:00Z"
         },
         {
           "holidayName": { "en": "Public Observance", "ar": "عطلة عامة" },
           "holidayTypeId": "3a24e5e5-e1c2-8d87-a3e4-ed24b470243c",
           "startDate": "2026-11-01T00:00:00Z",
           "endDate": "2026-11-01T00:00:00Z"
         }
       ]
     }
   }
   ```
2. **Observed Response:** `HTTP 400 Bad Request: {"error":{"code":"Cit.Attendance:1707","message":"Holidays cannot share a start date or overlap. Change the dates so they do not clash."}}`.
3. **Expected Business Behavior:** The backend should allow creating multiple holiday records of different `holidayTypeId` on the same date and resolve date unions dynamically during daily attendance evaluation rather than throwing a blocking validation error.

##### 3. Developer Remediation (.NET 9 C#)
Update the validator in `ValidateHolidayDateOverlapCommand.cs`:
```csharp
// Allow overlapping or identical dates if holidayTypeId is distinct
var duplicates = request.YearlyCalendar.HolidayLists
    .GroupBy(h => new { h.StartDate.Date, h.HolidayTypeId })
    .Where(g => g.Count() > 1);

if (duplicates.Any())
{
    throw new BusinessRuleException("Cit.Attendance:1707", "Duplicate holiday entries of the same type cannot share a start date.");
}
```
"""

# Append before master summary table if not present
if 'DEFECT-20261120-01' not in content:
    table_marker = '| **101** | `DEFECT-20261117-11`'
    content = content.replace(table_marker, sec21_text + "\n" + table_marker)

# Add Row 102 to bottom table
row_102_md = '| **102** | `DEFECT-20261120-01` | Holiday Calendar Multi-Category Collision | 🟠 P1 | Domain Business Rule Inflexibility: `POST /holidaylist` unconditionally blocks co-occurring holidays of different statutory/reporting types on the same date with HTTP 400 `Cit.Attendance:1707`, preventing legitimate multi-holiday setups (e.g. Public + Religious). | ❌ Not Fixed | ✅ Row 102 |\n'
if '| **102** | `DEFECT-20261120-01`' not in content:
    target_row_101 = '| **101** | `DEFECT-20261117-11` | Scheduler (HTTP PATCH Semantics) | 🟡 P2 | `PATCH /roster-boards/{id}` forces mandatory `boardName` on every request, violating HTTP PATCH partial update semantics when only updating areas or supervisor. | ❌ Not Fixed | ✅ Row 101 |\n'
    content = content.replace(target_row_101, target_row_101 + row_102_md)

with open(MD_PATH, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated Master Markdown Report with DEFECT-20261120-01!")

# 2. Update Master Excel Sheet
wb = openpyxl.load_workbook(EXCEL_PATH)
ws = wb['Holiday Calendar - Test Cases']

updated_tcs = 0
for r in range(1, ws.max_row + 1):
    tc_id = ws.cell(r, 1).value
    if tc_id in ['HC-COMB-33', 'HC-COMB-34']:
        ws.cell(r, 9).value = 'Fail'
        ws.cell(r, 10).value = 'DEFECT-20261120-01 Logged: User requirement dictates permitting multiple co-occurring holiday categories on the same calendar date. System currently rigidly rejects with HTTP 400 Cit.Attendance:1707.'
        updated_tcs += 1

wb.save(EXCEL_PATH)
print(f"Updated {updated_tcs} test cases in {EXCEL_PATH}!")
