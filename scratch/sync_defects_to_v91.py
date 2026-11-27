# -*- coding: utf-8 -*-
"""
Synchronizes master defect dataset (104 defects) to:
1. Local Markdown Report: UI Defects/Attendance_UI_Defects_Report.md (v42.0)
2. Confluence Page ID: 1572143107 (Attendance 2: UI Defects Report) -> Version 91
Includes:
- UI-DEFECT-98 (Overtime Create Toast Copy)
- UI-DEFECT-99 (Overtime Edit 1505 Self-Conflict Blocker)
- UI-DEFECT-100 (Overtime Delete Dead Click)
- UI-DEFECT-101 (Grace Period Forced Mandatory Leave Deduction)
- UI-DEFECT-102 (Overtime Ledger Deactivation Failure / Duplicate Active Policies)
- UI-DEFECT-103 (Overtime Table Rule Labels, Multipliers, & Header Unlocalized in Arabic)
- UI-DEFECT-104 (Overtime Buffer Duration Missing Inline Validation)
"""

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
    if did.startswith("CRIT-") or did.startswith("CRITICAL-"):
        parts = did.split("-")
        return (1, int(parts[-1]))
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
      <td>DOM crash on company switch; silent form failure on 0 locations; silent failure when company default is missing; frontend fails to serialize 'totalWorkDurationInMinutes' &amp; 'workDurationInMinutes' in Flexible 'Per week' mode (`UI-36`); Edit Holiday modal completely omits English Holiday Name text input field next to sun icon, breaking holiday API contract and blocking Edit flow testing against Figma V2 (`UI-60`); unable to add holidays for future years: datepicker disables all months in 2027+ and '+ Add Holiday' button is missing on future year landing page (`UI-63`); <strong>CRITICAL TESTING BLOCKER: Inability to add holidays to customized location calendar ('Submit' button unresponsive / dead click, failing to dispatch PATCH request or display validation feedback, blocking QA location testing) (`UI-71`)</strong>; <strong>CRITICAL FUNCTIONAL BUG: Total Duration calculation engine failure in Break Policy ('Total Duration' stays stuck at '0 Mins' despite configured break duration) (`UI-79`)</strong>; <strong>CRITICAL ARCHITECTURAL / API BLOCKER: Backend policy mutation fails to deactivate previous ledger record ('isActive' remains true on edit), creating duplicate active policies in GET queries and triggering HTTP failure on policy deletion/removal (`UI-85`)</strong>; <strong>CRITICAL TESTING BLOCKER: 'Delete' confirmation button in Delete Policy modal is completely unresponsive (dead click), failing to dispatch API call and permanently blocking policy deletion (`UI-87`)</strong>; <strong>CRITICAL TESTING BLOCKER: Grace Period policy edit flow fails with error 'Cit.Attendance:1505' ('Another policy already has exactly the same settings'), erroneously matching existing active record and blocking policy modifications (`UI-96`)</strong>; <strong>CRITICAL TESTING BLOCKER: 'Delete' action in Grace Period Policy row / modal is completely non-functional — frontend fails to dispatch DELETE API call, permanently blocking policy deletion (`UI-97`)</strong>; <strong>CRITICAL TESTING BLOCKER: Overtime Policy Edit flow fails with error 'Cit.Attendance:1505' ('Another policy already has exactly the same settings'), failing to exclude current ID and permanently blocking modifications (`UI-99`)</strong>; <strong>CRITICAL TESTING BLOCKER: 'Delete' action in Overtime Policy row / confirmation modal is completely non-functional (dead click, 0 API requests dispatched), permanently blocking policy deletion (`UI-100`)</strong>; <strong>CRITICAL ARCHITECTURAL / API BLOCKER: Overtime Policy backend ledger fails to deactivate previous record on edit ('isActive' remains true), creating multiple active duplicate policies in table and ledger queries (`UI-102`)</strong></td>
      <td><code>CRIT-DEFECT-01..03</code>, <code>UI-DEFECT-36</code>, <code>UI-DEFECT-60</code>, <code>UI-DEFECT-63</code>, <code>UI-DEFECT-71</code>, <code>UI-DEFECT-79</code>, <code>UI-DEFECT-85</code>, <code>UI-DEFECT-87</code>, <code>UI-DEFECT-96..97</code>, <code>UI-DEFECT-99..100</code>, <code>UI-DEFECT-102</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Yellow</ac:parameter><ac:parameter ac:name="title">P2 - HIGH</ac:parameter></ac:structured-macro></td>
      <td><strong>{high_count}</strong></td>
      <td>Visual alignment; RTL layout direction; calculation mismatches; toast copy discrepancies; missing Arabic localization; datepicker past dates/months not disabled (`UI-64`); missing 'Copy Previous Year' workflow (`UI-65`); missing disabled action tooltip (`UI-66`); missing 'Remove Holiday' confirmation dialog &amp; feedback toast (`UI-67`); <strong>Overtime Policy comprehensive form discrepancies: free text multipliers, missing Arabic placeholder 'الإسكان', split radio labels, and title casing mismatch (`UI-72`)</strong>; <strong>Grace Period Policy: Deviation threshold controls implemented as dropdowns instead of numeric text inputs with 'Mins' suffix (`UI-73`)</strong>; <strong>Break Policy: Breaks section container card border and horizontal divider line omitted from live UI (`UI-74`)</strong>; <strong>Global Policy Modals (Overtime, Grace Period, Break) silent validation failure on unconfigured sub-rules and zero inline field error highlighting on Policy Name (`UI-75`)</strong>; <strong>Create Break Policy drawer &amp; validation toast completely unlocalized in Arabic mode (`UI-77`)</strong>; <strong>Create Break Policy: Break Type ('Paid') and Duration ('30 Mins') dropdowns prematurely pre-selected by default instead of unselected placeholder state ('Select ∨') (`UI-78`)</strong>; <strong>Break Policy: Duration control restricted to rigid 15-minute dropdown instead of flexible numeric input with unit badge ('mins') (`UI-80`)</strong>; <strong>Break Policy List Table: 'Break Rules' badges rendered in Purple/Violet (#7F56D9) instead of approved Figma V2 Primary Blue (#175CD3) for Paid breaks, with cramped padding and lack of semantic dual-tone distinction (`UI-82`)</strong>; <strong>Break Policy Landing Page Table: Card header title ('Break Policy List'), column headers ('Break Rules', 'Total Durations'), CTA button ('Create Policy'), and duration units ('Mins 45', '15 Mins') completely unlocalized in Arabic RTL mode (`UI-83`)</strong>; <strong>Delete Policy confirmation modal: 'Delete' CTA button styled in orange (#FA6400) instead of Figma Destructive Red (#D92D20), punctuation space before '?', generic title, and complete omission of Arabic localization and RTL mirroring (`UI-86`)</strong>; <strong>Grace Period Policy: Complete omission of '+ Add Leave' multi-tier deduction workflow &amp; container card border styling (`UI-88`)</strong>; <strong>Grace Period Policy: Deviation Frequency Period dropdown prematurely pre-selected with 'Weekly' by default instead of unselected placeholder state ('Select ∨') (`UI-89`)</strong>; <strong>Grace Period Policy: 'Deduct' days input pre-populated with active value '0' instead of placeholder, failing to clear on focus and causing appended leading-zero strings (e.g. '03.5') (`UI-91`)</strong>; <strong>Grace Period Policy: Landing page table headers, column headers ('Late Check-in allowed', 'Early Check-out allowed', 'Deviations applicable', 'Deduct days - leave balance from'), units, and all action toaster messages (Create, Edit, Delete) completely unlocalized in Arabic RTL mode (`UI-94`)</strong>; <strong>Attendance Policy Edit Flow: Grace Period policy Arabic name ('name.ar') fails to pre-populate in form input field despite being present in API payload, risking silent data loss on save (`UI-95`)</strong>; <strong>Grace Period Policy: Forced mandatory Leave Type deduction when user does not wish to deduct leave (missing 'Not Applicable' option in dropdown &amp; inflexible HR workflow) (`UI-101`)</strong>; <strong>Overtime Policy: Table rule labels ('All Extra Time'), multiplier badges ('Working day: 1.5x'), card header, and toasts completely unlocalized in Arabic RTL mode (`UI-103`)</strong>; <strong>Overtime Policy: Buffer time checkbox triggers error toast with zero inline field highlighting &amp; missing inline error feedback (`UI-104`)</strong>; mislabeled CTA; missing inline policies; RTL failure</td>
      <td><code>UI-DEFECT-06..07</code>, <code>UI-DEFECT-10..35</code>, <code>UI-DEFECT-37..49</code>, <code>UI-DEFECT-54..55</code>, <code>UI-DEFECT-57</code>, <code>UI-DEFECT-62</code>, <code>UI-DEFECT-64..67</code>, <code>UI-DEFECT-72..75</code>, <code>UI-DEFECT-77..78</code>, <code>UI-DEFECT-80</code>, <code>UI-DEFECT-82..83</code>, <code>UI-DEFECT-86</code>, <code>UI-DEFECT-88..89</code>, <code>UI-DEFECT-91</code>, <code>UI-DEFECT-94..95</code>, <code>UI-DEFECT-101</code>, <code>UI-DEFECT-103..104</code>, <code>V2-DEFECT-01..02</code>, <code>V2-DEFECT-05</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td><strong>{med_count}</strong></td>
      <td>Missing inline length validation (`UI-08`); misleading past year copy (`UI-50`); premature remove row icon on single Row 1 (`UI-51`); modal headers &amp; dropdown placeholders (`UI-52`, `UI-53`); toast message copy mismatches (`UI-56`, `UI-61`); extraneous dialog 'X' close icon (`UI-58`); add holiday button styling fill vs link (`UI-59`); location filter dropdown mislabeled 'All Locations' vs 'Location' (`UI-68`); 'Inherited from Company' tag boxy 4px radius vs Figma rounded 9999px pill (`UI-69`); 'Customise Location Holidays' dialog formatting &amp; spelling clash (`UI-70`); <strong>Policy List table card header primary action button mislabeled 'Create' instead of 'Create Policy' across Overtime, Grace Period, and Break tabs &amp; Figma tab header capitalization inconsistencies (`UI-76`)</strong>; <strong>Attendance Policy creation toast notification copy, dynamic policy name interpolation, and icon mismatch vs approved Figma V2 design (`UI-81`)</strong>; <strong>Attendance Policy Edit Flow: Toast notification copy erroneously displays 'Break policy created' instead of 'Break Edited Successfully', fails dynamic policy name interpolation, and renders alert icon (`UI-84`)</strong>; <strong>Grace Period Policy: Policy Name input placeholders inconsistent vs Figma V2 (Arabic input missing placeholder 'الإسكان' &amp; English placeholder discrepancy) (`UI-90`)</strong>; <strong>Attendance Policy: Grace Period creation toast notification copy ('Success' vs 'Grace period Created Successfully'), dynamic policy name interpolation, &amp; leading icon mismatch vs Figma V2 (`UI-92`)</strong>; <strong>Attendance Policy Edit Flow: Grace Period toast notification erroneously displays 'Grace period policy created' instead of 'Grace period Edited Successfully', fails dynamic policy name interpolation, &amp; renders alert icon (`UI-93`)</strong>; <strong>Overtime Policy: Creation toast notification copy ('Success' vs 'Overtime Created Successfully'), dynamic name interpolation, &amp; leading icon mismatch vs Figma V2 (`UI-98`)</strong></td>
      <td><code>UI-DEFECT-08</code>, <code>UI-DEFECT-50..53</code>, <code>UI-DEFECT-56</code>, <code>UI-DEFECT-58..59</code>, <code>UI-DEFECT-61</code>, <code>UI-DEFECT-68..70</code>, <code>UI-DEFECT-76</code>, <code>UI-DEFECT-81</code>, <code>UI-DEFECT-84</code>, <code>UI-DEFECT-90</code>, <code>UI-DEFECT-92..93</code>, <code>UI-DEFECT-98</code></td>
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

    matrix_html = f"""<h2>2. Master Defect Matrix (Sorted in Ascending Order: CRIT-01..03, UI-06..104, V2-01..05)</h2>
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

        act_items = "\n".join([f"<li>{item.strip()}</li>" for item in d["actual_result"].split("\n") if item.strip()])
        exp_items = "\n".join([f"<li>{item.strip()}</li>" for item in d["expected_result"].split("\n") if item.strip()])

        card = f"""<h3>{d["id"]}: {d["title"]}</h3>
<table>
  <tr><td><strong>Module</strong></td><td>{d["module"]}</td></tr>
  <tr><td><strong>Severity</strong></td><td>{sev_macro}</td></tr>
  <tr><td><strong>Date Logged</strong></td><td>{d["date"]}</td></tr>
  <tr><td><strong>Description</strong></td><td>{d["desc"]}</td></tr>
  <tr><td><strong>Actual Result</strong></td><td><ul>{act_items}</ul></td></tr>
  <tr><td><strong>Expected Result</strong></td><td><ul>{exp_items}</ul></td></tr>
</table>
{act_img_part}
{extra_act}
{exp_img_part}
{extra_exp}
<hr />"""
        details_parts.append(card)

    return summary_html + matrix_html + "\n".join(details_parts)

def build_markdown_report():
    md_header = f"""# Attendance 2: UI Defects Report

**Document Version:** `v42.0 (25-Nov-2026)`  
**Target Environment:** `https://sp.dev.zoolwork.com` (Company: `Attendance 12` / Tenant: `Attendance`)  
**Design Reference:** Figma `V2_Scheduler & Policy` (Node `500-53768` & `3702-97230`) and `1 Holidays Creation (Company)` (Node `9135-104238`)  
**Confluence Page ID:** `1572143107` (Space: `Testing`)  
**Total Active Defects:** **{len(ASCENDING_DEFECTS)} Issues**  

---

## 1. Executive Summary & Defect Metrics

| Defect Severity | Count | Primary Impact Areas | Defect IDs (Ascending) |
| :--- | :--- | :--- | :--- |
| **P1 - CRITICAL** | **{crit_count}** | Crash on switch, silent location failure, missing default schedule failure, flexible serialization blocker (`UI-36`), Edit Holiday English name missing (`UI-60`), 2027+ datepicker lockout (`UI-63`), location calendar submit dead click (`UI-71`), break duration calculation engine failure (`UI-79`), ledger deactivation failure on edit (`UI-85`), break delete dead click (`UI-87`), grace period edit 1505 blocker (`UI-96`), grace period delete dead click (`UI-97`), overtime edit 1505 blocker (`UI-99`), overtime delete dead click (`UI-100`), overtime ledger duplicate active failure (`UI-102`) | `CRIT-01..03`, `UI-36`, `UI-60`, `UI-63`, `UI-71`, `UI-79`, `UI-85`, `UI-87`, `UI-96..97`, `UI-99..100`, `UI-102` |
| **P2 - HIGH** | **{high_count}** | Layout direction, visual alignment, calculation mismatches, toast copy discrepancies, missing Arabic localization, datepicker past dates (`UI-64`), missing copy previous year (`UI-65`), missing tooltip (`UI-66`), missing remove holiday dialog (`UI-67`), overtime form discrepancies (`UI-72`), grace period dropdown vs numeric input (`UI-73`), break section border/divider omitted (`UI-74`), silent validation on unconfigured sub-rules (`UI-75`), break drawer & validation unlocalized (`UI-77`), break type/duration premature defaults (`UI-78`), break duration 15-min dropdown restriction (`UI-80`), break rule badge color mismatch (`UI-82`), break landing page unlocalized in Arabic (`UI-83`), delete modal orange button styling (`UI-86`), grace period missing '+ Add Leave' tier (`UI-88`), grace period weekly default (`UI-89`), grace period deduct 0 prepopulation (`UI-91`), grace period unlocalized in Arabic (`UI-94`), grace period edit arabic name not prepopulated (`UI-95`), grace period forced mandatory leave deduction (`UI-101`), overtime unlocalized in Arabic (`UI-103`), overtime buffer missing inline validation (`UI-104`), mislabeled CTA, missing inline policies | `UI-06..07`, `UI-10..35`, `UI-37..49`, `UI-54..55`, `UI-57`, `UI-62`, `UI-64..67`, `UI-72..75`, `UI-77..78`, `UI-80`, `UI-82..83`, `UI-86`, `UI-88..89`, `UI-91`, `UI-94..95`, `UI-101`, `UI-103..104`, `V2-01..02`, `V2-05` |
| **P3 - MEDIUM** | **{med_count}** | Inline validation, copy mismatches, dialog formatting, policy card header button mislabeled 'Create' (`UI-76`), creation toast copy mismatch (`UI-81`), edit toast copy mismatch (`UI-84`), grace period placeholders (`UI-90`), grace period create toast copy (`UI-92`), grace period edit toast copy (`UI-93`), overtime create toast copy (`UI-98`) | `UI-08`, `UI-50..53`, `UI-56`, `UI-58..59`, `UI-61`, `UI-68..70`, `UI-76`, `UI-81`, `UI-84`, `UI-90`, `UI-92..93`, `UI-98` |
| **Total Active** | **{len(ASCENDING_DEFECTS)}** | **Full lifecycle UI testing across Attendance Policy (Overtime, Grace Period, Break), Localization, and Holiday Management** | **All {len(ASCENDING_DEFECTS)} Active Defects** |

---

## 2. Master Defect Matrix (Sorted Ascending)

| Defect ID | Severity | Module | Title & Description | Actual Result (Live Portal) | Expected Result (Figma V2 Spec) |
| :--- | :--- | :--- | :--- | :--- | :--- |
"""
    matrix_rows = []
    for d in ASCENDING_DEFECTS:
        act = d["actual_result"].replace("\n", "<br>")
        exp = d["expected_result"].replace("\n", "<br>")
        matrix_rows.append(f'| **{d["id"]}** | `{d["sev"]}` | {d["module"]} | **{d["title"]}**<br>{d["desc"]} | {act} | {exp} |')

    matrix_section = "\n".join(matrix_rows) + "\n\n---\n\n## 3. Granular Defect Breakdown & Evidence Cards\n\n"

    details_parts = []
    for d in ASCENDING_DEFECTS:
        act_items = "\n".join([f"- {item.strip()}" for item in d["actual_result"].split("\n") if item.strip()])
        exp_items = "\n".join([f"- {item.strip()}" for item in d["expected_result"].split("\n") if item.strip()])
        
        act_img_md = f"![{d.get('act_label', '')}](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d['act_img']})" if d.get("act_img") else "*No actual screenshot required*"
        extra_act_md = f"\n\n![Additional Actual Evidence](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d['extra_act_img']})" if d.get("extra_act_img") else ""
        exp_img_md = f"![{d.get('exp_label', '')}](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d['exp_img']})" if d.get("exp_img") else "*No expected screenshot required*"
        extra_exp_md = f"\n\n![Additional Expected Specification](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{d['extra_exp_label']})" if d.get("extra_exp_label") else ""

        card = f"""### {d["id"]}: {d["title"]}

- **Module:** {d["module"]}
- **Severity:** `{d["sev"]}`
- **Date Logged:** {d["date"]}
- **Description:** {d["desc"]}

#### Actual Result (Live Portal)
{act_items}

**Actual Evidence Screenshot:**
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
    print(f"[MARKDOWN SUCCESS] Saved v42.0 to {MD_PATH}")

    # 2. Build and save Confluence storage HTML
    storage_content = build_confluence_storage()
    storage_path = "scratch/confluence_v91_storage.html"
    with open(storage_path, "w", encoding="utf-8") as f:
        f.write(storage_content)
    print(f"[STORAGE SAVED] Confluence v91 XHTML saved to {storage_path}")

    # 3. Update Confluence to Version 91
    print(f"\n--- Updating Confluence Page {PAGE_ID} to Version 91 ---")
    client = ConfluenceClient()
    res = client.update_page(
        PAGE_ID,
        "Attendance 2: UI Defects Report",
        storage_content,
        "Update v91 (v42.0): Added UI-DEFECT-102 (P1: Overtime ledger deactivation failure / duplicate active policies), UI-DEFECT-103 (P2: Overtime unlocalized Arabic RTL mode), UI-DEFECT-104 (P2: Overtime buffer duration missing inline validation). Total 104 defects sorted ascending."
    )
    new_ver = res.get("version", {}).get("number", "Unknown")
    print(f"[CONFLUENCE SUCCESS] Updated to Version {new_ver}!")
