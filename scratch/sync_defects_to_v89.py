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

crit_count = sum(1 for d in ASCENDING_DEFECTS if d["sev"] == "P1 - CRITICAL")
high_count = sum(1 for d in ASCENDING_DEFECTS if d["sev"] == "P2 - HIGH")
med_count = sum(1 for d in ASCENDING_DEFECTS if d["sev"] == "P3 - MEDIUM")

def img_macro(filename, width="750"):
    if not filename:
        return ""
    return f'<ac:image ac:width="{width}"><ri:attachment ri:filename="{filename}" /></ac:image>'

def build_confluence_storage():
    summary_html = f"""<h2>1. Executive Summary &amp; Defect Metric Overview</h2>
<p>Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal <code>https://sp.dev.zoolwork.com</code> on company <strong>Attendance 12</strong> (<code>3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc</code>), strictly evaluated against the Figma specifications <strong><code>1 Holidays Creation (Company)</code> &amp; <code>2 Holidays Creation (Location)</code> (Node 9135-104238)</strong> and <strong><code>V2_Scheduler &amp; Policy</code> (Node 500-53768 &amp; Node 3702-97230)</strong> covering <strong>Attendance Policy (Overtime, Grace Period, Break)</strong> across English and Arabic localization.</p>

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
      <td><strong>{crit_count}</strong></td>
      <td>DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing; frontend fails to serialize 'totalWorkDurationInMinutes' &amp; 'workDurationInMinutes' in Flexible 'Per week' mode (`UI-36`); Edit Holiday modal completely omits English Holiday Name text input field next to sun icon, breaking holiday API contract and blocking Edit flow testing against Figma V2 (`UI-60`); unable to add holidays for future years: datepicker disables all months in 2027+ and '+ Add Holiday' button is missing on future year landing page (`UI-63`); <strong>CRITICAL TESTING BLOCKER: Inability to add holidays to customized location calendar ('Submit' button unresponsive / dead click, failing to dispatch PATCH request or display validation feedback, blocking QA location testing) (`UI-71`)</strong>; <strong>CRITICAL FUNCTIONAL BUG: Total Duration calculation engine failure in Break Policy ('Total Duration' stays stuck at '0 Mins' despite configured break duration) (`UI-79`)</strong>; <strong>CRITICAL ARCHITECTURAL / API BLOCKER: Backend policy mutation fails to deactivate previous ledger record ('isActive' remains true on edit), creating duplicate active policies in GET queries and triggering HTTP failure on policy deletion/removal (`UI-85`)</strong>; <strong>CRITICAL TESTING BLOCKER: 'Delete' confirmation button in Delete Policy modal is completely unresponsive (dead click), failing to dispatch API call and permanently blocking policy deletion (`UI-87`)</strong>; <strong>CRITICAL TESTING BLOCKER: Grace Period policy edit flow fails with error 'Cit.Attendance:1505' ('Another policy already has exactly the same settings'), erroneously matching existing active record and blocking policy modifications (`UI-96`)</strong>; <strong>CRITICAL TESTING BLOCKER: 'Delete' action in Grace Period Policy row / modal is completely non-functional — frontend fails to dispatch DELETE API call, permanently blocking policy deletion (`UI-97`)</strong></td>
      <td><code>CRIT-DEFECT-01</code>, <code>CRIT-DEFECT-02</code>, <code>CRIT-DEFECT-03</code>, <code>UI-DEFECT-36</code>, <code>UI-DEFECT-60</code>, <code>UI-DEFECT-63</code>, <code>UI-DEFECT-71</code>, <code>UI-DEFECT-79</code>, <code>UI-DEFECT-85</code>, <code>UI-DEFECT-87</code>, <code>UI-DEFECT-96</code>, <code>UI-DEFECT-97</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td><strong>{high_count}</strong></td>
      <td>Visual alignment; RTL layout direction; calculation mismatches; toast copy discrepancies; missing Arabic localization; datepicker past dates/months not disabled (`UI-64`); missing 'Copy Previous Year' workflow (`UI-65`); missing disabled action tooltip (`UI-66`); missing 'Remove Holiday' confirmation dialog &amp; feedback toast (`UI-67`); <strong>Overtime Policy comprehensive form discrepancies: free text multipliers, completely missing 'Holiday' multiplier row, missing 'More about overtime calculation' informational callout card, missing Arabic placeholder 'الإسكان', split radio labels, and title casing mismatch (`UI-72`)</strong>; <strong>Grace Period Policy: Deviation threshold controls implemented as dropdowns instead of numeric text inputs with 'Mins' suffix (`UI-73`)</strong>; <strong>Break Policy: Breaks section container card border and horizontal divider line omitted from live UI (`UI-74`)</strong>; <strong>Global Policy Modals (Overtime, Grace Period, Break) silent validation failure on unconfigured sub-rules and zero inline field error highlighting on Policy Name (`UI-75`)</strong>; <strong>Create Break Policy drawer &amp; validation toast completely unlocalized in Arabic mode (`UI-77`)</strong>; <strong>Create Break Policy: Break Type ('Paid') and Duration ('30 Mins') dropdowns prematurely pre-selected by default instead of unselected placeholder state ('Select ∨') (`UI-78`)</strong>; <strong>Break Policy: Duration control restricted to rigid 15-minute dropdown instead of flexible numeric input with unit badge ('mins') (`UI-80`)</strong>; <strong>Break Policy List Table: 'Break Rules' badges rendered in Purple/Violet (#7F56D9) instead of approved Figma V2 Primary Blue (#175CD3) for Paid breaks, with cramped padding and lack of semantic dual-tone distinction (`UI-82`)</strong>; <strong>Break Policy Landing Page Table: Card header title ('Break Policy List'), column headers ('Break Rules', 'Total Durations'), CTA button ('Create Policy'), and duration units ('Mins 45', '15 Mins') completely unlocalized in Arabic RTL mode (`UI-83`)</strong>; <strong>Delete Policy confirmation modal: 'Delete' CTA button styled in orange (#FA6400) instead of Figma Destructive Red (#D92D20), punctuation space before '?', generic title, and complete omission of Arabic localization and RTL mirroring (`UI-86`)</strong>; <strong>Grace Period Policy: Complete omission of '+ Add Leave' multi-tier deduction workflow &amp; container card border styling (`UI-88`)</strong>; <strong>Grace Period Policy: Deviation Frequency Period dropdown prematurely pre-selected with 'Weekly' by default instead of unselected placeholder state ('Select ∨') (`UI-89`)</strong>; <strong>Grace Period Policy: 'Deduct' days input pre-populated with active value '0' instead of placeholder, failing to clear on focus and causing appended leading-zero strings (e.g. '03.5') (`UI-91`)</strong>; <strong>Grace Period Policy: Landing page table headers, column headers ('Late Check-in allowed', 'Early Check-out allowed', 'Deviations applicable', 'Deduct days - leave balance from'), units, and all action toaster messages (Create, Edit, Delete) completely unlocalized in Arabic RTL mode (`UI-94`)</strong>; <strong>Attendance Policy Edit Flow: Grace Period policy Arabic name ('name.ar') fails to pre-populate in form input field despite being present in API payload, risking silent data loss on save (`UI-95`)</strong>; mislabeled CTA; missing inline policies; RTL failure</td>
      <td><code>UI-DEFECT-06..07</code>, <code>UI-DEFECT-10..35</code>, <code>UI-DEFECT-37..49</code>, <code>UI-DEFECT-54..55</code>, <code>UI-DEFECT-57</code>, <code>UI-DEFECT-62</code>, <code>UI-DEFECT-64..67</code>, <code>UI-DEFECT-72..75</code>, <code>UI-DEFECT-77..78</code>, <code>UI-DEFECT-80</code>, <code>UI-DEFECT-82..83</code>, <code>UI-DEFECT-86</code>, <code>UI-DEFECT-88..89</code>, <code>UI-DEFECT-91</code>, <code>UI-DEFECT-94..95</code>, <code>V2-DEFECT-01..02</code>, <code>V2-DEFECT-05</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td><strong>{med_count}</strong></td>
      <td>Missing inline length validation (`UI-08`); misleading past year copy (`UI-50`); premature remove row icon on single Row 1 (`UI-51`); modal headers &amp; dropdown placeholders (`UI-52`, `UI-53`); toast message copy mismatches (`UI-56`, `UI-61`); extraneous dialog 'X' close icon (`UI-58`); add holiday button styling fill vs link (`UI-59`); location filter dropdown mislabeled 'All Locations' vs 'Location' (`UI-68`); 'Inherited from Company' tag boxy 4px radius vs Figma rounded 9999px pill (`UI-69`); 'Customise Location Holidays' dialog formatting &amp; spelling clash (`UI-70`); <strong>Policy List table card header primary action button mislabeled 'Create' instead of 'Create Policy' across Overtime, Grace Period, and Break tabs &amp; Figma tab header capitalization inconsistencies (`UI-76`)</strong>; <strong>Attendance Policy creation toast notification copy, dynamic policy name interpolation, and icon mismatch vs approved Figma V2 design (`UI-81`)</strong>; <strong>Attendance Policy Edit Flow: Toast notification copy erroneously displays 'Break policy created' instead of 'Break Edited Successfully', fails dynamic policy name interpolation, and renders alert icon (`UI-84`)</strong>; <strong>Grace Period Policy: Policy Name input placeholders inconsistent vs Figma V2 (Arabic input missing placeholder 'الإسكان' &amp; English placeholder discrepancy) (`UI-90`)</strong>; <strong>Attendance Policy: Grace Period creation toast notification copy ('Success' vs 'Grace period Created Successfully'), dynamic policy name interpolation, &amp; leading icon mismatch vs Figma V2 (`UI-92`)</strong>; <strong>Attendance Policy Edit Flow: Grace Period toast notification erroneously displays 'Grace period policy created' instead of 'Grace period Edited Successfully', fails dynamic policy name interpolation, &amp; renders alert icon (`UI-93`)</strong></td>
      <td><code>UI-DEFECT-08</code>, <code>UI-DEFECT-50..53</code>, <code>UI-DEFECT-56</code>, <code>UI-DEFECT-58..59</code>, <code>UI-DEFECT-61</code>, <code>UI-DEFECT-68..70</code>, <code>UI-DEFECT-76</code>, <code>UI-DEFECT-81</code>, <code>UI-DEFECT-84</code>, <code>UI-DEFECT-90</code>, <code>UI-DEFECT-92..93</code></td>
    </tr>
    <tr>
      <td><strong>Total Defects</strong></td>
      <td><strong>{len(ASCENDING_DEFECTS)}</strong></td>
      <td>End-to-end user journeys across Attendance Policy (Overtime, Grace Period, Break), Localization, Company Calendar, Holiday List, Location Customized Holidays, Work Schedule, Shifts &amp; Rotation, and API Integration</td>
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

    matrix_html = f"""<h2>2. Master Defect Matrix (Sorted in Ascending Order: CRIT-01..03, UI-06..97, V2-01..05)</h2>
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

        if "Policy" in d["id"] or "Policy" in d["module"]:
            node_ref = "500-53768"
        elif "Holiday" in d["id"] or "Holiday" in d["module"]:
            node_ref = "9135-104238"
        else:
            node_ref = "3702-97230"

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
      <td>Node <code>{node_ref}</code></td>
    </tr>
    <tr>
      <td style="background-color: rgb(244,245,247);"><strong>Problem Description</strong></td>
      <td>{d["desc"]}</td>
    </tr>
    <tr>
      <td style="background-color: rgb(244,245,247);"><strong>Actual Result (Portal)</strong></td>
      <td><ul>{act_items}</ul></td>
    </tr>
    <tr>
      <td style="background-color: rgb(244,245,247);"><strong>Expected Result (Figma)</strong></td>
      <td><ul>{exp_items}</ul></td>
    </tr>
  </tbody>
</table>
{act_img_part}
{extra_act}
{exp_img_part}
{extra_exp}
<hr />"""
        details_parts.append(card)

    return summary_html + matrix_html + "\n".join(details_parts)

def build_markdown_report():
    md_header = f"""# Attendance 2: UI Defects, Visual Discrepancies & Architectural Inconsistencies Report

**Document Version:** `v40.0 (24-Nov-2026)`  
**Target Environment:** `https://sp.dev.zoolwork.com`  
**Test Company:** `Attendance 12` (`3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc`)  
**Design Reference:** Figma Design V2 (`1 Holidays Creation (Company)` & `2 Holidays Creation (Location)` - Node `9135-104238`, `V2_Scheduler & Policy` - Node `500-53768` & Node `3702-97230`)  
**Confluence Link:** [Attendance 2: UI Defects Report (Page ID {PAGE_ID})](https://zoolworks.atlassian.net/wiki/spaces/{SPACE_KEY}/pages/{PAGE_ID})  
**Author:** Senior QA Automation & UI Testing Specialist  

---

## 1. Executive Summary & Defect Metrics

An exhaustive design-fidelity, UI-layer functional, and multi-language localization audit was performed across the Attendance 2.0 application, including deep inspection of **Attendance Policy — Overtime, Grace Period, and Break** modules against approved Figma V2 specifications (`V2_Scheduler & Policy` - Node `500-53768`). All identified issues have been decomposed into individual, granular bug tickets to support discrete development assignments. A grand total of **{len(ASCENDING_DEFECTS)} active UI defects** have been identified, thoroughly documented with visual side-by-side evidence, and cataloged.

### Metric Overview Table

| Defect Severity | Count | Primary Impact Areas | Defect IDs |
| :--- | :---: | :--- | :--- |
| **P1 - CRITICAL** | **{crit_count}** | DOM crash on company switch; form submission silent failures (0 locations, missing default template); Flexible Per-Week payload failure (`UI-36`); Edit Holiday missing English input (`UI-60`); Inability to add future year holidays (`UI-63`); **Inability to add holidays to customized location calendar (`UI-71`)**; **Total Duration calculation failure in Break Policy ('Total Duration' stays stuck at '0 Mins' despite active break) (`UI-79`)**; **Backend policy mutation fails to deactivate previous ledger record ('isActive' remains true on edit), creating duplicate active policies in GET queries and triggering HTTP failure on policy deletion/removal (`UI-85`)**; **'Delete' confirmation button in Delete Policy modal is completely unresponsive (dead click), failing to dispatch API call and permanently blocking policy deletion (`UI-87`)**; **Grace Period policy edit flow fails with error 'Cit.Attendance:1505' ('Another policy already has exactly the same settings'), erroneously matching existing active record and blocking policy modifications (`UI-96`)**; **'Delete' action in Grace Period Policy row / modal is completely non-functional — frontend fails to dispatch DELETE API call, permanently blocking policy deletion (`UI-97`)** | `CRIT-DEFECT-01..03`, `UI-DEFECT-36`, `UI-DEFECT-60`, `UI-DEFECT-63`, `UI-DEFECT-71`, `UI-DEFECT-79`, `UI-DEFECT-85`, `UI-DEFECT-87`, `UI-DEFECT-96`, `UI-DEFECT-97` |
| **P2 - HIGH** | **{high_count}** | Visual alignment, padding/spacing, RTL layout direction, calculation mismatches, toast copy discrepancies, missing Arabic localization, three-dot active on current dates (`UI-62`), datepicker past dates/months not disabled (`UI-64`), missing 'Copy Previous Year' workflow (`UI-65`), missing disabled action tooltip (`UI-66`), missing 'Remove Holiday' confirmation dialog & feedback toast (`UI-67`), **Overtime form design discrepancies: free text multipliers, missing 'Holiday' row, missing formula callout card, missing Arabic placeholder, & split radio labels (`UI-72`)**, **Grace Period Policy: Deviation threshold controls implemented as dropdowns instead of numeric text inputs with 'Mins' suffix (`UI-73`)**, **Break Policy: Breaks container card border & horizontal divider omitted (`UI-74`)**, **Global Policy modals silent validation failure & missing inline field error highlighting (`UI-75`)**, **Create Break Policy drawer & validation toast completely unlocalized in Arabic mode (`UI-77`)**, **Break Type ('Paid') and Duration ('30 Mins') dropdowns prematurely pre-selected by default instead of unselected placeholder state ('Select ∨') (`UI-78`)**, **Break Policy: Duration control restricted to rigid 15-minute dropdown instead of flexible numeric input with unit badge ('mins') (`UI-80`)**, **Break Policy List Table: 'Break Rules' badges rendered in Purple/Violet (#7F56D9) instead of approved Figma V2 Primary Blue (#175CD3) for Paid breaks, with cramped padding and lack of semantic dual-tone distinction (`UI-82`)**, **Break Policy Landing Page Table: Card header title ('Break Policy List'), column headers ('Break Rules', 'Total Durations'), CTA button ('Create Policy'), and duration units ('Mins 45', '15 Mins') completely unlocalized in Arabic RTL mode (`UI-83`)**, **Delete Policy confirmation modal: 'Delete' CTA button styled in orange (#FA6400) instead of Figma Destructive Red (#D92D20), punctuation space before '?', generic title, and complete omission of Arabic localization and RTL mirroring (`UI-86`)**, **Grace Period Policy: Complete omission of '+ Add Leave' multi-tier deduction workflow & container card border styling (`UI-88`)**, **Grace Period Policy: Deviation Frequency Period dropdown prematurely pre-selected with 'Weekly' by default instead of unselected placeholder state ('Select ∨') (`UI-89`)**, **Grace Period Policy: 'Deduct' days input pre-populated with active value '0' instead of placeholder, failing to clear on focus and causing appended leading-zero strings (e.g. '03.5') (`UI-91`)**, **Grace Period Policy: Landing page table headers, column headers ('Late Check-in allowed', 'Early Check-out allowed', 'Deviations applicable', 'Deduct days - leave balance from'), units, and all action toaster messages (Create, Edit, Delete) completely unlocalized in Arabic RTL mode (`UI-94`)**, **Attendance Policy Edit Flow: Grace Period policy Arabic name ('name.ar') fails to pre-populate in form input field despite being present in API payload, risking silent data loss on save (`UI-95`)**, unhandled API errors | `UI-DEFECT-06..07`, `UI-DEFECT-10..35`, `UI-DEFECT-37..49`, `UI-DEFECT-54..55`, `UI-DEFECT-57`, `UI-DEFECT-62`, `UI-DEFECT-64..67`, `UI-DEFECT-72..75`, `UI-DEFECT-77..78`, `UI-DEFECT-80`, `UI-DEFECT-82..83`, `UI-DEFECT-86`, `UI-DEFECT-88..89`, `UI-DEFECT-91`, `UI-DEFECT-94..95`, `V2-DEFECT-01..02`, `V2-DEFECT-05` |
| **P3 - MEDIUM** | **{med_count}** | Missing inline length validation (`UI-08`), misleading past year copy (`UI-50`), premature remove row icon on single Row 1 (`UI-51`), modal headers & dropdown placeholders (`UI-52`, `UI-53`), toast message copy mismatches (`UI-56`, `UI-61`), extraneous dialog 'X' close icon (`UI-58`), add holiday button styling fill vs link (`UI-59`), location filter dropdown mislabeled 'All Locations' vs 'Location' (`UI-68`), 'Inherited from Company' tag boxy 4px radius vs Figma rounded 9999px pill (`UI-69`), 'Customise Location Holidays' dialog formatting & spelling clash (`UI-70`), **Policy List table card header primary action button mislabeled 'Create' instead of 'Create Policy' across Overtime, Grace Period, and Break tabs & tab header capitalization inconsistencies (`UI-76`)**, **Attendance Policy creation toast notification copy, dynamic policy name interpolation, and icon mismatch vs approved Figma V2 design (`UI-81`)**, **Attendance Policy Edit Flow: Toast notification copy erroneously displays 'Break policy created' instead of 'Break Edited Successfully', fails dynamic policy name interpolation, and renders alert icon (`UI-84`)**, **Grace Period Policy: Policy Name input placeholders inconsistent vs Figma V2 (Arabic input missing placeholder 'الإسكان' & English placeholder discrepancy) (`UI-90`)**, **Attendance Policy: Grace Period creation toast notification copy ('Success' vs 'Grace period Created Successfully'), dynamic policy name interpolation, & leading icon mismatch vs Figma V2 (`UI-92`)**, **Attendance Policy Edit Flow: Grace Period toast notification erroneously displays 'Grace period policy created' instead of 'Grace period Edited Successfully', fails dynamic policy name interpolation, & renders alert icon (`UI-93`)** | `UI-DEFECT-08`, `UI-DEFECT-50..53`, `UI-DEFECT-56`, `UI-DEFECT-58..59`, `UI-DEFECT-61`, `UI-DEFECT-68..70`, `UI-DEFECT-76`, `UI-DEFECT-81`, `UI-DEFECT-84`, `UI-DEFECT-90`, `UI-DEFECT-92..93` |
| **TOTAL** | **{len(ASCENDING_DEFECTS)}** | **Full Attendance 2 Application Surface (Policies, Calendars, Schedules, Templates)** | **All Active Tracked Issues** |

---

## 2. Master Defect Matrix (Sorted Ascending: CRIT-01..03, UI-06..97, V2-01..05)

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

        if "Policy" in d["id"] or "Policy" in d["module"]:
            node_ref = "500-53768"
        elif "Holiday" in d["id"] or "Holiday" in d["module"]:
            node_ref = "9135-104238"
        else:
            node_ref = "3702-97230"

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
    # 1. Update Local Markdown Report
    print(f"\n--- Updating Local Markdown Report: {MD_PATH} ---")
    md_content = build_markdown_report()
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"[MARKDOWN SUCCESS] Saved v40.0 to {MD_PATH}")

    # 2. Build and save Confluence storage HTML
    storage_content = build_confluence_storage()
    storage_path = "scratch/confluence_v89_storage.html"
    with open(storage_path, "w", encoding="utf-8") as f:
        f.write(storage_content)
    print(f"[STORAGE SAVED] Confluence v89 XHTML saved to {storage_path}")

    # 3. Update Confluence to Version 89
    print(f"\n--- Updating Confluence Page {PAGE_ID} to Version 89 ---")
    client = ConfluenceClient()
    res = client.update_page(
        PAGE_ID,
        "Attendance 2: UI Defects Report",
        storage_content,
        "Update v89 (v40.0): Added UI-DEFECT-97 (P1 - CRITICAL): Grace Period policy 'Delete' function not calling API on frontend side, permanently blocking policy deletion. Total 97 defects sorted ascending."
    )
    new_ver = res.get("version", {}).get("number", "Unknown")
    print(f"[CONFLUENCE SUCCESS] Updated to Version {new_ver}!")
