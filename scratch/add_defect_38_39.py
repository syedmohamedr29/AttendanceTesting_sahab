# -*- coding: utf-8 -*-
import sys
import json

sys.path.append("d:/Code/Attendance Testing/scratch")
from defects_full_data import DEFECTS_DATA

# Filter out existing if any
DEFECTS_DATA = [d for d in DEFECTS_DATA if d["id"] not in ["UI-DEFECT-38", "UI-DEFECT-39"]]

defect_38 = {
    "id": "UI-DEFECT-38",
    "date": "19-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Global Localization & Toast Notifications (Arabic Mode · Error Handling)",
    "title": "Backend API Error Toast 'Error / SomethingWentWrong' Completely Unlocalized in Arabic Mode & Leaks Technical Exception Code",
    "desc": "In Arabic language mode (dir='rtl'), submitting a shift form that triggers a backend API failure (such as HTTP 400 Bad Request due to missing or invalid payloads like UI-DEFECT-36) pops up an error toast notification at the top-right that is completely unlocalized in English. The toast header displays English 'Error' instead of Arabic 'خطأ', and the toast body displays the raw internal PascalCase technical exception string 'SomethingWentWrong' instead of a human-friendly Arabic message (e.g. 'حدث خطأ غير متوقع، يرجى المحاولة مرة أخرى'). This violates internationalization standards and exposes raw technical code strings directly to end users.",
    "actual_result": "1. Complete Absence of Arabic Localization: Despite the entire screen being in Arabic RTL (header 'رواتب سحاب | إنشاء جدول العمل', button 'إضافة وردية'), the error toast contains zero Arabic text.\n2. Unlocalized Title: Toast title displays English 'Error' instead of Arabic 'خطأ'.\n3. Leaked Developer Exception Code: Toast body displays raw PascalCase code string 'SomethingWentWrong' without translation or friendly context.\n4. Triggered across all shift creation/edit forms upon backend API validation rejection.",
    "act_img": "annotated_actual_arabic_somethingwentwrong_unlocalized.png",
    "act_label": "Actual Arabic Screen (English 'Error' Title & Raw PascalCase 'SomethingWentWrong' Leaked)",
    "expected_result": "1. Localized Toast Title: In Arabic mode, the toast header must dynamically translate to Arabic 'خطأ'.\n2. User-Friendly Localized Body: The toast body must display a polite, localized Arabic message (e.g. 'حدث خطأ غير متوقع، يرجى المحاولة مرة أخرى' or localized backend validation errors).\n3. Zero Developer Code Leakage: Technical PascalCase strings (e.g. 'SomethingWentWrong') must never be exposed to users in the UI.\n4. Toast layout must conform to RTL standards with the icon on the right and dismiss button on the left.",
    "exp_img": "annotated_expected_arabic_localized_error_toast.png",
    "exp_label": "Expected Specification: Fully Localized Arabic Error Toast (Title 'خطأ' & Friendly Arabic Body)"
}

defect_39 = {
    "id": "UI-DEFECT-39",
    "date": "19-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Company Calendar / Work Schedule (Split Shift Card & Working Days Counter)",
    "title": "Calendar Card Working Days Count Miscalculation ('6 working days a week' for 5 Configured Days) & Missing 'Split Shift' Badge and Action Kebab Menu",
    "desc": "On the Company Calendar / Work Schedule landing view (sp.dev.zoolwork.com/organization/company-schedule/work-schedule), newly created Split Shift template cards exhibit multiple severe display and calculation defects: (1) For a template configured with 5 working days (Sun, Mon, Tue, Wed, Thu @ 8h/day = 40h/wk) and 2 weekly off days (Fri, Sat = 'Off'), the header pill badge miscalculates and displays '6 working days a week' instead of '5 working days a week'; (2) The green shift type badge '[icon] Split Shift' is completely absent from the card header; and (3) The three-dots action kebab menu ('⋮') on the top-right corner of the card header is completely missing, preventing users from editing, duplicating, or deleting the template directly from the card.",
    "actual_result": "1. Working Days Count Miscalculation: The header pill badge displays '6 working days a week' despite only 5 days being active working days (Sun-Thu 8h/day = 40h/wk) and Fri & Sat explicitly marked as 'Off'.\n2. Shift Type Badge Missing: The green pill badge '[icon] Split Shift' is completely absent next to the template title 'Split Schedule'.\n3. Action Menu Missing: The 3-dots kebab menu ('⋮') is completely omitted from the card header, preventing template management/editing from the card header.",
    "act_img": "annotated_actual_split_card_wrong_days_and_missing_badge.png",
    "act_label": "Actual Bug: '6 working days a week' for 5 Days, Missing 'Split Shift' Badge & Missing Kebab Menu",
    "expected_result": "1. Working Days Count Accurate: The header badge must accurately calculate active working days and display '5 working days a week' (matching 5 active days and 40h/wk total).\n2. Shift Type Badge Rendered: The green shift type pill '[icon] Split Shift' must render prominently next to the template title as specified in Figma V2 (and consistent with other templates like 'Work Template Name').\n3. Action Kebab Menu Rendered: The three-dots action menu ('⋮') must be present on the top-right of the card header for template actions (Edit, Duplicate, Delete).",
    "exp_img": "annotated_expected_split_card_correct_badge_and_menu.png",
    "exp_label": "Expected Specification: Accurate '5 working days a week' Badge, Green 'Split Shift' Pill & '⋮' Kebab Menu"
}

DEFECTS_DATA.append(defect_38)
DEFECTS_DATA.append(defect_39)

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

print(f"[SUCCESS] Saved {len(DEFECTS_DATA)} defects to defects_full_data.py")
