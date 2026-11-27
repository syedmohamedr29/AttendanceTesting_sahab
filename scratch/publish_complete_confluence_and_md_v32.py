# -*- coding: utf-8 -*-
import sys
import os
import re
import requests

sys.path.append("d:/Code/Attendance Testing/scratch")
from collect_all_defects import defect_html, defect_md
from confluence_client import ConfluenceClient

PAGE_ID = "1572143107"
SPACE_KEY = "Testing"
MD_PATH = "D:/Code/Attendance Testing/UI Defects/Attendance_UI_Defects_Report.md"

DEFECT_ORDER = [
    "UI-DEFECT-28", "UI-DEFECT-27", "UI-DEFECT-26", "UI-DEFECT-25", "UI-DEFECT-24",
    "UI-DEFECT-23", "UI-DEFECT-22", "UI-DEFECT-21", "UI-DEFECT-20", "UI-DEFECT-19",
    "UI-DEFECT-18", "UI-DEFECT-17", "UI-DEFECT-16", "UI-DEFECT-15", "UI-DEFECT-14",
    "UI-DEFECT-13", "UI-DEFECT-12", "UI-DEFECT-11", "UI-DEFECT-10",
    "CRIT-DEFECT-01", "CRIT-DEFECT-02", "CRIT-DEFECT-03",
    "UI-DEFECT-06", "UI-DEFECT-07", "UI-DEFECT-08",
    "V2-DEFECT-01", "V2-DEFECT-02", "V2-DEFECT-05"
]

DEFECT_META = {
    "UI-DEFECT-28": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "COMPANY CALENDAR",
        "summ": "Calendar landing 5-week schedule matrix displays unstyled pure white table header row missing Figma V2 #F8FAFC neutral fill, missing top and bottom divider lines, flat borderless Off cells, and redundant subtitle",
        "act_img": "annotated_actual_landing_calendar_color_inconsistency.png",
        "exp_img": "annotated_expected_landing_calendar_figma.png",
        "act_title": "Actual Landing Colors", "exp_title": "Expected Figma V2 Landing"
    },
    "UI-DEFECT-27": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "COMPANY WS & TEMPLATES",
        "summ": "Toast notification displays generic title 'Success' and informal body 'Schedule created!' instead of Figma V2 specification 'Shift created successfully' and 'Shift has been created successfully'",
        "act_img": "annotated_actual_toast_message_inconsistency.png",
        "exp_img": "annotated_expected_toast_message_figma.png",
        "act_title": "Actual Toast Inconsistency", "exp_title": "Expected Figma V2 Toast"
    },
    "UI-DEFECT-26": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "API / UI INTEGRATION",
        "summ": "Frontend injects extraneous 'tenantName' object into request body; serializes 'dayEnum' as string abbreviation (\"Mon\") instead of integer (1..7); and serializes 'recurrenceOfMonth' as string array ([\"First\"..\"Fifth\"]) instead of integer array ([1..5])",
        "act_img": "annotated_actual_payload_serialization_defects.png",
        "exp_img": "annotated_actual_payload_enums_zoomed.png",
        "act_title": "Actual Payload Defects", "exp_title": "Zoomed Enums Proof"
    },
    "UI-DEFECT-25": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "GLOBAL & ALL MODULES",
        "summ": "Viewports < 992px trigger flex-direction: column dropping Summary Card below fold; navigation sidebar vanishes without a mobile hamburger menu; and input rows compress without wrapping",
        "act_img": "annotated_actual_responsiveness_layout_collapse.png",
        "exp_img": "",
        "act_title": "Actual Responsiveness Failure", "exp_title": "Responsive fluid layout with sticky mobile summary bar & collapsible drawer menu"
    },
    "UI-DEFECT-24": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "SUMMARY CARD & WORK SCHEDULE",
        "summ": "When alternating recurrence is configured (e.g. '2nd & 4th only'), the Summary Card omits the 'Alternating' row and the Work Schedule card omits the informational notification banner card",
        "act_img": "annotated_actual_missing_alternating_and_banner.png",
        "exp_img": "annotated_expected_alternating_summary_and_banner.png",
        "act_title": "Actual Missing Alternating & Banner", "exp_title": "Expected Alternating Summary & Banner"
    },
    "UI-DEFECT-23": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "WORK SCHEDULE · FIXED",
        "summ": "In the live UI, a redundant bottom footer bar is rendered inside the Work Schedule card; in Figma V2, there is zero footer inside the card and all metrics are consolidated in the Summary Card",
        "act_img": "annotated_actual_redundant_work_schedule_footer.png",
        "exp_img": "annotated_expected_clean_work_schedule_card_figma.png",
        "act_title": "Actual Redundant Footer", "exp_title": "Expected Clean Card Bottom"
    },
    "UI-DEFECT-22": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "WORK SCHEDULE · FIXED",
        "summ": "Section header renders unimplemented 'Preview' button which is not in Figma V2 and must be completely hidden",
        "act_img": "annotated_actual_unimplemented_preview_button.png",
        "exp_img": "annotated_expected_hidden_preview_button.png",
        "act_title": "Actual Unimplemented Preview Button", "exp_title": "Expected Hidden Preview Button"
    },
    "UI-DEFECT-21": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "WORK SCHEDULE · FIXED",
        "summ": "Footer metrics collapse into 4 lines with number '56' clipped, 'Day off:' label wraps, and list ends with trailing comma ',' instead of dot '.'",
        "act_img": "annotated_actual_footer_alignment_and_comma_bug.png",
        "exp_img": "annotated_expected_footer_clean_layout.png",
        "act_title": "Actual Footer Collapse", "exp_title": "Expected Clean Footer Layout"
    },
    "UI-DEFECT-20": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "WORK SCHEDULE · FIXED",
        "summ": "Day toggle switches flicker on/off due to missing trackBy; 'Copy first day to all working days' fails to copy end time (06:00 PM), leaving subsequent days at 05:00 PM",
        "act_img": "annotated_actual_copy_first_day_and_toggle_flicker.png",
        "exp_img": "annotated_expected_copy_first_day_and_static_toggle.png",
        "act_title": "Actual Toggle Flicker & Copy Bug", "exp_title": "Expected Static Toggle & Full Time Copy"
    },
    "UI-DEFECT-19": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "WORK SCHEDULE · FIXED",
        "summ": "When 0 days off are configured, footer renders 'Day off: ' followed by empty whitespace without hyphen '-', conflicting with Summary Card which shows 'Days Off: -'",
        "act_img": "annotated_actual_day_off_missing_hyphen.png",
        "exp_img": "annotated_expected_day_off_hyphen.png",
        "act_title": "Actual Missing Hyphen", "exp_title": "Expected Hyphen Placeholder"
    },
    "UI-DEFECT-18": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "WORK SCHEDULE · FIXED",
        "summ": "Manual time change from 10:00 AM to 05:00 PM fails to recalculate, displaying 1h 00m duration instead of 7h 00m, corrupting row and Total Duration",
        "act_img": "annotated_actual_time_calculation_bug.png",
        "exp_img": "annotated_expected_time_calculation.png",
        "act_title": "Actual Time Calculation Bug", "exp_title": "Expected Time Calculation"
    },
    "UI-DEFECT-17": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "WORK SCHEDULE · FIXED",
        "summ": "Work Schedule (Fixed) card exhibits 6 major mismatches: extraneous Preview button; recurrence dropdown missing calendar icon; time pickers defaulting to 12:00 AM instead of placeholder; duration showing 0h 00m instead of dash; redundant footer bar; and Western weekend defaults",
        "act_img": "annotated_actual_work_schedule_fixed.png",
        "exp_img": "annotated_expected_work_schedule_fixed.png",
        "act_title": "Actual Work Schedule Fixed", "exp_title": "Expected Work Schedule Fixed"
    },
    "UI-DEFECT-16": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "SHIFT TYPE SELECTION",
        "summ": "Shift Type cards display incorrect icons (history clock, sync arrows, shuffle icon) and legacy copy instead of Figma V2 clean clock, sun burst, angle brackets < >, and modern microcopy",
        "act_img": "annotated_actual_shift_type_icons.png",
        "exp_img": "annotated_expected_shift_type_icons.png",
        "act_title": "Actual Shift Type Icons", "exp_title": "Expected Shift Type Icons"
    },
    "UI-DEFECT-15": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "SHIFT TEMPLATE FORM",
        "summ": "Primary form headers display verbose labels \"Work Template Name\" and \"Work Template Code\" instead of clean Figma V2 specifications \"Name\" and \"Code\"",
        "act_img": "annotated_actual_form_field_labels.png",
        "exp_img": "annotated_expected_form_field_labels.png",
        "act_title": "Actual Form Labels", "exp_title": "Expected Form Labels"
    },
    "UI-DEFECT-14": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "WORK SCHEDULE (FIXED)",
        "summ": "Work schedule days order starts on Monday instead of Sunday for GCC work week",
        "act_img": "annotated_actual_work_schedule_day_order.png",
        "exp_img": "annotated_expected_work_schedule_day_order.png",
        "act_title": "Actual Days Order", "exp_title": "Expected Days Order"
    },
    "UI-DEFECT-13": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "SHIFT TEMPLATE FORM",
        "summ": "Excessive vertical empty whitespace (~48px) separating Section 1 (Name/Code row) from Section 2 (Shift Type)",
        "act_img": "annotated_actual_section_vertical_gap.png",
        "exp_img": "annotated_expected_section_vertical_gap.png",
        "act_title": "Actual Gap", "exp_title": "Expected Gap"
    },
    "UI-DEFECT-12": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "SUMMARY CARD",
        "summ": "Summary card trapped in 2-column grid row 1 above full-width work schedule, cramped ~180px width, uppercase label casing, and missing sticky scroll",
        "act_img": "annotated_actual_summary_card_mismatch.png",
        "exp_img": "annotated_expected_summary_card_figma.png",
        "act_title": "Actual Summary Card", "exp_title": "Expected Summary Card"
    },
    "UI-DEFECT-11": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "GLOBAL LAYOUT",
        "summ": "Rigid max-w-7xl creates >200px lateral whitespace when navigation collapses or on large monitors",
        "act_img": "annotated_actual_left_right_padding.png",
        "exp_img": "annotated_expected_left_right_padding.png",
        "act_title": "Actual Lateral Gutters", "exp_title": "Expected Lateral Gutters"
    },
    "UI-DEFECT-10": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "LOCALIZATION",
        "summ": "Arabic toggle rendered as detached input hack leaving excessive whitespace",
        "act_img": "annotated_actual_arabic_name_spacing.png",
        "exp_img": "annotated_expected_arabic_name_spacing.png",
        "act_title": "Actual Arabic Input", "exp_title": "Expected Arabic Input"
    },
    "CRIT-DEFECT-01": {
        "sev": "P1 - CRITICAL", "color": "Red", "mod": "GLOBAL / MULTI-COMPANY",
        "summ": "Switching to company 'Attendance 12' triggers unhandled HTML 404 response in Angular client, destroying DOM and causing total white screen crash",
        "act_img": "annotated_actual_company_switch_crash.png",
        "exp_img": "",
        "act_title": "Actual Crash Composite", "exp_title": "Seamless switch in app state without DOM unmount"
    },
    "CRIT-DEFECT-02": {
        "sev": "P1 - CRITICAL", "color": "Red", "mod": "SHIFT TEMPLATE FORM",
        "summ": "When company has 0 locations, Shift Template form renders empty Location dropdown and silently fails without toast",
        "act_img": "att12_fixed_ready.png",
        "exp_img": "",
        "act_title": "Actual Screen", "exp_title": "Form should require location or auto-create default location"
    },
    "CRIT-DEFECT-03": {
        "sev": "P1 - CRITICAL", "color": "Red", "mod": "SHIFT TEMPLATE FORM",
        "summ": "Attempting to create template before Company Default WS is initialized causes backend 400 Cit.Attendance:1205; UI completely swallows error",
        "act_img": "att12_fixed_ready.png",
        "exp_img": "",
        "act_title": "Actual Screen", "exp_title": "Clear user-facing banner guiding user to create Company Default first"
    },
    "UI-DEFECT-06": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "COMPANY CALENDAR",
        "summ": "Empty state displays 'Add a shift for the company' with button 'Add Shift' instead of Figma 'Create a work schedule for the company' with button 'Create'",
        "act_img": "annotated_actual_empty_calendar_copy.png",
        "exp_img": "annotated_expected_empty_calendar_copy.png",
        "act_title": "Actual Copy Mismatch", "exp_title": "Expected Figma V2 Copy"
    },
    "UI-DEFECT-07": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "SPLIT SHIFT FORM",
        "summ": "In Split Shift mode, primary CTA button 'Add Shift' remains permanently disabled despite valid inputs",
        "act_img": "annotated_actual_split_disabled_submit.png",
        "exp_img": "",
        "act_title": "Actual Disabled CTA", "exp_title": "Enable 'Add Shift' upon valid input"
    },
    "UI-DEFECT-08": {
        "sev": "P3 - MEDIUM", "color": "Blue", "mod": "SHIFT TEMPLATE FORM",
        "summ": "Short Code input displays helper text 'Exactly 7 letters or numbers' but typing < 7 characters triggers zero immediate inline validation upon blur",
        "act_img": "att12_fixed_ready.png",
        "exp_img": "",
        "act_title": "Actual Screen", "exp_title": "Immediate inline validation error on blur"
    },
    "V2-DEFECT-01": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "SHIFT TEMPLATES TAB",
        "summ": "CTA button mislabeled 'Create Work Plan' instead of 'Create Shift Template'",
        "act_img": "annotated_actual_mislabeled_button.png",
        "exp_img": "annotated_expected_figma_action.png",
        "act_title": "Actual Screen", "exp_title": "Expected Figma V2 Action"
    },
    "V2-DEFECT-02": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "WORK PLAN CREATION",
        "summ": "Work Plan creation missing inline policy selectors (Grace Period, OT, Break deduction)",
        "act_img": "annotated_actual_missing_policy_linkage.png",
        "exp_img": "annotated_expected_policy_linkage.png",
        "act_title": "Actual Screen", "exp_title": "Expected Figma Linkage"
    },
    "V2-DEFECT-05": {
        "sev": "P2 - HIGH", "color": "Yellow", "mod": "GLOBAL LOCALIZATION",
        "summ": "Global Arabic RTL layout direction failure (retains html dir=\"ltr\")",
        "act_img": "annotated_actual_arabic_ltr_sidebar.png",
        "exp_img": "",
        "act_title": "Actual LTR Screen", "exp_title": "Full RTL orientation with sidebar on right"
    }
}

# Helper to produce ac:image XHTML
def img_macro(filename, width="750"):
    if not filename:
        return ""
    return f'<ac:image ac:width="{width}"><ri:attachment ri:filename="{filename}" /></ac:image>'

# Missing HTML generators for CRIT-DEFECT-03 and UI-DEFECT-08
custom_html = {
    "CRIT-DEFECT-03": """<h3>CRIT-DEFECT-03: Silent Failure &amp; Swallowed Error when Company Default Schedule is Missing</h3>
<p><strong>Module:</strong> <code>SHIFT TEMPLATE FORM</code><br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Red</ac:parameter><ac:parameter ac:name="title">P1 - CRITICAL</ac:parameter></ac:structured-macro></p>
<p>When creating a Shift Template on a fresh company before the Company Default Work Schedule is initialized, the backend returns HTTP 400 <code>Cit.Attendance:1205</code>. The Angular frontend completely swallows this error: zero toast alert, zero banner guidance, leaving the user unaware of what failed.</p>
<p><strong>Actual Screen (Silent Failure):</strong></p>
""" + img_macro("att12_fixed_ready.png"),

    "UI-DEFECT-08": """<h3>UI-DEFECT-08: Missing Immediate Inline Length Validation on Template Code</h3>
<p><strong>Module:</strong> <code>SHIFT TEMPLATE FORM</code><br />
<strong>Severity:</strong> <ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></p>
<p>The Short Code input displays helper text <em>'Exactly 7 letters or numbers'</em>, but typing 1 to 6 characters triggers zero immediate inline validation error upon blur. The error only surfaces after full form submission fails from the backend.</p>
<p><strong>Actual Screen:</strong></p>
""" + img_macro("att12_fixed_ready.png")
}

def clean_html_section(sec_html):
    # replace {img_tag("...")} with actual ac:image macro
    def rep(m):
        fn = m.group(1)
        return img_macro(fn, "750")
    cleaned = re.sub(r'\{img_tag\("([^"]+)"\)\}', rep, sec_html)
    # clean trailing hr
    cleaned = re.sub(r'<hr\s*/?>\s*$', '', cleaned).strip()
    return cleaned

def build_confluence_storage():
    # 1. Executive Summary
    summary_html = """<h2>1. Executive Summary &amp; Defect Metric Overview</h2>
<p>Deep UI functional testing, exploratory testing, and pixel-level design audits were conducted against the live portal <code>https://sp.dev.zoolwork.com</code> on the fresh, unpopulated company <strong>Attendance 12</strong> (<code>3a24e5e5-e1b4-35ae-2fed-fad9fbf37ebc</code>), strictly evaluated against the new Figma specification <strong><code>V2_Scheduler &amp; Policy</code> (Node 3702-97230)</strong>.</p>

<h3>Defect Metric Breakdown: Total Active UI Defects = 28 Issues</h3>
<table>
  <thead>
    <tr>
      <th style="background-color: rgb(7,71,166);color: white;">Defect Severity</th>
      <th style="background-color: rgb(7,71,166);color: white;">Count</th>
      <th style="background-color: rgb(7,71,166);color: white;">Primary Impact Areas</th>
      <th style="background-color: rgb(7,71,166);color: white;">Defect IDs</th>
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
      <td>Calendar landing header colors &amp; off-day styling; post-creation toast copy mismatch; frontend payload serialization (tenantName, dayEnum string, recurrence string); global responsiveness breakdown (&lt; 992px); missing alternating summary &amp; banner card; remove work schedule footer; unimplemented preview button; footer layout collapse &amp; trailing comma; toggle switch flicker &amp; copy timing failure; missing day-off hyphen; shift duration calculation failure; work schedule fixed controls/footer; shift type icons &amp; copy; field label mismatch; work schedule day order; section vertical spacing; summary card layout/sticky; empty calendar copy; split shift disabled button; Arabic input spacing; lateral gutters; mislabeled CTA; missing inline policies; RTL failure</td>
      <td><code>UI-DEFECT-06</code>, <code>UI-DEFECT-07</code>, <code>UI-DEFECT-10</code>, <code>UI-DEFECT-11</code>, <code>UI-DEFECT-12</code>, <code>UI-DEFECT-13</code>, <code>UI-DEFECT-14</code>, <code>UI-DEFECT-15</code>, <code>UI-DEFECT-16</code>, <code>UI-DEFECT-17</code>, <code>UI-DEFECT-18</code>, <code>UI-DEFECT-19</code>, <code>UI-DEFECT-20</code>, <code>UI-DEFECT-21</code>, <code>UI-DEFECT-22</code>, <code>UI-DEFECT-23</code>, <code>UI-DEFECT-24</code>, <code>UI-DEFECT-25</code>, <code>UI-DEFECT-26</code>, <code>UI-DEFECT-27</code>, <code>UI-DEFECT-28</code>, <code>V2-DEFECT-01</code>, <code>V2-DEFECT-02</code>, <code>V2-DEFECT-05</code></td>
    </tr>
    <tr>
      <td><ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">Blue</ac:parameter><ac:parameter ac:name="title">P3 - MEDIUM</ac:parameter></ac:structured-macro></td>
      <td><strong>1</strong></td>
      <td>Missing inline length validation on 7-character template code</td>
      <td><code>UI-DEFECT-08</code></td>
    </tr>
    <tr>
      <td><strong>Total Defects</strong></td>
      <td><strong>28</strong></td>
      <td>End-to-end user journeys across Company WS, Shift &amp; Rotation, Localization, Layout, and API Integration</td>
      <td>All Active Tracked Issues</td>
    </tr>
  </tbody>
</table>
<hr />
"""

    # 2. Master Matrix Table (With Thumbnails!)
    matrix_rows = []
    for d_id in DEFECT_ORDER:
        meta = DEFECT_META[d_id]
        sev_macro = f'<ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">{meta["color"]}</ac:parameter><ac:parameter ac:name="title">{meta["sev"]}</ac:parameter></ac:structured-macro>'
        
        # Actual screenshot column with thumbnail
        if meta["act_img"]:
            act_col = f'{img_macro(meta["act_img"], "130")}<br /><small>{meta["act_title"]}</small>'
        else:
            act_col = f'<em>{meta["act_title"]}</em>'
            
        # Expected specification column with thumbnail or text
        if meta["exp_img"]:
            exp_col = f'{img_macro(meta["exp_img"], "130")}<br /><small>{meta["exp_title"]}</small>'
        else:
            exp_col = f'{meta["exp_title"]}'
            
        row = f"""    <tr>
      <td><strong>{d_id}</strong></td>
      <td>{sev_macro}</td>
      <td>{meta["mod"]}</td>
      <td>{meta["summ"]}</td>
      <td>{act_col}</td>
      <td>{exp_col}</td>
    </tr>"""
        matrix_rows.append(row)

    matrix_html = f"""<h2>2. Master Defect Matrix (With Visual Thumbnails)</h2>
<table>
  <thead>
    <tr>
      <th style="background-color: rgb(7,71,166);color: white;">Defect ID</th>
      <th style="background-color: rgb(7,71,166);color: white;">Severity</th>
      <th style="background-color: rgb(7,71,166);color: white;">Target Module</th>
      <th style="background-color: rgb(7,71,166);color: white;">Defect Summary</th>
      <th style="background-color: rgb(7,71,166);color: white;">Actual Screenshot (Thumbnail)</th>
      <th style="background-color: rgb(7,71,166);color: white;">Expected Specification (Figma V2)</th>
    </tr>
  </thead>
  <tbody>
{chr(10).join(matrix_rows)}
  </tbody>
</table>
<hr />
"""

    # 3. Detailed Defect Investigations & Findings (ALL 28 DEFECTS)
    detail_sections = []
    for d_id in DEFECT_ORDER:
        if d_id in custom_html:
            sec_body = custom_html[d_id]
        elif d_id in defect_html:
            sec_body = clean_html_section(defect_html[d_id]["sec"])
        else:
            sec_body = f"<h3>{d_id}: Detailed Investigation</h3><p>Details logged in defect report.</p>"
        detail_sections.append(sec_body)

    details_html = f"""<h2>3. Detailed Defect Investigations &amp; Architectural Findings</h2>
{f"{chr(10)}<hr />{chr(10)}".join(detail_sections)}
<hr />
"""

    # 4. Functional Execution Results
    functional_html = """<h2>4. UI Functional Execution Results on 'Attendance 12'</h2>
<h3>A. Positive Creation Scenarios Summary</h3>
<table>
  <thead>
    <tr>
      <th>Shift Type</th>
      <th>Template Name</th>
      <th>Template Code</th>
      <th>Working Days / Hours</th>
      <th>Submission Result</th>
      <th>Live List Rendering</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Company Default WS</strong></td>
      <td><code>Company Default Shift</code></td>
      <td><code>CMPFX12</code></td>
      <td>Mon - Fri (09:00 - 17:00), 52h/wk</td>
      <td><span style="color:green;font-weight:bold;">PASSED</span></td>
      <td>Rendered under <code>Company Default WT</code></td>
    </tr>
    <tr>
      <td><strong>Fixed Shift Template</strong></td>
      <td><code>Fixed Regular 09-17</code></td>
      <td><code>FIXREG1</code></td>
      <td>Mon - Thu (09:00 - 17:00), 32h/wk</td>
      <td><span style="color:green;font-weight:bold;">PASSED</span></td>
      <td>Rendered under <code>Attendance 12 HQ</code></td>
    </tr>
    <tr>
      <td><strong>Flexible Shift Template</strong></td>
      <td><code>Flexi 8H Template</code></td>
      <td><code>FLX0812</code></td>
      <td>Sun - Thu (8.0h/day), 40h/wk</td>
      <td><span style="color:green;font-weight:bold;">PASSED</span></td>
      <td>Rendered under <code>Attendance 12 HQ</code></td>
    </tr>
    <tr>
      <td><strong>Split Shift Template</strong></td>
      <td><code>Split Morning Evening</code></td>
      <td><code>SPLTM12</code></td>
      <td>Mon (Slot 1: 08-12, Slot 2: 16-20)</td>
      <td><span style="color:red;font-weight:bold;">BLOCKED</span></td>
      <td>Blocked by UI-DEFECT-07 (disabled submit CTA)</td>
    </tr>
  </tbody>
</table>

<h3>B. Live Templates Tab Output on Attendance 12</h3>
<p>Following creation, the live Templates tab (<code>/attendance/ShiftsRotation?view=templates&amp;tab=regular</code>) rendered the complete grouped hierarchy on <code>Attendance 12</code>:</p>
""" + img_macro("annotated_actual_att12_templates_live.png") + """

<h3>C. Pre-Populated Data Verification in Edit Mode</h3>
<p>Opening <code>Fixed Regular 09-17</code> via the card's ellipsis action menu (<code>Edit</code>) navigated to <code>/attendance/ShiftsRotation/templates/edit/d76260f4-cf3d-4b3d-b2a0-991487dd5fbe</code>:</p>
""" + img_macro("annotated_actual_fixed_prepopulated_edit.png") + """
<ul>
  <li><strong>English Name:</strong> Pre-populated as <code>Fixed Regular 09-17</code> (Editable).</li>
  <li><strong>Arabic Name:</strong> Pre-populated as <code>وردية ثابتة 09-17</code> (Editable).</li>
  <li><strong>Template Code:</strong> Pre-populated as <code>FIXREG1</code> and <strong>strictly locked (<code>disabled: true</code>)</strong> enforcing code immutability.</li>
  <li><strong>Schedule Timings:</strong> All 4 working days correctly pre-populated with <code>09:00 AM</code> to <code>05:00 PM</code>.</li>
  <li><strong>Editing &amp; Persistence:</strong> Updating name to <code>Fixed Regular 09-17 Updated</code> and clicking <code>Save Changes</code> returned HTTP 200, displayed toast <em>"Success: Work Template updated successfully"</em>, and updated live list.</li>
</ul>
"""

    return summary_html + matrix_html + details_html + functional_html

def build_markdown_report():
    md_header = """# Attendance 2: UI Defects Report (V2 Scheduler & Policy — Shift Template Testing on Attendance 12)

**Figma Design Reference**: [`V2_Scheduler & Policy` (Node 3702-97230)](https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=3702-97230&t=lRVAdq7CqHuEftnQ-1)  
**Application Under Test**: `https://sp.dev.zoolwork.com`  
**Tenant**: `Attendance` | **Tested Companies**: `Attendance 1` & `Attendance 12` (Fresh Unpopulated Context)  
**Confluence Link**: [https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107](https://zoolworks.atlassian.net/wiki/spaces/Testing/pages/1572143107)  
**Report Document Version**: v6.1 (Full Complete Defect Registry Synced — All 28 Active UI Defects with Verified Evidence)  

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
"""
    matrix_md_rows = []
    for d_id in DEFECT_ORDER:
        meta = DEFECT_META[d_id]
        if meta["act_img"]:
            act_link = f'[{meta["act_title"]}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{meta["act_img"]})'
        else:
            act_link = meta["act_title"]
            
        if meta["exp_img"]:
            exp_link = f'[{meta["exp_title"]}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{meta["exp_img"]})'
        else:
            exp_link = meta["exp_title"]
            
        row = f'| **[{d_id}](#{d_id.lower()})** | `{meta["sev"].capitalize()}` | `{meta["mod"]}` | {meta["summ"]} | {act_link} | {exp_link} |'
        matrix_md_rows.append(row)

    matrix_md = chr(10).join(matrix_md_rows) + "\n\n---\n\n## 3. Detailed Defect Investigations & Evidence\n\n"

    # Assemble Markdown sections
    md_sections = []
    for d_id in DEFECT_ORDER:
        if d_id in defect_md:
            sec = defect_md[d_id]["sec"].strip()
            # Fix lateral gutters and arabic filenames if present
            sec = sec.replace("annotated_actual_lateral_gutters.png", "annotated_actual_left_right_padding.png")
            sec = sec.replace("annotated_expected_lateral_gutters_figma.png", "annotated_expected_left_right_padding.png")
            sec = sec.replace("annotated_actual_arabic_input_gap.png", "annotated_actual_arabic_name_spacing.png")
            sec = sec.replace("annotated_expected_arabic_input_figma.png", "annotated_expected_arabic_name_spacing.png")
            md_sections.append(sec)
        else:
            meta = DEFECT_META[d_id]
            fallback_sec = f"""### {d_id}: {meta["summ"][:50]}
- **Module**: `{meta["mod"]}`
- **Severity**: **{meta["sev"]}**
- **Description**: {meta["summ"]}
- **Actual Screenshot**: [{meta["act_title"]}](file:///D:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/{meta["act_img"]})
"""
            md_sections.append(fallback_sec)

    return md_header + matrix_md + f"\n\n---\n\n".join(md_sections)

def main():
    print("=== Rebuilding and Synchronizing Complete Confluence & Markdown Reports ===")
    
    # 1. Update Markdown Report
    full_md = build_markdown_report()
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(full_md)
    print(f"[SUCCESS] Markdown Report saved to {MD_PATH} (Length: {len(full_md)} chars)")

    # 2. Confluence Update
    client = ConfluenceClient()
    p_res = client.session.get(f"{client.base_url}/rest/api/content/{PAGE_ID}?expand=version")
    curr_ver = p_res.json()["version"]["number"]
    next_ver = curr_ver + 1
    print(f"Current Confluence Page Version: {curr_ver} -> Updating to: {next_ver}")

    confluence_storage = build_confluence_storage()
    print(f"Generated Confluence storage format length: {len(confluence_storage)} chars")

    payload = {
        "id": PAGE_ID,
        "type": "page",
        "title": "Attendance 2: UI Defects Report",
        "space": {"key": SPACE_KEY},
        "version": {
            "number": next_ver,
            "message": f"v6.1 Complete Sync: Embedded visual thumbnails for all 28 defects in Section 2, and restored complete Section 3 investigation details for all 28 defects."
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
        print(f"[SUCCESS] Confluence Page updated to Version {next_ver} successfully!")
    else:
        print(f"[ERROR] Confluence Update Failed: {up_res.status_code} - {up_res.text}")

if __name__ == "__main__":
    main()
