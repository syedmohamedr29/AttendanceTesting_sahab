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

# Load live 36 results
with open("d:/Code/Attendance Testing/scratch/live_ui_36_results.json", "r", encoding="utf-8") as f:
    live_36_results = json.load(f)

# Ensure strictly ascending sorted defects
ASCENDING_DEFECTS = sorted(DEFECTS_DATA, key=lambda d: d["id"])

def img_macro(filename, width="750"):
    if not filename:
        return ""
    return f'<ac:image ac:width="{width}"><ri:attachment ri:filename="{filename}" /></ac:image>'

def build_confluence_storage():
    summary_html = f"""<h2>1. Executive Summary &amp; Defect Metric Overview</h2>
<p>Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal <code>https://sp.dev.zoolwork.com</code> on company <strong>Attendance 12</strong> (<code>3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc</code>), strictly evaluated against the newly provided Figma specification <strong><code>1 Holidays Creation (Company)</code> (Node 9135-104238)</strong> and <strong><code>V2_Scheduler &amp; Policy</code> (Node 3702-97230)</strong>.</p>

<h3>Defect Metric Breakdown: Total Active UI Defects = {len(ASCENDING_DEFECTS)} Issues (Sorted Ascending)</h3>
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
      <td><strong>6</strong></td>
      <td>DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing; frontend fails to serialize 'totalWorkDurationInMinutes' &amp; 'workDurationInMinutes' in Flexible 'Per week' mode (`UI-36`); Edit Holiday modal completely omits English Holiday Name text input field next to sun icon, breaking holiday API contract and blocking Edit flow testing against Figma V2 (`UI-60`); unable to add holidays for future years: datepicker disables all months in 2027+ and '+ Add Holiday' button is missing on future year landing page (`UI-63`)</td>
      <td><code>CRIT-DEFECT-01</code>, <code>CRIT-DEFECT-02</code>, <code>CRIT-DEFECT-03</code>, <code>UI-DEFECT-36</code>, <code>UI-DEFECT-60</code>, <code>UI-DEFECT-63</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td><strong>49</strong></td>
      <td>Empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; summary card layout/sticky; section vertical spacing; work schedule day order; field label mismatch; shift type icons &amp; copy; work schedule fixed controls/footer; shift duration calculation failure; missing day-off hyphen; toggle switch flicker &amp; copy timing failure; footer layout collapse &amp; trailing comma; unimplemented preview button; remove work schedule footer; missing alternating summary &amp; banner card; global responsiveness breakdown (&lt; 992px); frontend payload serialization; toast notification copy mismatch; calendar landing header colors; hardcoded default Arabic payload injection; toast title unlocalized in Arabic; flexible hours card controls; flexible hours input coerces empty to '0'; missing range/format validation; flexible duration conversion &amp; rounding flaws; copy first day missing in flexible per-week; flexible hours stepper down arrow decrements into negative values; backend API error toast 'SomethingWentWrong' unlocalized in Arabic; calendar card working days miscalculation &amp; missing split badge/menu; calendar view page design inconsistencies; edit shift UI &amp; labels mismatch; version history unlocalized in Arabic; angular SPA routing duplicate headers; company holiday list table layout &amp; missing duration/status columns (`UI-44`); row action kebab disabled on past holidays blocking edit/delete (`UI-45`); holiday modal silent validation failure on empty submit (`UI-46`); holiday delete modal grammatical typo missing '?' &amp; abbreviated title (`UI-47`); missing Arabic holiday name input in creation modal (`UI-48`); Submit button remains enabled on unfilled modal form (`UI-49`); modal date column headers unlocalized in Arabic (`UI-54`); End Date fails to auto-populate from Start Date (`UI-55`); Holiday List table 'Date' header &amp; cell format unlocalized in Arabic (`UI-57`); row action three-dot menu ('⋮') remains enabled on current date holidays instead of being disabled for past and current dates (`UI-62`); <strong>datepicker fails to disable past dates (1-19 Nov) and past months in current year holiday calendar, allowing selection of invalid dates rejected by API ('Cit.Attendance:1706') (`UI-64`)</strong>; mislabeled CTA; missing inline policies; RTL failure</td>
      <td><code>UI-DEFECT-06</code>, <code>UI-DEFECT-07</code>, <code>UI-DEFECT-10</code>..<code>UI-DEFECT-35</code>, <code>UI-DEFECT-37</code>..<code>UI-DEFECT-49</code>, <code>UI-DEFECT-54</code>, <code>UI-DEFECT-55</code>, <code>UI-DEFECT-57</code>, <code>UI-DEFECT-62</code>, <code>UI-DEFECT-64</code>, <code>V2-DEFECT-01</code>, <code>V2-DEFECT-02</code>, <code>V2-DEFECT-05</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td><strong>9</strong></td>
      <td>Missing inline length validation on 7-character template code (`UI-08`); misleading empty state copy on past years instructing users to add holidays (`UI-50`); premature remove row icon on single Row 1 (`UI-51`); modal header mislabeled 'Name' instead of 'Holiday Name' (`UI-52`); type dropdown placeholder mislabeled 'Holiday Type' instead of 'Select Type' (`UI-53`); creation toast notification title &amp; copy mismatch vs Figma V2 (`UI-56`); extraneous 'X' close icon in Publish dialog header (`UI-58`); table card '+ Add Holiday' button incorrectly styled as primary solid fill instead of Figma V2 text/ghost link (`UI-59`); deletion toast notification title &amp; copy mismatch vs Figma V2 (`UI-61`)</td>
      <td><code>UI-DEFECT-08</code>, <code>UI-DEFECT-50</code>, <code>UI-DEFECT-51</code>, <code>UI-DEFECT-52</code>, <code>UI-DEFECT-53</code>, <code>UI-DEFECT-56</code>, <code>UI-DEFECT-58</code>, <code>UI-DEFECT-59</code>, <code>UI-DEFECT-61</code></td>
    </tr>
    <tr>
      <td><strong>Total Defects</strong></td>
      <td><strong>{len(ASCENDING_DEFECTS)}</strong></td>
      <td>End-to-end user journeys across Company Calendar, Holiday List, Work Schedule, Shifts &amp; Rotation, Localization, Layout, and API Integration</td>
      <td>All {len(ASCENDING_DEFECTS)} Active Tracked Issues</td>
    </tr>
  </tbody>
</table>
<hr />
"""

    table_rows = []
    for d in ASCENDING_DEFECTS:
        sev_macro = f'<ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">{d["color"]}</ac:parameter><ac:parameter ac:name="title">{d["sev"]}</ac:parameter></ac:structured-macro>'
        act_thumb = f'{img_macro(d["act_img"], "130")}<br /><small>{d["act_label"]}</small>' if d.get("act_img") else f'<em>{d.get("act_label", "")}</em>'
        exp_thumb = f'{img_macro(d["exp_img"], "130")}<br /><small>{d["exp_label"]}</small>' if d.get("exp_img") else f'<em>{d.get("exp_label", "")}</em>'
        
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

    matrix_html = f"""<h2>2. Master Defect Matrix (Sorted in Ascending Order: CRIT-01..03, UI-06..64, V2-01..05)</h2>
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

    detail_blocks = []
    for d in ASCENDING_DEFECTS:
        sev_macro = f'<ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">{d["color"]}</ac:parameter><ac:parameter ac:name="title">{d["sev"]}</ac:parameter></ac:structured-macro>'
        act_full = f'<p><strong>Actual Screenshot (Red-Line Marked):</strong></p>{img_macro(d["act_img"], "750")}' if d.get("act_img") else f'<p><em>Actual Screen: {d.get("act_label", "")}</em></p>'
        exp_full = f'<p><strong>Expected Specification Screenshot (Figma V2):</strong></p>{img_macro(d["exp_img"], "750")}' if d.get("exp_img") else f'<p><em>Expected Screen: {d.get("exp_label", "")}</em></p>'
        
        extra_act = f'<p><strong>Additional Actual Evidence ({d.get("extra_act_label", "Full Page")}):</strong></p>{img_macro(d["extra_act_img"], "750")}' if d.get("extra_act_img") else ""
        extra_exp = f'<p><strong>Additional Expected Specification ({d.get("extra_exp_label", "Full Page")}):</strong></p>{img_macro(d["extra_exp_label"], "750")}' if d.get("extra_exp_img") else ""

        act_list = "".join(f"<li>{item}</li>" for item in d["actual_result"].split("\n"))
        exp_list = "".join(f"<li>{item}</li>" for item in d["expected_result"].split("\n"))
        
        node_ref = "9135-104238" if "Holiday" in d["id"] or "Holiday" in d["module"] else "3702-97230"
        block = f"""<h3>{d["id"]}: {d["title"]}</h3>
<table>
  <tbody>
    <tr>
      <td><strong>Date Logged:</strong> {d["date"]}</td>
      <td><strong>Severity:</strong> {sev_macro}</td>
      <td><strong>Target Module:</strong> <code>{d["module"]}</code></td>
      <td><strong>Figma Node:</strong> <code>{node_ref}</code></td>
    </tr>
  </tbody>
</table>

<h4>Problem Description</h4>
<p>{d["desc"].replace(chr(10), '<br />')}</p>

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
<h3>A. Template Types Creation Matrix on Attendance 12</h3>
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
      <td><strong>CRITICAL BLOCKER (UI-DEFECT-36): Unable to test in UI.</strong> Entering weekly hours (168h / 167.98h) and clicking 'Add Shift' triggers <code>Error: SomethingWentWrong</code> because the frontend drops weekly hours from the payload, sending <code>totalWorkDurationInMinutes: 0</code>.</td>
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

<h3>B. Live UI Execution Matrix: Flexible Hours Scenarios (36 Scenarios Tested)</h3>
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
<hr />
"""
    return summary_html + matrix_html + details_html + functional_html

# Update Confluence
client = ConfluenceClient()
print(f"\n--- Updating Confluence Page {PAGE_ID} ---")
storage_content = build_confluence_storage()
res = client.update_page(
    PAGE_ID,
    "Attendance 2: UI Defects Report",
    storage_content,
    f"Update v61 (v16.0): Added UI-DEFECT-64 for datepicker failing to disable past dates and past months in current year calendar, allowing invalid dates rejected by API Rule 1706. Total 64 defects sorted ascending."
)
new_ver = res.get("version", {}).get("number", "Unknown")
print(f"[CONFLUENCE SUCCESS] Updated to Version {new_ver}!")

# Update Markdown Report
print(f"\n--- Updating Local Markdown Report: {MD_PATH} ---")
def build_markdown_report():
    md_header = f"""# Attendance 2: UI Defects, Visual Discrepancies & Architectural Inconsistencies Report

**Document Version:** `v16.0 (20-Nov-2026)`  
**Target Environment:** `https://sp.dev.zoolwork.com`  
**Test Company:** `Attendance 12` (`3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc`)  
**Design Reference:** Figma Files `V2_Scheduler & Policy` (Node `3702-97230`) & `1 Holidays Creation (Company)` (Node `9135-104238`)  
**Total Active Tracked Defects:** **{len(ASCENDING_DEFECTS)} Issues** (Strict Alphanumeric Ascending Order: `CRIT-01..03` -> `UI-06..64` -> `V2-01..05`)  
**Confluence Link:** [Attendance 2: UI Defects Report (Page ID {PAGE_ID})](https://zoolworks.atlassian.net/wiki/spaces/{SPACE_KEY}/pages/{PAGE_ID}) (Version {new_ver})

---

## 1. Executive Summary & Defect Metric Overview

Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal `https://sp.dev.zoolwork.com` on company **Attendance 12** (`3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc`), strictly evaluated against the new Figma specification **`1 Holidays Creation (Company)` (Node 9135-104238)** and **`V2_Scheduler & Policy` (Node 3702-97230)**.

### Defect Metric Breakdown: Total Active UI Defects = {len(ASCENDING_DEFECTS)} Issues (Sorted Ascending)

| Defect Severity | Count | Primary Impact Areas | Defect IDs (Ascending) |
| :--- | :---: | :--- | :--- |
| **P1 - Critical** | **6** | DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing; frontend fails to serialize 'totalWorkDurationInMinutes' & 'workDurationInMinutes' in Flexible 'Per week' mode (`UI-36`); Edit Holiday modal completely omits English Holiday Name text input field next to sun icon, breaking holiday API contract and blocking Edit flow testing against Figma V2 (`UI-60`); unable to add holidays for future years: datepicker disables all months in 2027+ and '+ Add Holiday' button is missing on future year landing page (`UI-63`) | `CRIT-DEFECT-01`, `CRIT-DEFECT-02`, `CRIT-DEFECT-03`, `UI-DEFECT-36`, `UI-DEFECT-60`, `UI-DEFECT-63` |
| **P2 - High** | **49** | Empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; summary card layout/sticky; section vertical spacing; work schedule day order; field label mismatch; shift type icons & copy; work schedule fixed controls/footer; shift duration calculation failure; missing day-off hyphen; toggle switch flicker & copy timing failure; footer layout collapse & trailing comma; unimplemented preview button; remove work schedule footer; missing alternating summary & banner card; global responsiveness breakdown (< 992px); frontend payload serialization; toast notification copy mismatch; calendar landing header colors; hardcoded default Arabic payload injection; toast title unlocalized in Arabic; flexible hours card controls; flexible hours input coerces empty to '0'; missing range/format validation; flexible duration conversion & rounding flaws; copy first day missing in flexible per-week; flexible hours stepper down arrow decrements into negative values; backend API error toast 'SomethingWentWrong' unlocalized in Arabic; calendar card working days miscalculation & missing split badge/menu; calendar view page design inconsistencies; edit shift UI & labels mismatch; version history unlocalized in Arabic; angular SPA routing duplicate headers; company holiday list table layout & missing duration/status columns (`UI-44`); row action kebab disabled on past holidays blocking edit/delete (`UI-45`); holiday modal silent validation failure on empty submit (`UI-46`); holiday delete modal grammatical typo missing '?' & abbreviated title (`UI-47`); missing Arabic holiday name input in creation modal (`UI-48`); Submit button remains enabled on unfilled modal form (`UI-49`); modal date column headers unlocalized in Arabic (`UI-54`); End Date fails to auto-populate from Start Date (`UI-55`); Holiday List table 'Date' header & cell format unlocalized in Arabic (`UI-57`); row action three-dot menu ('⋮') remains enabled on current date holidays instead of being disabled for past and current dates (`UI-62`); <strong>datepicker fails to disable past dates (1-19 Nov) and past months in current year holiday calendar, allowing selection of invalid dates rejected by API ('Cit.Attendance:1706') (`UI-64`)</strong>; mislabeled CTA; missing inline policies; RTL failure | `UI-DEFECT-06`, `UI-DEFECT-07`, `UI-DEFECT-10`..`UI-DEFECT-35`, `UI-DEFECT-37`..`UI-DEFECT-49`, `UI-DEFECT-54`, `UI-DEFECT-55`, `UI-DEFECT-57`, `UI-DEFECT-62`, `UI-DEFECT-64`, `V2-DEFECT-01`, `V2-DEFECT-02`, `V2-DEFECT-05` |
| **P3 - Medium** | **9** | Missing inline length validation on 7-character template code (`UI-08`); misleading empty state copy on past years instructing users to add holidays (`UI-50`); premature remove row icon on single Row 1 (`UI-51`); modal header mislabeled 'Name' instead of 'Holiday Name' (`UI-52`); type dropdown placeholder mislabeled 'Holiday Type' instead of 'Select Type' (`UI-53`); creation toast notification title & copy mismatch vs Figma V2 (`UI-56`); extraneous 'X' close icon in Publish dialog header (`UI-58`); table card '+ Add Holiday' button incorrectly styled as primary solid fill instead of Figma V2 text/ghost link (`UI-59`); deletion toast notification title & copy mismatch vs Figma V2 (`UI-61`) | `UI-DEFECT-08`, `UI-DEFECT-50`, `UI-DEFECT-51`, `UI-DEFECT-52`, `UI-DEFECT-53`, `UI-DEFECT-56`, `UI-DEFECT-58`, `UI-DEFECT-59`, `UI-DEFECT-61` |
| **Total Defects** | **{len(ASCENDING_DEFECTS)}** | End-to-end user journeys across Company Calendar, Holiday List, Work Schedule, Shifts & Rotation, Localization, Layout, and API Integration | **All {len(ASCENDING_DEFECTS)} Active Tracked Issues** |

---

## 2. Master Defect Matrix (Ascending Order: CRIT-01..03, UI-06..64, V2-01..05)

| Defect ID | Date | Severity | Target Module | Description | Actual Result | Actual Screenshot | Expected Result (Figma V2) | Expected Screenshot (Figma V2) |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- | :--- | :---: | :--- | :---: |
"""
    matrix_rows = []
    for d in ASCENDING_DEFECTS:
        sev_badge = f'`{d["sev"].lower()}`'
        act_thumb = f'[{d["act_label"]}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["act_img"]})' if d.get("act_img") else f'*{d.get("act_label", "")}*'
        exp_thumb = f'[{d["exp_label"]}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["exp_img"]})' if d.get("exp_img") else f'*{d.get("exp_label", "")}*'
        
        act_text = d["actual_result"].replace("\n", "<br>")
        exp_text = d["expected_result"].replace("\n", "<br>")
        desc_text = d["desc"].replace("\n", " ")
        
        matrix_rows.append(f'| **[{d["id"]}](#{d["id"].lower()})** | {d["date"]} | {sev_badge} | `{d["module"]}` | **{d["title"]}**<br>{desc_text} | {act_text} | {act_thumb} | {exp_text} | {exp_thumb} |')

    matrix_section = "\n".join(matrix_rows) + "\n\n---\n\n## 3. Detailed Defect Investigations & Evidence (Ascending Order)\n\n"

    details_parts = []
    for d in ASCENDING_DEFECTS:
        act_img_md = f'![{d["act_label"]}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["act_img"]})' if d.get("act_img") else f'*{d.get("act_label", "")}*'
        exp_img_md = f'![{d["exp_label"]}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["exp_img"]})' if d.get("exp_img") else f'*{d.get("exp_label", "")}*'
        
        extra_act_md = f'\n\n**Additional Actual Evidence ({d.get("extra_act_label", "Full Page")}):**\n![{d.get("extra_act_label", "Full Page")}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["extra_act_img"]})' if d.get("extra_act_img") else ""
        extra_exp_md = f'\n\n**Additional Expected Specification ({d.get("extra_exp_label", "Full Page")}):**\n![{d.get("extra_exp_label", "Full Page")}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d["extra_exp_img"]})' if d.get("extra_exp_img") else ""

        act_items = "\n".join(f"- {line}" for line in d["actual_result"].split("\n"))
        exp_items = "\n".join(f"- {line}" for line in d["expected_result"].split("\n"))

        node_ref = "9135-104238" if "Holiday" in d["id"] or "Holiday" in d["module"] else "3702-97230"
        card = f"""### {d["id"]}: {d["title"]}

| Field | Detail |
| :--- | :--- |
| **Date Logged** | {d["date"]} |
| **Severity** | **{d["sev"]}** |
| **Target Module** | `{d["module"]}` |
| **Figma Reference** | Node `{node_ref}` |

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

---
"""
        details_parts.append(card)

    return md_header + matrix_section + "\n".join(details_parts)

md_content = build_markdown_report()
with open(MD_PATH, "w", encoding="utf-8") as f:
    f.write(md_content)
print(f"[MARKDOWN SUCCESS] Saved v16.0 to {MD_PATH}")
