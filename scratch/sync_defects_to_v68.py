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

# Load live 36 results if exists
try:
    with open("d:/Code/Attendance Testing/scratch/live_ui_36_results.json", "r", encoding="utf-8") as f:
        live_36_results = json.load(f)
except Exception:
    live_36_results = {}

# Ensure strictly ascending sorted defects
def sort_key(d):
    did = d["id"]
    if did.startswith("CRITICAL-"):
        return (1, int(did.split("-")[1]))
    elif did.startswith("UI-DEFECT-"):
        return (2, int(did.split("-")[2]))
    elif did.startswith("V2-DEFECT-"):
        return (3, int(did.split("-")[2]))
    return (4, did)

ASCENDING_DEFECTS = sorted(DEFECTS_DATA, key=sort_key)

def img_macro(filename, width="750"):
    if not filename:
        return ""
    return f'<ac:image ac:width="{width}"><ri:attachment ri:filename="{filename}" /></ac:image>'

def build_confluence_storage():
    summary_html = f"""<h2>1. Executive Summary &amp; Defect Metric Overview</h2>
<p>Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal <code>https://sp.dev.zoolwork.com</code> on company <strong>Attendance 12</strong> (<code>3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc</code>), strictly evaluated against the newly provided Figma specification <strong><code>1 Holidays Creation (Company)</code> &amp; <code>2 Holidays Creation (Location)</code> (Node 9135-104238)</strong> and <strong><code>V2_Scheduler &amp; Policy</code> (Node 3702-97230)</strong>.</p>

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
      <td><strong>7</strong></td>
      <td>DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing; frontend fails to serialize 'totalWorkDurationInMinutes' &amp; 'workDurationInMinutes' in Flexible 'Per week' mode (`UI-36`); Edit Holiday modal completely omits English Holiday Name text input field next to sun icon, breaking holiday API contract and blocking Edit flow testing against Figma V2 (`UI-60`); unable to add holidays for future years: datepicker disables all months in 2027+ and '+ Add Holiday' button is missing on future year landing page (`UI-63`); <strong>CRITICAL TESTING BLOCKER: Inability to add holidays to customized location calendar ('Submit' button unresponsive / dead click, failing to dispatch PATCH request or display validation feedback, blocking QA location testing) (`UI-71`)</strong></td>
      <td><code>CRIT-DEFECT-01</code>, <code>CRIT-DEFECT-02</code>, <code>CRIT-DEFECT-03</code>, <code>UI-DEFECT-36</code>, <code>UI-DEFECT-60</code>, <code>UI-DEFECT-63</code>, <code>UI-DEFECT-71</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td><strong>52</strong></td>
      <td>Empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; summary card layout/sticky; section vertical spacing; work schedule day order; field label mismatch; shift type icons &amp; copy; work schedule fixed controls/footer; shift duration calculation failure; missing day-off hyphen; toggle switch flicker &amp; copy timing failure; footer layout collapse &amp; trailing comma; unimplemented preview button; remove work schedule footer; missing alternating summary &amp; banner card; global responsiveness breakdown (&lt; 992px); frontend payload serialization; toast notification copy mismatch; calendar landing header colors; hardcoded default Arabic payload injection; toast title unlocalized in Arabic; flexible hours card controls; flexible hours input coerces empty to '0'; missing range/format validation; flexible duration conversion &amp; rounding flaws; copy first day missing in flexible per-week; flexible hours stepper down arrow decrements into negative values; backend API error toast 'SomethingWentWrong' unlocalized in Arabic; calendar card working days miscalculation &amp; missing split badge/menu; calendar view page design inconsistencies; edit shift UI &amp; labels mismatch; version history unlocalized in Arabic; angular SPA routing duplicate headers; company holiday list table layout &amp; missing duration/status columns (`UI-44`); row action kebab disabled on past holidays blocking edit/delete (`UI-45`); holiday modal silent validation failure on empty submit (`UI-46`); holiday delete modal grammatical typo missing '?' &amp; abbreviated title (`UI-47`); missing Arabic holiday name input in creation modal (`UI-48`); Submit button remains enabled on unfilled modal form (`UI-49`); modal date column headers unlocalized in Arabic (`UI-54`); End Date fails to auto-populate from Start Date (`UI-55`); Holiday List table 'Date' header &amp; cell format unlocalized in Arabic (`UI-57`); row action three-dot menu ('⋮') remains enabled on current date holidays instead of being disabled for past and current dates (`UI-62`); datepicker fails to disable past dates (1-19 Nov) and past months in current year holiday calendar, allowing selection of invalid dates rejected by API ('Cit.Attendance:1706') (`UI-64`); complete omission of 'Copy Previous Year' workflow in Holiday List: empty state missing action button, confirmation dialog omitted, and rollover logic unimplemented (`UI-65`); missing informative tooltip on disabled three-dot action menu for past and current date holidays ('Only future holidays can be edited or deleted.') (`UI-66`); complete omission of 'Remove Holiday' confirmation dialog and success toast feedback in creation modal: rows deleted silently without user protection or feedback (`UI-67`); mislabeled CTA; missing inline policies; RTL failure</td>
      <td><code>UI-DEFECT-06</code>, <code>UI-DEFECT-07</code>, <code>UI-DEFECT-10</code>..<code>UI-DEFECT-35</code>, <code>UI-DEFECT-37</code>..<code>UI-DEFECT-49</code>, <code>UI-DEFECT-54</code>, <code>UI-DEFECT-55</code>, <code>UI-DEFECT-57</code>, <code>UI-DEFECT-62</code>, <code>UI-DEFECT-64</code>..<code>UI-DEFECT-67</code>, <code>V2-DEFECT-01</code>, <code>V2-DEFECT-02</code>, <code>V2-DEFECT-05</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td><strong>12</strong></td>
      <td>Missing inline length validation on 7-character template code (`UI-08`); misleading empty state copy on past years instructing users to add holidays (`UI-50`); premature remove row icon on single Row 1 (`UI-51`); modal header mislabeled 'Name' instead of 'Holiday Name' (`UI-52`); type dropdown placeholder mislabeled 'Holiday Type' instead of 'Select Type' (`UI-53`); creation toast notification title &amp; copy mismatch vs Figma V2 (`UI-56`); extraneous 'X' close icon in Publish dialog header (`UI-58`); table card '+ Add Holiday' button incorrectly styled as primary solid fill instead of Figma V2 text/ghost link (`UI-59`); deletion toast notification title &amp; copy mismatch vs Figma V2 (`UI-61`); location filter dropdown placeholder mislabeled as 'All Locations' instead of Figma V2 specification 'Location' (`UI-68`); 'Inherited from Company' tag / badge styling discrepancy: boxy rectangle ('border-radius: 4px') instead of Figma V2 rounded capsule pill ('border-radius: 9999px') (`UI-69`); 'Customise Location Holidays' dialog formatting &amp; spelling clash: missing paragraph break and button spelling 'Customize' vs 'Customise' (`UI-70`)</td>
      <td><code>UI-DEFECT-08</code>, <code>UI-DEFECT-50</code>, <code>UI-DEFECT-51</code>, <code>UI-DEFECT-52</code>, <code>UI-DEFECT-53</code>, <code>UI-DEFECT-56</code>, <code>UI-DEFECT-58</code>, <code>UI-DEFECT-59</code>, <code>UI-DEFECT-61</code>, <code>UI-DEFECT-68</code>..<code>UI-DEFECT-70</code></td>
    </tr>
    <tr>
      <td><strong>Total Defects</strong></td>
      <td><strong>{len(ASCENDING_DEFECTS)}</strong></td>
      <td>End-to-end user journeys across Company Calendar, Holiday List, Location Customized Holidays, Work Schedule, Shifts &amp; Rotation, Localization, Layout, and API Integration</td>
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

    matrix_html = f"""<h2>2. Master Defect Matrix (Sorted in Ascending Order: CRIT-01..03, UI-06..71, V2-01..05)</h2>
<table>
  <thead>
    <tr>
      <th style="background-color: rgb(7,71,166);color: white;">Defect ID</th>
      <th style="background-color: rgb(7,71,166);color: white;">Date</th>
      <th style="background-color: rgb(7,71,166);color: white;">Severity</th>
      <th style="background-color: rgb(7,71,166);color: white;">Module</th>
      <th style="background-color: rgb(7,71,166);color: white;">Defect Title &amp; Description</th>
      <th style="background-color: rgb(7,71,166);color: white;">Actual Result (Live Portal)</th>
      <th style="background-color: rgb(7,71,166);color: white;">Actual Evidence</th>
      <th style="background-color: rgb(7,71,166);color: white;">Expected Result (Figma V2 Spec)</th>
      <th style="background-color: rgb(7,71,166);color: white;">Expected Evidence</th>
    </tr>
  </thead>
  <tbody>
{chr(10).join(table_rows)}
  </tbody>
</table>
<hr />
"""

    details_parts = ["""<h2>3. Granular Defect Breakdown &amp; Evidence Cards</h2>
<p>Each active defect is documented below with red-line marked screenshots, exact DOM/CSS selectors, API failure mappings, and Figma V2 design system specifications.</p>"""]

    for d in ASCENDING_DEFECTS:
        sev_macro = f'<ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">{d["color"]}</ac:parameter><ac:parameter ac:name="title">{d["sev"]}</ac:parameter></ac:structured-macro>'
        act_img_part = f"""<h4>Actual Live Behavior (Portal Evidence)</h4>
<p><strong>Observation:</strong> {d.get("act_label", "")}</p>
{img_macro(d.get("act_img"), "750")}""" if d.get("act_img") else ""

        extra_act = f"""<p><strong>Additional Actual Evidence:</strong></p>{img_macro(d.get("extra_act_img"), "750")}""" if d.get("extra_act_img") else ""

        exp_img_part = f"""<h4>Expected Design Specification (Figma V2 Reference)</h4>
<p><strong>Specification:</strong> {d.get("exp_label", "")}</p>
{img_macro(d.get("exp_img"), "750")}""" if d.get("exp_img") else ""

        extra_exp = f"""<p><strong>Additional Expected Specification:</strong></p>{img_macro(d.get("extra_exp_label"), "750")}""" if d.get("extra_exp_label") else ""

        act_items = "".join(f"<li>{line}</li>" for line in d["actual_result"].split("\n"))
        exp_items = "".join(f"<li>{line}</li>" for line in d["expected_result"].split("\n"))

        card = f"""<h3>{d["id"]}: {d["title"]}</h3>
<table>
  <tbody>
    <tr>
      <td style="width: 20%; background-color: rgb(244,245,247);"><strong>Date Logged</strong></td>
      <td>{d["date"]}</td>
    </tr>
    <tr>
      <td style="background-color: rgb(244,245,247);"><strong>Severity</strong></td>
      <td>{sev_macro}</td>
    </tr>
    <tr>
      <td style="background-color: rgb(244,245,247);"><strong>Target Module</strong></td>
      <td><code>{d["module"]}</code></td>
    </tr>
    <tr>
      <td style="background-color: rgb(244,245,247);"><strong>Figma Reference</strong></td>
      <td>Node <code>9135-104238</code> (Holidays Creation) / Node <code>3702-97230</code> (V2 Scheduler &amp; Policy)</td>
    </tr>
  </tbody>
</table>
<h4>Problem Description</h4>
<p>{d["desc"]}</p>
<h4>Actual Result (Live Portal Behavior)</h4>
<ul>
  {act_items}
</ul>
{act_img_part}
{extra_act}
<h4>Expected Result (Figma V2 Specification)</h4>
<ul>
  {exp_items}
</ul>
{exp_img_part}
{extra_exp}
<hr />
"""
        details_parts.append(card)

    storage_content = summary_html + matrix_html + "\n".join(details_parts)
    return storage_content

def build_markdown_report():
    md_header = f"""# Attendance 2: UI Defects, Visual Discrepancies & Architectural Inconsistencies Report

**Document Version:** `v23.0 (20-Nov-2026)`  
**Target Environment:** `https://sp.dev.zoolwork.com`  
**Test Company:** `Attendance 12` (`3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc`)  
**Design Reference:** Figma Design V2 (`1 Holidays Creation (Company)` & `2 Holidays Creation (Location)` - Node `9135-104238` & `V2_Scheduler & Policy` - Node `3702-97230`)  
**Confluence Link:** [Attendance 2: UI Defects Report (Page ID {PAGE_ID})](https://zoolworks.atlassian.net/wiki/spaces/{SPACE_KEY}/pages/{PAGE_ID})  
**Author:** Senior QA Automation & UI Testing Specialist  

---

## 1. Executive Summary & Defect Metrics

An exhaustive design-fidelity and UI-layer functional audit was performed across the Attendance 2.0 application. A grand total of **{len(ASCENDING_DEFECTS)} active UI defects** have been identified, thoroughly documented with visual evidence, and synchronized to Confluence.

### Metric Overview Table

| Defect Severity | Count | Primary Impact Areas | Defect IDs |
| :--- | :---: | :--- | :--- |
| **P1 - CRITICAL** | **7** | DOM crash on company switch; form submission silent failures (0 locations, missing default template); Flexible Per-Week payload failure (`UI-36`); Edit Holiday missing English input (`UI-60`); Inability to add future year holidays (`UI-63`); **Inability to add holidays to customized location calendar (`UI-71`)** | `CRIT-DEFECT-01..03`, `UI-DEFECT-36`, `UI-DEFECT-60`, `UI-DEFECT-63`, `UI-DEFECT-71` |
| **P2 - HIGH** | **52** | Visual alignment, padding/spacing, RTL layout direction, calculation mismatches, toast copy discrepancies, missing Arabic localization, three-dot active on current dates (`UI-62`), datepicker past dates/months not disabled (`UI-64`), missing 'Copy Previous Year' workflow (`UI-65`), missing disabled action tooltip (`UI-66`), missing 'Remove Holiday' confirmation dialog & feedback toast (`UI-67`), unhandled API errors | `UI-DEFECT-06..07`, `UI-DEFECT-10..35`, `UI-DEFECT-37..49`, `UI-DEFECT-54..55`, `UI-DEFECT-57`, `UI-DEFECT-62`, `UI-DEFECT-64..67`, `V2-DEFECT-01..02`, `V2-DEFECT-05` |
| **P3 - MEDIUM** | **12** | Missing inline length validation (`UI-08`), misleading past year empty state copy (`UI-50`), premature remove row icon on single Row 1 (`UI-51`), modal headers & dropdown placeholders (`UI-52`, `UI-53`), toast message copy mismatches (`UI-56`, `UI-61`), extraneous dialog 'X' close icon (`UI-58`), add holiday button styling fill vs link (`UI-59`), location filter dropdown mislabeled 'All Locations' vs 'Location' (`UI-68`), 'Inherited from Company' tag boxy 4px radius vs Figma rounded 9999px pill (`UI-69`), 'Customise Location Holidays' dialog formatting & spelling clash (`UI-70`) | `UI-DEFECT-08`, `UI-DEFECT-50..53`, `UI-DEFECT-56`, `UI-DEFECT-58..59`, `UI-DEFECT-61`, `UI-DEFECT-68..70` |
| **TOTAL** | **{len(ASCENDING_DEFECTS)}** | **Full Attendance 2 Application Surface** | **All Active Tracked Issues** |

---

## 2. Master Defect Matrix (Sorted Ascending: CRIT-01..03, UI-06..71, V2-01..05)

| Defect ID | Date | Severity | Target Module | Defect Title & Description | Actual Result | Expected Result | Evidence Reference |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
"""

    matrix_rows = []
    for d in ASCENDING_DEFECTS:
        act_summary = d["actual_result"].split("\n")[0]
        exp_summary = d["expected_result"].split("\n")[0]
        ev_file = d.get("act_img") or d.get("evidence") or "N/A"
        matrix_rows.append(f"| **{d['id']}** | {d['date']} | **{d['sev']}** | `{d['module']}` | **{d['title']}** | {act_summary} | {exp_summary} | `{ev_file}` |")

    matrix_section = "\n".join(matrix_rows) + "\n\n---\n\n## 3. Granular Defect Breakdown & Evidence Cards\n\n"

    details_parts = []
    for d in ASCENDING_DEFECTS:
        act_img_md = f"![Actual - {d.get('act_label', '')}](screenshots/annotated/{d['act_img']})\n" if d.get("act_img") else ""
        extra_act_md = f"![Extra Actual Evidence](screenshots/annotated/{d['extra_act_img']})\n" if d.get("extra_act_img") else ""
        exp_img_md = f"![Expected - {d.get('exp_label', '')}](screenshots/annotated/{d['exp_img']})\n" if d.get("exp_img") else ""
        extra_exp_md = f"![Extra Expected Evidence](screenshots/annotated/{d['extra_exp_label']})\n" if d.get("extra_exp_label") else ""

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

if __name__ == "__main__":
    # Update Confluence
    client = ConfluenceClient()
    print(f"\n--- Updating Confluence Page {PAGE_ID} ---")
    storage_content = build_confluence_storage()
    res = client.update_page(
        PAGE_ID,
        "Attendance 2: UI Defects Report",
        storage_content,
        "Update v68 (v23.0): Added UI-DEFECT-71 (P1 - CRITICAL TESTING BLOCKER): Inability to add holidays to customized location calendar ('Submit' button unresponsive / dead click, failing to dispatch PATCH request or display validation errors). Total 71 defects sorted ascending."
    )
    new_ver = res.get("version", {}).get("number", "Unknown")
    print(f"[CONFLUENCE SUCCESS] Updated to Version {new_ver}!")

    # Update Local Markdown
    print(f"\n--- Updating Local Markdown Report: {MD_PATH} ---")
    md_content = build_markdown_report()
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"[MARKDOWN SUCCESS] Saved v23.0 to {MD_PATH}")
