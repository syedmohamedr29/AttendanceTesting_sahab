# -*- coding: utf-8 -*-
import sys
import os
import re
import json

sys.path.append("d:/Code/Attendance Testing/scratch")
from collect_all_defects import defect_html, defect_md
from confluence_client import ConfluenceClient

PAGE_ID = "1572143107"
SPACE_KEY = "Testing"
MD_PATH = "d:/Code/Attendance Testing/UI Defects/Attendance_UI_Defects_Report.md"

# Order of active defects in report
DEFECT_ORDER = [
    "UI-DEFECT-28", "UI-DEFECT-27", "UI-DEFECT-26", "UI-DEFECT-25", "UI-DEFECT-24",
    "UI-DEFECT-23", "UI-DEFECT-22", "UI-DEFECT-21", "UI-DEFECT-20", "UI-DEFECT-19",
    "UI-DEFECT-18", "UI-DEFECT-17", "UI-DEFECT-16", "UI-DEFECT-15", "UI-DEFECT-14",
    "UI-DEFECT-13", "UI-DEFECT-12", "UI-DEFECT-11", "UI-DEFECT-10",
    "CRIT-DEFECT-01", "CRIT-DEFECT-02", "CRIT-DEFECT-03",
    "UI-DEFECT-06", "UI-DEFECT-07", "UI-DEFECT-08",
    "V2-DEFECT-01", "V2-DEFECT-02", "V2-DEFECT-05"
]

# Defect metadata for Master Matrix table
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

print(f"Total defects in DEFECT_META: {len(DEFECT_META)}")
