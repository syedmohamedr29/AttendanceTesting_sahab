# -*- coding: utf-8 -*-
import json
import sys

NEW_DEFECTS = [
    {
        "id": "UI-DEFECT-48",
        "date": "20-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Company Calendar / Holiday List - Add Holidays Modal (i18n & Data Contract)",
        "title": "Missing Arabic Holiday Name ('holidayName.ar') Input Field in Add Holiday Creation Modal",
        "desc": "When adding new company holidays via the Add Holidays modal in the web portal, the modal form provides only a single text field labeled 'Name' (which only serializes the English name). There is no dedicated input field, tab, or bilingual toggle for entering the Arabic holiday name ('holidayName.ar'). Consequently, holiday entries created via UI lack an Arabic name, displaying empty or falling back to raw English text when the portal is switched to Arabic RTL mode. Enterprise multi-locale compliance mandates bilingual support for Saudi/GCC labor portal requirements.",
        "actual_result": "1. Add Holidays modal provides only a single 'Name' field (mapped to English name).\n2. Form lacks any input field or bilingual toggle for Arabic holiday name ('holidayName.ar').\n3. Created holidays appear blank or unlocalized in Arabic portal view.",
        "act_img": "annotated_actual_add_holiday_missing_arabic_name.png",
        "act_label": "Live Add Holidays Modal Lacking Arabic Name ('holidayName.ar') Input Field",
        "expected_result": "1. Form must support bilingual entry for both English and Arabic holiday names per enterprise requirements.\n2. In Arabic locale, an Arabic name field ('اسم العطلة') must be provided, serializing 'holidayName.ar' in the POST payload.\n3. In English locale, either parallel dual inputs ('Name (EN)' & 'Name (AR)') or dynamic locale-aware inputs must be available.",
        "exp_img": "annotated_actual_add_holiday_missing_arabic_name.png",
        "exp_label": "Expected Bilingual Holiday Name Support in Add Holiday Modal"
    },
    {
        "id": "UI-DEFECT-49",
        "date": "20-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Company Calendar / Holiday List - Add Holidays Modal (Form Reactivity & Validation)",
        "title": "Primary 'Submit' Button Remains Enabled on Unfilled / Blank Add Holiday Form",
        "desc": "In the Add Holidays modal, the primary 'Submit' action button remains active, highlighted, and clickable immediately upon opening, even when all row fields (Name, Type, Start Date, End Date) are completely blank. Clicking 'Submit' performs no field-level error highlighting and sends empty/invalid requests. In reactive Angular forms, the submission button must strictly observe '[disabled]=\"form.invalid\"' until all required fields pass validation.",
        "actual_result": "1. 'Submit' button is enabled by default on initial open with completely empty fields.\n2. No reactive form validation prevents the user from clicking Submit on a blank form.\n3. Premature clicks produce silent failures or unhandled server 400 Bad Request responses.",
        "act_img": "annotated_actual_add_holiday_submit_enabled_unfilled.png",
        "act_label": "Live Modal: 'Submit' Button Active & Enabled on Unfilled / Blank Form",
        "expected_result": "1. 'Submit' button must remain disabled ('[disabled]=\"form.invalid\"') until all required fields (Holiday Name, Holiday Type, Start Date, End Date) in all rows are validly filled.\n2. Visual styling must display a muted disabled state (opacity 0.5, cursor: not-allowed).\n3. Re-enable dynamically only when form validation passes.",
        "exp_img": "annotated_actual_add_holiday_submit_enabled_unfilled.png",
        "exp_label": "Expected Disabled Submit Button State Until All Fields Validated"
    },
    {
        "id": "UI-DEFECT-50",
        "date": "20-Nov-2026",
        "sev": "P3 - MEDIUM",
        "color": "Blue",
        "module": "Company Calendar / Holiday List - Past Years View (Empty State UX)",
        "title": "Misleading Empty State Subtext on Historical / Past Years (\"Add holidays for the selected year.\")",
        "desc": "When filtering or viewing historical/past years (e.g. 2025) where no holidays are registered, the empty state displays: \"No holidays added / Add holidays for the selected year.\" However, the system intentionally restricts and hides the \"+ Add Holiday\" button for past years to preserve historical attendance integrity. Directing users to \"Add holidays for the selected year\" when no add action is available creates confusion and user frustration.",
        "actual_result": "1. Past year empty state displays actionable directive: \"Add holidays for the selected year.\"\n2. The '+ Add Holiday' button is not available or disabled for past years, making the prompt contradictory and impossible to fulfill.",
        "act_img": "annotated_actual_past_year_misleading_empty_state_copy.png",
        "act_label": "Live Past Year Empty State with Contradictory Actionable Subtext",
        "expected_result": "1. Empty state copy for historical / past years must be purely descriptive and non-actionable.\n2. Recommended copy: \"No holidays were recorded for this year.\" (or \"No holidays added for the selected year.\") without any directive instructing the user to add holidays.",
        "exp_img": "annotated_actual_past_year_misleading_empty_state_copy.png",
        "exp_label": "Expected Descriptive, Non-Actionable Empty State Copy for Past Years"
    },
    {
        "id": "UI-DEFECT-51",
        "date": "20-Nov-2026",
        "sev": "P3 - MEDIUM",
        "color": "Blue",
        "module": "Company Calendar / Holiday List - Add Holidays Modal (Row Controls & Layout)",
        "title": "Premature Remove Row Icon ('⊖') Rendered on Initial / Single Row in Add Modal",
        "desc": "In the Add Holidays modal, the initial row (Row 1) immediately displays a disabled remove row icon ('⊖') on the right. According to Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), Row 1 should not display any remove icon; the remove button should only appear when two or more rows exist (on newly added rows 'index > 0'), ensuring a clean layout and preventing confusion over whether the initial row can be deleted.",
        "actual_result": "1. Initial single row (Row 1) renders a disabled remove icon ('⊖') taking up unnecessary visual clutter.\n2. Discrepancy against Figma V2 where Row 1 has no trailing remove button.",
        "act_img": "annotated_actual_vs_expected_holiday_remove_icon.png",
        "act_label": "Live Modal Row 1 with Premature Remove Icon vs Figma V2 Clean Row 1",
        "expected_result": "1. Per Figma V2 design, the initial row (Row 1) must render cleanly without any remove button.\n2. Remove icons ('⊖') should only appear once additional rows are appended via '+ Add Holiday' ('rows.length > 1').",
        "exp_img": "annotated_actual_vs_expected_holiday_remove_icon.png",
        "exp_label": "Figma V2 Design: Clean Single Row with Remove Button Only on Subsequent Rows"
    },
    {
        "id": "UI-DEFECT-52",
        "date": "20-Nov-2026",
        "sev": "P3 - MEDIUM",
        "color": "Blue",
        "module": "Company Calendar / Holiday List - Add Holidays Modal (Table Headers)",
        "title": "Column Header Mislabeled as Generic 'Name' Instead of Figma V2 'Holiday Name'",
        "desc": "In the Add Holidays modal table, the first column header is labeled with the generic title 'Name' instead of 'Holiday Name' as specified in Figma V2 design ('1 Holidays Creation (Company)', Node 9135-104238). Furthermore, the input placeholder inside the field is 'Holiday Name', creating an inconsistent label-to-placeholder hierarchy where the placeholder is more descriptive than the column header.",
        "actual_result": "1. Column 1 header is labeled as generic 'Name'.\n2. Inconsistent with the main Holiday List table and Figma V2 specification.",
        "act_img": "annotated_actual_vs_expected_holiday_name_label.png",
        "act_label": "Live Header 'Name' vs Figma V2 Specification 'Holiday Name'",
        "expected_result": "1. Column 1 header must read 'Holiday Name' matching Figma V2 design.\n2. Input placeholder should guide user input (e.g. 'e.g. National Day') or maintain consistent hierarchy.",
        "exp_img": "annotated_actual_vs_expected_holiday_name_label.png",
        "exp_label": "Figma V2 Design: Column 1 Header Labeled 'Holiday Name'"
    },
    {
        "id": "UI-DEFECT-53",
        "date": "20-Nov-2026",
        "sev": "P3 - MEDIUM",
        "color": "Blue",
        "module": "Company Calendar / Holiday List - Add Holidays Modal (Dropdown Selectors)",
        "title": "Holiday Type Dropdown Placeholder Displays 'Holiday Type' Instead of Figma V2 'Select Type'",
        "desc": "In the Add Holidays modal, the unselected dropdown selector in Column 2 displays placeholder text 'Holiday Type' with a dropdown arrow. Per Figma V2 design ('1 Holidays Creation (Company)', Node 9135-104238), the dropdown placeholder must be action-oriented: 'Select Type', while the column header is 'Type' (or 'Holiday Type'). Displaying 'Holiday Type' inside the dropdown box duplicates the header and deviates from the Figma component standard.",
        "actual_result": "1. Dropdown placeholder displays 'Holiday Type'.\n2. Deviates from Figma V2 action-oriented placeholder 'Select Type'.",
        "act_img": "annotated_actual_vs_expected_type_dropdown_placeholder.png",
        "act_label": "Live Dropdown Placeholder 'Holiday Type' vs Figma V2 'Select Type'",
        "expected_result": "1. Dropdown placeholder text must read 'Select Type' in its unselected state per Figma V2 specification.\n2. Column header remains 'Type' or 'Holiday Type'.",
        "exp_img": "annotated_actual_vs_expected_type_dropdown_placeholder.png",
        "exp_label": "Figma V2 Component Standard: Action-Oriented Placeholder 'Select Type'"
    },
    {
        "id": "UI-DEFECT-54",
        "date": "20-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Company Calendar / Holiday List - Add Holidays Modal (Arabic RTL Localization)",
        "title": "Modal Column Headers 'Start Date' & 'End Date' Hardcoded in English in Arabic Mode",
        "desc": "When navigating the application in Arabic RTL mode, the Add Holidays modal ('إضافة عطلات - 2026') displays Column 3 and Column 4 headers hardcoded in English as 'Start Date' and 'End Date'. While the modal title, submit buttons, and first two column headers ('الاسم', 'النوع') are localized, the date headers remain in English due to hardcoded template strings rather than i18n translation tokens.",
        "actual_result": "1. Column 3 header displays English 'Start Date' in Arabic RTL mode.\n2. Column 4 header displays English 'End Date' in Arabic RTL mode.",
        "act_img": "annotated_actual_holiday_modal_arabic_unlocalized_dates.png",
        "act_label": "Live Arabic Modal with Hardcoded English 'Start Date' & 'End Date' Headers",
        "expected_result": "1. Column 3 header must be localized to: 'تاريخ البدء' (or 'تاريخ البداية').\n2. Column 4 header must be localized to: 'تاريخ الانتهاء' (or 'تاريخ النهاية').\n3. Angular template must bind i18n translation keys with translate pipe.",
        "exp_img": "annotated_actual_holiday_modal_arabic_unlocalized_dates.png",
        "exp_label": "Expected Fully Localized Arabic Modal Date Headers ('تاريخ البدء' / 'تاريخ الانتهاء')"
    },
    {
        "id": "UI-DEFECT-55",
        "date": "20-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Company Calendar / Holiday List - Add Holidays Modal (Datepicker Reactivity)",
        "title": "End Date Fails to Auto-Populate When Start Date is Selected or Changed",
        "desc": "In the Add Holidays modal, when a user selects a Start Date (e.g. '16 Nov 2026'), the End Date field does not automatically pre-populate with the selected Start Date. Since the overwhelming majority of statutory and company holidays are single-day observances, enterprise UX patterns and Figma specifications require End Date to automatically synchronize with Start Date upon initial selection, while allowing the user to subsequently extend End Date for multi-day spans. Requiring users to open the datepicker twice for single-day holidays increases input fatigue and error rates.",
        "actual_result": "1. Selecting a Start Date leaves the End Date field completely unpopulated ('DD / MM / ...').\n2. Changing an already selected Start Date does not update End Date, forcing redundant manual datepicker interactions.",
        "act_img": "annotated_actual_holiday_modal_end_date_not_prepopulated.png",
        "act_label": "Live Modal: Start Date Selected ('16 Nov 20...'), End Date Remains Empty Placeholder",
        "expected_result": "1. Selecting Start Date should automatically populate End Date with the same date if End Date is blank or equal to previous Start Date.\n2. Datepicker minDate for End Date must dynamically clamp to Start Date to prevent inverted ranges.",
        "exp_img": "annotated_actual_holiday_modal_end_date_not_prepopulated.png",
        "exp_label": "Expected Auto-Population of End Date Matching Selected Start Date"
    },
    {
        "id": "UI-DEFECT-56",
        "date": "20-Nov-2026",
        "sev": "P3 - MEDIUM",
        "color": "Blue",
        "module": "Company Calendar / Holiday List - Toast Feedback & Copy",
        "title": "Holiday Creation Toast Notification Title & Copy Mismatch against Figma V2",
        "desc": "Upon submitting valid holidays in the Add Holidays modal, the toast alert displays generic text: Title: 'Success', Body: 'Holiday List has been added successfully'. Per the approved Figma V2 design ('1 Holidays Creation (Company)', Node 9135-104238), the toast notification specification requires: Title: 'Added Successfully', Body: 'Holidays added successfully'. The current copy uses generic system defaults and grammatically incorrect singular 'Holiday List' when adding individual holidays.",
        "actual_result": "1. Toast notification title displays 'Success'.\n2. Toast notification body displays 'Holiday List has been added successfully'.",
        "act_img": "annotated_actual_vs_expected_holiday_toast.png",
        "act_label": "Live Toast 'Success / Holiday List...' vs Figma V2 'Added Successfully / Holidays added successfully'",
        "expected_result": "1. Toast title must be 'Added Successfully' per Figma V2.\n2. Toast body must be 'Holidays added successfully' per Figma V2.",
        "exp_img": "annotated_actual_vs_expected_holiday_toast.png",
        "exp_label": "Figma V2 Toast Specification: 'Added Successfully / Holidays added successfully'"
    },
    {
        "id": "UI-DEFECT-57",
        "date": "20-Nov-2026",
        "sev": "P2 - HIGH",
        "color": "Yellow",
        "module": "Company Calendar / Holiday List - Landing Table (Arabic RTL Localization)",
        "title": "Holiday List Table 'Date' Column Header & Cell Formats Unlocalized in Arabic Mode",
        "desc": "On the main Holiday List landing table in Arabic RTL mode ('قائمة العطلات'), the first column header displays hardcoded English 'Date' instead of Arabic 'التاريخ'. In addition, date values inside the table cells render English Latin month abbreviations (e.g. 'Nov 2026 05') instead of properly localized Arabic month names and numerals ('05 نوفمبر 2026'). This breaks Arabic UI consistency and violates Saudi portal localization requirements.",
        "actual_result": "1. Column 1 header displays English 'Date' in Arabic RTL mode.\n2. Date values inside table cells use English Latin month abbreviation ('Nov 2026 05') instead of Arabic localization.",
        "act_img": "annotated_actual_holiday_table_arabic_unlocalized_date_header.png",
        "act_label": "Live Arabic Table with English 'Date' Header and Latin Month Abbreviation",
        "expected_result": "1. Table column header must display 'التاريخ' in Arabic RTL mode.\n2. Date formatting must respect Arabic locale (e.g. '05 نوفمبر 2026' or '05/11/2026') using Angular DatePipe with Arabic locale provider.",
        "exp_img": "annotated_actual_holiday_table_arabic_unlocalized_date_header.png",
        "exp_label": "Expected Localized Arabic Table Header ('التاريخ') and Localized Date Formatting"
    }
]

if __name__ == "__main__":
    import defects_full_data
    existing_ids = set(d["id"] for d in defects_full_data.DEFECTS_DATA)
    print(f"Existing defects before merge: {len(existing_ids)}")
    
    # Merge only if not already present
    merged = list(defects_full_data.DEFECTS_DATA)
    added_count = 0
    for nd in NEW_DEFECTS:
        if nd["id"] not in existing_ids:
            merged.append(nd)
            added_count += 1
            print(f"Added {nd['id']}")
        else:
            print(f"Already exists: {nd['id']}")

    # Sort strictly ascending
    merged.sort(key=lambda d: d["id"])
    print(f"Total defects after merge: {len(merged)} (Added: {added_count})")

    # Serialize back to defects_full_data.py
    out_lines = [
        "# -*- coding: utf-8 -*-",
        '"""',
        "Comprehensive Defect Dataset for Attendance 2 UI Audits",
        "Total Active Tracked Defects: 57 Issues (Strict Alphanumeric Order)",
        '"""',
        "",
        f"DEFECTS_DATA = {json.dumps(merged, indent=4, ensure_ascii=False)}",
        "",
        'if __name__ == "__main__":',
        "    print(f'Loaded {len(DEFECTS_DATA)} complete defect records.')",
    ]
    with open("scratch/defects_full_data.py", "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))
    print("Successfully updated scratch/defects_full_data.py!")

