# -*- coding: utf-8 -*-
import sys
import os
import re
import json
import requests

sys.path.append("d:/Code/Attendance Testing/scratch")
from defects_full_data import DEFECTS_DATA
from confluence_client import ConfluenceClient

PAGE_ID = "1572143107"
SPACE_KEY = "Testing"
MD_PATH = "D:/Code/Attendance Testing/UI Defects/Attendance_UI_Defects_Report.md"

# Load the 36 live test results
with open("d:/Code/Attendance Testing/scratch/live_ui_36_results.json", "r", encoding="utf-8") as f:
    live_36_results = json.load(f)

# Update UI-DEFECT-36 with prominent blocker status
for d in DEFECTS_DATA:
    if d["id"] == "UI-DEFECT-36":
        d["title"] = "CRITICAL BLOCKER IN UI: Flexible 'Per week' Mode Fails to Serialize 'totalWorkDurationInMinutes' & 'workDurationInMinutes', Crashing with 'SomethingWentWrong' (Unable to Test in UI)"
        d["desc"] = (
            "CRITICAL QA BLOCKER (UNABLE TO TEST IN UI): When creating a Flexible Work Schedule/Shift Template in 'Per week' mode (flexibleType: 'Weekly'), entering weekly hours (e.g. 168 or 167.98 hours) and clicking 'Add Shift' triggers an unhandled error toast 'Error: SomethingWentWrong'. "
            "Code analysis of the Angular bundle (chunk 6992 -> buildFlexibleTemplatePayload) reveals that the frontend calculates totalWorkDurationInMinutes by summing individual daily slot durations (sumTotals). In 'Per week' mode, daily row inputs are hidden from the DOM, leaving all daily durations at 0. "
            "The frontend completely fails to bind or convert the master 'Hours per week' input into total minutes (Math.round(weeklyHours * 60)). Consequently, the HTTP POST payload transmits totalWorkDurationInMinutes: 0 and workDurationInMinutes: 0 for all days. "
            "The backend .NET 9 API validator (CreateFlexiWorkTemplateCommandValidator) rejects the payload because Weekly flexible templates strictly require totalWorkDurationInMinutes > 0, returning HTTP 400 and triggering the generic unhandled toast error. "
            "Because submission always fails, QA is completely blocked from testing Flexible 'Per week' mode end-to-end (creation, calendar projection, employee assignment, and edit mode)."
        )
        d["actual_result"] = (
            "1. CRITICAL BLOCKER IN UI: QA is completely unable to test Flexible 'Per week' shift templates end-to-end.\n"
            "2. User sets 'Hours are set' to 'Per week' and enters valid weekly hours (e.g. 167.98h or 168h).\n"
            "3. Summary Card calculates 'Total Weekly: 167h 59m' (or '168h 00m') with 7 working days.\n"
            "4. Clicking 'Add Shift' fails immediately with red error toast: 'Error / SomethingWentWrong'.\n"
            "5. Network inspection reveals the frontend payload transmits totalWorkDurationInMinutes: 0 (or omits it) and workDurationInMinutes: 0 for all 7 days in flexiTimeSlots.\n"
            "6. The master 'Hours per week' value entered by the user is completely dropped and never passed in the request payload.\n"
            "7. Backend rejects totalWorkDurationInMinutes: 0 with HTTP 400 Bad Request, blocking creation and testing of any Flexible Weekly schedule."
        )

# Save back to defects_full_data.py
out_lines = [
    "# -*- coding: utf-8 -*-",
    "import sys",
    "import os",
    "",
    f"# Complete {len(DEFECTS_DATA)} defect dictionary with all requested fields",
    "DEFECTS_DATA = " + json.dumps(DEFECTS_DATA, indent=4, ensure_ascii=False),
    "",
    "print(f'Loaded {len(DEFECTS_DATA)} complete defect records.')"
]
with open("d:/Code/Attendance Testing/scratch/defects_full_data.py", "w", encoding="utf-8") as f:
    f.write("\n".join(out_lines))

# SORT ALL DEFECTS IN STRICT ASCENDING ORDER BY DEFECT ID
ASCENDING_DEFECTS = sorted(DEFECTS_DATA, key=lambda d: d["id"])

def img_macro(filename, width="750"):
    if not filename:
        return ""
    return f'<ac:image ac:width="{width}"><ri:attachment ri:filename="{filename}" /></ac:image>'

def build_confluence_storage():
    # 1. Executive Summary
    summary_html = """<h2>1. Executive Summary &amp; Defect Metric Overview</h2>
<p>Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal <code>https://sp.dev.zoolwork.com</code> on the fresh, unpopulated company <strong>Attendance 12</strong> (<code>3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc</code>), strictly evaluated against the new Figma specification <strong><code>V2_Scheduler &amp; Policy</code> (Node 3702-97230)</strong>.</p>

<h3>Defect Metric Breakdown: Total Active UI Defects = 36 Issues (Sorted Ascending)</h3>
<table>
  <thead>
    <tr>
      <th style="background-color: rgb(7,71,166);color: white;">Defect Severity</th>
      <th style="background-color: rgb(7,71,166);color: white;">Count</th>
      <th style="background-color: rgb(7,71,166);color: white;">Primary Impact Areas</th>
      <th style="background-color: rgb(7,71,166);color: white;">Defect IDs (Ascending)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></td>
      <td><strong>4</strong></td>
      <td>DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing; <strong>frontend fails to serialize 'totalWorkDurationInMinutes' &amp; 'workDurationInMinutes' in Flexible 'Per week' mode (CRITICAL BLOCKER: Unable to test Flexible Per week in UI due to 'SomethingWentWrong' crash)</strong></td>
      <td><code>CRIT-DEFECT-01</code>, <code>CRIT-DEFECT-02</code>, <code>CRIT-DEFECT-03</code>, <code>UI-DEFECT-36</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td><strong>31</strong></td>
      <td>Empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; summary card layout/sticky; section vertical spacing; work schedule day order; field label mismatch; shift type icons &amp; copy; work schedule fixed controls/footer; shift duration calculation failure; missing day-off hyphen; toggle switch flicker &amp; copy timing failure; footer layout collapse &amp; trailing comma; unimplemented preview button; remove work schedule footer; missing alternating summary &amp; banner card; global responsiveness breakdown (&lt; 992px); frontend payload serialization (tenantName, dayEnum string, recurrence string); toast notification copy mismatch across Fixed, Flexible, Split in Creation &amp; Edit; calendar landing header colors &amp; off-day styling; hardcoded default Arabic payload injection; toast title unlocalized in Arabic ('Error' vs 'خطأ') across Fixed, Flexible, Split in Creation &amp; Edit; flexible hours card controls, default initialization (0h vs 8h), GCC day order, &amp; footer removal; flexible hours input coerces empty value to '0' on backspace (suppressing placeholder 'hours'); missing range &amp; format validation on flexible hours (permits 106h/day &amp; 742h/week; fails 2-digit decimal rule '23.99'); flexible hours duration conversion &amp; rounding flaws (off-by-one truncation '0.99'->'0.98', '1h 60m' overflow, negative hours accepted '-1h 00m'); 'Copy first day to all working days' action missing in Flexible 'Per week' mode (suppresses recurrence copying); mislabeled CTA; missing inline policies; RTL failure</td>
      <td><code>UI-DEFECT-06</code>, <code>UI-DEFECT-07</code>, <code>UI-DEFECT-10</code>, <code>UI-DEFECT-11</code>, <code>UI-DEFECT-12</code>, <code>UI-DEFECT-13</code>, <code>UI-DEFECT-14</code>, <code>UI-DEFECT-15</code>, <code>UI-DEFECT-16</code>, <code>UI-DEFECT-17</code>, <code>UI-DEFECT-18</code>, <code>UI-DEFECT-19</code>, <code>UI-DEFECT-20</code>, <code>UI-DEFECT-21</code>, <code>UI-DEFECT-22</code>, <code>UI-DEFECT-23</code>, <code>UI-DEFECT-24</code>, <code>UI-DEFECT-25</code>, <code>UI-DEFECT-26</code>, <code>UI-DEFECT-27</code>, <code>UI-DEFECT-28</code>, <code>UI-DEFECT-29</code>, <code>UI-DEFECT-30</code>, <code>UI-DEFECT-31</code>, <code>UI-DEFECT-32</code>, <code>UI-DEFECT-33</code>, <code>UI-DEFECT-34</code>, <code>UI-DEFECT-35</code>, <code>V2-DEFECT-01</code>, <code>V2-DEFECT-02</code>, <code>V2-DEFECT-05</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td><strong>1</strong></td>
      <td>Missing inline length validation on 7-character template code</td>
      <td><code>UI-DEFECT-08</code></td>
    </tr>
    <tr>
      <td><strong>Total Defects</strong></td>
      <td><strong>36</strong></td>
      <td>End-to-end user journeys across Company WS, Shift &amp; Rotation, Localization, Layout, and API Integration</td>
      <td>All 36 Active Tracked Issues</td>
    </tr>
  </tbody>
</table>
<hr />
"""

    # 2. Master Matrix Table in ASCENDING ORDER with all requested columns:
    table_rows = []
    for d in ASCENDING_DEFECTS:
        sev_macro = f'<ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">{d["color"]}</ac:parameter><ac:parameter ac:name="title">{d["sev"]}</ac:parameter></ac:structured-macro>'
        act_thumb = f'{img_macro(d["act_img"], "130")}<br /><small>{d["act_label"]}</small>' if d["act_img"] else f'<em>{d["act_label"]}</em>'
        exp_thumb = f'{img_macro(d["exp_img"], "130")}<br /><small>{d["exp_label"]}</small>' if d["exp_img"] else f'<em>{d["exp_label"]}</em>'
        
        act_text = d["actual_result"].replace("\n", "<br />")
        exp_text = d["expected_result"].replace("\n", "<br />")
        
        row = f"""    <tr>
      <td><strong>{d["id"]}</strong></td>
      <td><small>{d["date"]}</small></td>
      <td>{sev_macro}</td>
      <td><strong>{d["module"]}</strong></td>
      <td><strong>{d["title"]}</strong><br />{d["desc"]}</td>
      <td>{act_text}</td>
      <td style="text-align: center;">{act_thumb}</td>
      <td>{exp_text}</td>
      <td style="text-align: center;">{exp_thumb}</td>
    </tr>"""
        table_rows.append(row)

    matrix_html = f"""<h2>2. Master Defect Matrix (Sorted in Ascending Order: CRIT-01..03, UI-06..36, V2-01..05)</h2>
<table>
  <thead>
    <tr>
      <th style="background-color: rgb(7,71,166);color: white;">Defect ID</th>
      <th style="background-color: rgb(7,71,166);color: white;">Date</th>
      <th style="background-color: rgb(7,71,166);color: white;">Severity</th>
      <th style="background-color: rgb(7,71,166);color: white;">Target Module</th>
      <th style="background-color: rgb(7,71,166);color: white;">Description</th>
      <th style="background-color: rgb(7,71,166);color: white;">Actual Result</th>
      <th style="background-color: rgb(7,71,166);color: white;">Actual Screenshot</th>
      <th style="background-color: rgb(7,71,166);color: white;">Expected Result (Figma V2)</th>
      <th style="background-color: rgb(7,71,166);color: white;">Expected Screenshot (Figma V2)</th>
    </tr>
  </thead>
  <tbody>
{chr(10).join(table_rows)}
  </tbody>
</table>
<hr />
"""

    # 3. Detailed Separated Defect Investigations in ASCENDING ORDER
    detail_blocks = []
    for d in ASCENDING_DEFECTS:
        sev_macro = f'<ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">{d["color"]}</ac:parameter><ac:parameter ac:name="title">{d["sev"]}</ac:parameter></ac:structured-macro>'
        act_full = f'<p><strong>Actual Screenshot (Red-Line Marked):</strong></p>{img_macro(d["act_img"], "750")}' if d["act_img"] else f'<p><em>Actual Screen: {d["act_label"]}</em></p>'
        exp_full = f'<p><strong>Expected Specification Screenshot (Figma V2):</strong></p>{img_macro(d["exp_img"], "750")}' if d["exp_img"] else f'<p><em>Expected Screen: {d["exp_label"]}</em></p>'
        
        extra_act = f'<p><strong>Additional Actual Evidence ({d.get("extra_act_label", "Full Page")}):</strong></p>{img_macro(d["extra_act_img"], "750")}' if d.get("extra_act_img") else ""
        extra_exp = f'<p><strong>Additional Expected Specification ({d.get("extra_exp_label", "Full Page")}):</strong></p>{img_macro(d["extra_exp_img"], "750")}' if d.get("extra_exp_img") else ""

        act_list = "".join(f"<li>{item}</li>" for item in d["actual_result"].split("\n"))
        exp_list = "".join(f"<li>{item}</li>" for item in d["expected_result"].split("\n"))
        
        block = f"""<h3>{d["id"]}: {d["title"]}</h3>
<table>
  <tbody>
    <tr>
      <td><strong>Date Logged:</strong> {d["date"]}</td>
      <td><strong>Severity:</strong> {sev_macro}</td>
      <td><strong>Target Module:</strong> <code>{d["module"]}</code></td>
      <td><strong>Figma Node:</strong> <code>3702-97230</code></td>
    </tr>
  </tbody>
</table>

<h4>Problem Description</h4>
<p>{d["desc"]}</p>

<h4>Actual Result (Live Application Behavior)</h4>
<ul>
  {act_list}
</ul>
{act_full}
{extra_act}

<h4>Expected Result (Figma V2 Specification)</h4>
<ul>
  {exp_list}
</ul>
{exp_full}
{extra_exp}
"""
        detail_blocks.append(block)

    details_html = f"""<h2>3. Detailed Defect Investigations &amp; Architectural Findings (Sorted Ascending)</h2>
{f"{chr(10)}<hr />{chr(10)}".join(detail_blocks)}
<hr />
"""

    # 4. Functional Execution Results
    live_36_rows = []
    for r in live_36_results:
        st_color = "green" if r["status"] == "PASS" else ("red" if "FAIL" in r["status"] else "orange")
        live_36_rows.append(f"""    <tr>
      <td><strong>{r["tc_id"]}</strong></td>
      <td>{r["category"]}</td>
      <td><code>{r["input"]}</code></td>
      <td>{r["expected"]}</td>
      <td><code>{r["actual_input"]}</code></td>
      <td><strong>{r["actual_duration"]}</strong></td>
      <td><span style="color:{st_color};font-weight:bold;">{r["status"]}</span></td>
    </tr>""")

    functional_html = f"""<h2>4. Functional Verification Records on Attendance 12</h2>
<h3>A. Template Types Creation Matrix on Attendance 12 (Updated: Blockers in UI Identified)</h3>
<table>
  <thead>
    <tr style="background-color: rgb(7,71,166);color: white;">
      <th>Shift Archetype</th>
      <th>Template Name</th>
      <th>Short Code</th>
      <th>Schedule Timings / Rules</th>
      <th>QA Testing Status in UI</th>
      <th>UI Display Hierarchy / Blocker Details</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Company Default WS</strong></td>
      <td><code>Company Default WT</code></td>
      <td><code>DEF1201</code></td>
      <td>Mon - Fri (09:00 - 17:00), 52h/wk</td>
      <td><span style="color:green;font-weight:bold;">PASSED</span></td>
      <td>Successfully created and rendered under <code>Company Default WT</code></td>
    </tr>
    <tr>
      <td><strong>Fixed Shift Template</strong></td>
      <td><code>Fixed Regular 09-17</code></td>
      <td><code>FIXREG1</code></td>
      <td>Mon - Thu (09:00 - 17:00), 32h/wk</td>
      <td><span style="color:green;font-weight:bold;">PASSED</span></td>
      <td>Successfully created and rendered under <code>Attendance 12 HQ</code></td>
    </tr>
    <tr>
      <td><strong>Flexible Shift Template (Daily / Per day)</strong></td>
      <td><code>Flexi 8H Template</code></td>
      <td><code>FLX0812</code></td>
      <td>Sun - Thu (8.0h/day), 40h/wk</td>
      <td><span style="color:green;font-weight:bold;">PASSED</span></td>
      <td>Successfully created and rendered under <code>Attendance 12 HQ</code></td>
    </tr>
    <tr>
      <td><strong>Flexible Shift Template (Weekly / Per week)</strong></td>
      <td><code>Flexi 168 Weekly</code></td>
      <td><code>FLX168W</code></td>
      <td>Mon - Sun (168h/week or 167.98h/week)</td>
      <td><span style="color:red;font-weight:bold;">BLOCKED IN UI</span></td>
      <td><strong>CRITICAL BLOCKER (UI-DEFECT-36): Unable to test in UI.</strong> Entering weekly hours (168h / 167.98h) and clicking 'Add Shift' triggers <code>Error: SomethingWentWrong</code> because the frontend drops weekly hours from the payload, sending <code>totalWorkDurationInMinutes: 0</code>. End-to-end creation, calendar rendering, and schedule assignment are completely blocked.</td>
    </tr>
    <tr>
      <td><strong>Split Shift Template</strong></td>
      <td><code>Split Morning Evening</code></td>
      <td><code>SPLTM12</code></td>
      <td>Mon (Slot 1: 08-12, Slot 2: 16-20)</td>
      <td><span style="color:red;font-weight:bold;">BLOCKED IN UI</span></td>
      <td><strong>CRITICAL BLOCKER (UI-DEFECT-07): Unable to test in UI.</strong> 'Add Shift' CTA button remains permanently disabled even when valid split intervals are populated.</td>
    </tr>
  </tbody>
</table>

<h3>B. Live Templates Tab Output on Attendance 12</h3>
<p>Following creation, the live Templates tab (<code>/attendance/ShiftsRotation?view=templates&amp;tab=regular</code>) rendered the complete grouped hierarchy on <code>Attendance 12</code>:</p>
{img_macro("annotated_actual_att12_templates_live.png")}

<h3>C. Pre-Populated Data Verification in Edit Mode</h3>
<p>Opening <code>Fixed Regular 09-17</code> via the card's ellipsis action menu (<code>Edit</code>) navigated to <code>/attendance/ShiftsRotation/templates/edit/d76260f4-cf3d-4b3d-b2a0-991487dd5fbe</code>:</p>
{img_macro("annotated_actual_fixed_prepopulated_edit.png")}
<ul>
  <li><strong>English Name:</strong> Pre-populated as <code>Fixed Regular 09-17</code> (Editable).</li>
  <li><strong>Arabic Name:</strong> Pre-populated as <code>وردية ثابتة 09-17</code> (Editable).</li>
  <li><strong>Template Code:</strong> Pre-populated as <code>FIXREG1</code> and <strong>strictly locked (<code>disabled: true</code>)</strong> enforcing code immutability.</li>
  <li><strong>Schedule Timings:</strong> All 4 working days correctly pre-populated with <code>09:00 AM</code> to <code>05:00 PM</code>.</li>
  <li><strong>Editing &amp; Persistence:</strong> Updating name to <code>Fixed Regular 09-17 Updated</code> and clicking <code>Save Changes</code> returned HTTP 200, displayed toast <em>"Success: Work Template updated successfully"</em>, and updated live list.</li>
</ul>

<h3>D. Live UI Execution Matrix: Flexible Hours Scenarios (36 Scenarios Tested)</h3>
<p>All 36 scenarios requested by the user (Positive, Boundary Value Analysis, and Negative) were directly executed against the live UI on <code>sp.dev.zoolwork.com</code> using automated Playwright browser session:</p>
<table>
  <thead>
    <tr style="background-color: rgb(7,71,166);color: white;">
      <th>TC ID</th>
      <th>Category</th>
      <th>Input</th>
      <th>Expected Output</th>
      <th>Actual Input</th>
      <th>Actual Row Duration</th>
      <th>Live UI Status</th>
    </tr>
  </thead>
  <tbody>
{chr(10).join(live_36_rows)}
  </tbody>
</table>
"""

    return summary_html + matrix_html + details_html + functional_html

def build_markdown_report():
    md_header = """# Attendance 2: UI Defects Report (V2 Scheduler & Policy — Shift Template Testing on Attendance 12)

**Figma Design Reference**: [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Tested Companies**: `Attendance 1` & `Attendance 12` (Fresh Unpopulated Context)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v7.3 (Updated Section 4.A & UI-DEFECT-36: Documented Flexible 'Per week' as Critical UI Blocker — Unable to Test in UI)  

---

## 1. Executive Summary & Defect Overview

Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal `https://sp.dev.zoolwork.com` on the fresh, unpopulated company **Attendance 12** (`3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc`), strictly evaluated against the new Figma specification **`V2_Scheduler & Policy` (Node 3702-97230)**.

### Defect Metric Breakdown: Total Active UI Defects = 36 Issues (Sorted Ascending)

| Defect Severity | Count | Primary Impact Areas | Defect IDs (Ascending) |
| :--- | :---: | :--- | :--- |
| **P1 - Critical** | **4** | DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing; **frontend fails to serialize totalWorkDurationInMinutes & workDurationInMinutes in Flexible 'Per week' mode (CRITICAL BLOCKER: Unable to test Flexible Per week in UI due to 'SomethingWentWrong' crash)** | `CRIT-DEFECT-01`, `CRIT-DEFECT-02`, `CRIT-DEFECT-03`, `UI-DEFECT-36` |
| **P2 - High** | **31** | Empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; summary card layout/sticky; section vertical spacing; work schedule day order; field label mismatch; shift type icons & copy; work schedule fixed controls/footer; shift duration calculation failure; missing day-off hyphen; toggle switch flicker & copy timing failure; footer layout collapse & trailing comma; unimplemented preview button; remove work schedule footer; missing alternating summary & banner card; global responsiveness breakdown (< 992px); frontend payload serialization (tenantName, dayEnum string, recurrence string); toast notification copy mismatch across Fixed, Flexible, Split in Creation & Edit; calendar landing header colors & off-day styling; hardcoded default Arabic payload injection; toast title unlocalized in Arabic ('Error' vs 'خطأ') across Fixed, Flexible, Split in Creation & Edit; flexible hours card controls, default initialization (0h vs 8h), GCC day order, & footer removal; flexible hours input coerces empty value to '0' on backspace (suppressing placeholder 'hours'); missing range & format validation on flexible hours (permits 106h/day & 742h/week; fails 2-digit decimal rule '23.99'); flexible hours duration conversion & rounding flaws (off-by-one truncation '0.99'->'0.98', '1h 60m' overflow, negative hours accepted '-1h 00m'); 'Copy first day to all working days' action missing in Flexible 'Per week' mode (suppresses recurrence copying); mislabeled CTA; missing inline policies; RTL failure | `UI-DEFECT-06`, `UI-DEFECT-07`, `UI-DEFECT-10`, `UI-DEFECT-11`, `UI-DEFECT-12`, `UI-DEFECT-13`, `UI-DEFECT-14`, `UI-DEFECT-15`, `UI-DEFECT-16`, `UI-DEFECT-17`, `UI-DEFECT-18`, `UI-DEFECT-19`, `UI-DEFECT-20`, `UI-DEFECT-21`, `UI-DEFECT-22`, `UI-DEFECT-23`, `UI-DEFECT-24`, `UI-DEFECT-25`, `UI-DEFECT-26`, `UI-DEFECT-27`, `UI-DEFECT-28`, `UI-DEFECT-29`, `UI-DEFECT-30`, `UI-DEFECT-31`, `UI-DEFECT-32`, `UI-DEFECT-33`, `UI-DEFECT-34`, `UI-DEFECT-35`, `V2-DEFECT-01`, `V2-DEFECT-02`, `V2-DEFECT-05` |
| **P3 - Medium** | **1** | Missing inline length validation on 7-character template code | `UI-DEFECT-08` |
| **Total Defects** | **36** | End-to-end user journeys across Company WS, Shift & Rotation, Localization, Layout, and API Integration | All 36 Active Tracked Issues |

---

## 2. Master Defect Matrix (Ascending Order: CRIT-01..03, UI-06..36, V2-01..05)

| Defect ID | Date | Severity | Target Module | Description | Actual Result | Actual Screenshot | Expected Result (Figma V2) | Expected Screenshot (Figma V2) |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- | :---: | :--- | :---: |
"""
    matrix_rows = []
    for d in ASCENDING_DEFECTS:
        sev_badge = f'`{d["sev"].lower()}`'
        act_thumb = f'[{d["act_label"]}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["act_img"]})' if d["act_img"] else f'*{d["act_label"]}*'
        exp_thumb = f'[{d["exp_label"]}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["exp_img"]})' if d["exp_img"] else f'*{d["exp_label"]}*'
        
        act_text = d["actual_result"].replace("\n", "<br>")
        exp_text = d["expected_result"].replace("\n", "<br>")
        desc_text = d["desc"].replace("\n", " ")
        
        matrix_rows.append(f'| **[{d["id"]}](#{d["id"].lower()})** | {d["date"]} | {sev_badge} | `{d["module"]}` | **{d["title"]}**<br>{desc_text} | {act_text} | {act_thumb} | {exp_text} | {exp_thumb} |')

    matrix_section = "\n".join(matrix_rows) + "\n\n---\n\n## 3. Detailed Defect Investigations & Evidence (Ascending Order)\n\n"

    details_parts = []
    for d in ASCENDING_DEFECTS:
        act_img_md = f'![{d["act_label"]}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["act_img"]})' if d["act_img"] else f'*{d["act_label"]}*'
        exp_img_md = f'![{d["exp_label"]}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["exp_img"]})' if d["exp_img"] else f'*{d["exp_label"]}*'
        
        extra_act_md = f'\n\n**Additional Actual Evidence ({d.get("extra_act_label", "Full Page")}):**\n![{d.get("extra_act_label", "Full Page")}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["extra_act_img"]})' if d.get("extra_act_img") else ""
        extra_exp_md = f'\n\n**Additional Expected Specification ({d.get("extra_exp_label", "Full Page")}):**\n![{d.get("extra_exp_label", "Full Page")}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["extra_exp_img"]})' if d.get("extra_exp_img") else ""

        act_items = "\n".join(f"- {line}" for line in d["actual_result"].split("\n"))
        exp_items = "\n".join(f"- {line}" for line in d["expected_result"].split("\n"))

        card = f"""### {d["id"]}: {d["title"]}

| Field | Detail |
| :--- | :--- |
| **Date Logged** | {d["date"]} |
| **Severity** | **{d["sev"]}** |
| **Target Module** | `{d["module"]}` |
| **Figma Reference** | [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1) |

#### Problem Description
{d["desc"]}

#### Actual Result (Live Portal Behavior)
{act_items}

**Actual Screenshot (Red-Line Marked):**
{act_img_md}{extra_act_md}

#### Expected Result (Figma V2 Specification)
{exp_items}

**Expected Specification Screenshot (Figma V2):**
{exp_img_md}{extra_exp_md}
"""
        details_parts.append(card)

    details_section = "\n---\n\n".join(details_parts)

    live_36_md_rows = []
    for r in live_36_results:
        live_36_md_rows.append(f'| **{r["tc_id"]}** | {r["category"]} | `{r["input"]}` | {r["expected"]} | `{r["actual_input"]}` | **{r["actual_duration"]}** | `{r["status"]}` |')

    functional_md = f"""

---

## 4. Functional Verification Records on Attendance 12

### A. Template Types Creation Matrix on Attendance 12 (Updated: Blockers in UI Identified)
| Shift Archetype | Template Name | Short Code | Schedule Timings / Rules | QA Testing Status in UI | UI Display Hierarchy / Blocker Details |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **Company Default WS** | `Company Default WT` | `DEF1201` | Mon - Fri (09:00 - 17:00), 52h/wk | `PASSED` | Successfully created and rendered under `Company Default WT` |
| **Fixed Shift Template** | `Fixed Regular 09-17` | `FIXREG1` | Mon - Thu (09:00 - 17:00), 32h/wk | `PASSED` | Successfully created and rendered under `Attendance 12 HQ` |
| **Flexible Shift Template (Daily / Per day)** | `Flexi 8H Template` | `FLX0812` | Sun - Thu (8.0h/day), 40h/wk | `PASSED` | Successfully created and rendered under `Attendance 12 HQ` |
| **Flexible Shift Template (Weekly / Per week)** | `Flexi 168 Weekly` | `FLX168W` | Mon - Sun (168h/week or 167.98h/week) | `BLOCKED IN UI` | **CRITICAL BLOCKER (UI-DEFECT-36): Unable to test in UI.** Entering weekly hours (168h / 167.98h) and clicking 'Add Shift' triggers `Error: SomethingWentWrong` because the frontend drops weekly hours from the payload, sending `totalWorkDurationInMinutes: 0`. End-to-end creation, calendar rendering, and schedule assignment are completely blocked. |
| **Split Shift Template** | `Split Morning Evening` | `SPLTM12` | Mon (Slot 1: 08-12, Slot 2: 16-20) | `BLOCKED IN UI` | **CRITICAL BLOCKER (UI-DEFECT-07): Unable to test in UI.** 'Add Shift' CTA button remains permanently disabled even when valid split intervals are populated. |

### B. Live Templates Tab Output on Attendance 12
Following creation, the live Templates tab (`/attendance/ShiftsRotation?view=templates&tab=regular`) rendered the complete grouped hierarchy on <code>Attendance 12</code>:
![Live Templates Tab Hierarchy](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_att12_templates_live.png)

### C. Pre-Populated Data Verification in Edit Mode
Opening `Fixed Regular 09-17` via the card's ellipsis action menu (`Edit`) navigated to `/attendance/ShiftsRotation/templates/edit/d76260f4-cf3d-4b3d-b2a0-991487dd5fbe`:
![Edit Shift Template Form](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_fixed_prepopulated_edit.png)
- **English Name:** Pre-populated as `Fixed Regular 09-17` (Editable).
- **Arabic Name:** Pre-populated as `وردية ثابتة 09-17` (Editable).
- **Template Code:** Pre-populated as `FIXREG1` and **strictly locked (`disabled: true`)** enforcing code immutability.
- **Schedule Timings:** All 4 working days correctly pre-populated with `09:00 AM` to `05:00 PM`.
- **Editing & Persistence:** Updating name to `Fixed Regular 09-17 Updated` and clicking `Save Changes` returned HTTP 200, displayed toast *"Success: Work Template updated successfully"*, and updated live list.

### D. Live UI Execution Matrix: Flexible Hours Scenarios (36 Scenarios Tested)
All 36 scenarios requested by the user (Positive, Boundary Value Analysis, and Negative) were directly executed against the live UI on `sp.dev.zoolwork.com` using automated Playwright browser session:

| TC ID | Category | Input | Expected Output | Actual Input | Actual Row Duration | Live UI Status |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: |
{chr(10).join(live_36_md_rows)}
"""

    return md_header + matrix_section + details_section + functional_md

def sync_all():
    print(f"=== Synchronizing UI-DEFECT-36 Blocker Notice to Confluence (v7.3 / Version 46) ===")
    
    # 1. Update Markdown Report
    full_md = build_markdown_report()
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(full_md)
    print(f"[SUCCESS] Markdown Report saved as v7.3 to {MD_PATH} (Length: {len(full_md)} characters)")

    # 2. Update Confluence
    client = ConfluenceClient()
    p_res = client.session.get(f"{client.base_url}/rest/api/content/{PAGE_ID}?expand=version")
    curr_ver = p_res.json()["version"]["number"]
    next_ver = curr_ver + 1
    print(f"Current Confluence Page Version: {curr_ver} -> Updating to Version: {next_ver}")

    confluence_storage = build_confluence_storage()
    print(f"Generated Confluence storage format length: {len(confluence_storage)} characters")

    payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects Report",
        "space": {"key": SPACE_KEY},
        "version": {
            "number": next_ver,
            "message": "v7.3: Documented Flexible 'Per week' mode as CRITICAL QA BLOCKER IN UI (Unable to test in UI due to UI-DEFECT-36). Updated Section 4.A Template Creation Matrix."
        },
        "body": {
            "storage": {
                "value": confluence_storage,
                "representation": "storage"
            }
        }
    }

    up_res = client.session.put(f"{client.base_url}/rest/api/content/{PAGE_ID}", json=payload)
    if up_res.status_code == 200:
        print(f"[SUCCESS] Confluence Page updated to Version {next_ver} successfully in ascending order!")
    else:
        print(f"[ERROR] Confluence Update Failed: {up_res.status_code} - {up_res.text}")

if __name__ == "__main__":
    sync_all()
