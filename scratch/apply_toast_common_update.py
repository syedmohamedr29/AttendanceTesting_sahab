# -*- coding: utf-8 -*-
import sys
import os
import re
import json

# 1. Update defects_full_data.py
DEFECTS_DATA_PATH = "d:/Code/Attendance Testing/scratch/defects_full_data.py"

with open(DEFECTS_DATA_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# Let's inspect how UI-DEFECT-27 and UI-DEFECT-30 are defined
# We will load defects_full_data, modify the two records, and write back out cleanly.
sys.path.append("d:/Code/Attendance Testing/scratch")
from defects_full_data import DEFECTS_DATA

for d in DEFECTS_DATA:
    if d["id"] == "UI-DEFECT-27":
        d["title"] = "Toast Notification Title & Copy Inconsistency against Figma V2 (Common across Fixed, Flexible, and Split Shifts in Creation & Edit Flows)"
        d["module"] = "Shift Templates & Work Schedule (Fixed, Flexible, Split · Create & Edit)"
        d["desc"] = "Upon successfully saving (creating or updating) a Shift Template across any shift type—Fixed, Flexible, or Split—the toast notification uses informal, generic copy rather than the descriptive, professional text specified in Figma V2. In Creation flow, it displays 'Success / Schedule created!'; in Edit flow, it displays 'Success / Schedule updated!' (or 'Schedule created!'). Furthermore, the notification card styling lacks the Figma V2 green status card treatment (#F0FDF4 background with #22C55E icon and dual title/body hierarchy)."
        d["actual_result"] = (
            "1. Common across All 3 Shift Types (Fixed, Flexible, Split): The identical generic toast appears regardless of which shift type is configured.\n"
            "2. Common across Both Flows (Creation & Edit): Saving a new shift or modifying an existing shift triggers the same unaligned toast message format ('Success' header with terse body 'Schedule created!' or 'Schedule updated!').\n"
            "3. Copy Mismatch: Live UI uses informal 'Schedule created!' / 'Schedule updated!' instead of Figma V2 'Shift created successfully' / 'Shift updated successfully'.\n"
            "4. Missing Status Card Design: Notification renders as a generic floating banner lacking the Figma V2 green status container (#F0FDF4, border #BBF7D0, #22C55E check-circle icon)."
        )
        d["expected_result"] = (
            "1. Creation Flow (Fixed, Flexible, Split): Toast must render with title 'Shift created successfully' (or 'Work schedule created successfully') and descriptive body 'Shift template has been created successfully'.\n"
            "2. Edit Flow (Fixed, Flexible, Split): Toast must render with title 'Shift updated successfully' (or 'Work schedule updated successfully') and descriptive body 'Shift template has been updated successfully'.\n"
            "3. Status Card Styling: Enclosed in a green status card container (#F0FDF4 background, #BBF7D0 border, #22C55E icon, structured title and body text, with close/dismiss button)."
        )
    elif d["id"] == "UI-DEFECT-30":
        d["title"] = "Toast Notification Title 'Error' Not Localized in Arabic Mode (Common across Fixed, Flexible, and Split in Creation & Edit Flows)"
        d["module"] = "Global Localization & Toast Notifications (Fixed, Flexible, Split · Create & Edit)"
        d["desc"] = "When running the application in Arabic language mode (dir='rtl'), submitting a form with missing mandatory fields or validation errors triggers a validation toast notification where the title is rendered in English as 'Error' instead of localized Arabic 'خطأ', while the body message is in Arabic ('الرجاء إدخال اسم قالب العمل'). This defect is common across all three shift types (Fixed, Flexible, and Split) and occurs identically in both Creation and Edit flows. Additionally, several UI elements remain untranslated in English ('AttendanceLog', 'Scheduler', '48h', and time picker meridiem indicators 'AM'/'PM')."
        d["actual_result"] = (
            "1. Common across All 3 Shift Types (Fixed, Flexible, Split): Validation failure in Fixed, Flexible, or Split forms triggers the unlocalized English 'Error' title.\n"
            "2. Common across Both Flows (Creation & Edit): Triggering validation during either new template creation or existing template editing produces the identical unlocalized toast.\n"
            "3. Bilingual Discrepancy: Toast notification title displays English 'Error' instead of Arabic 'خطأ', while body message is in Arabic ('الرجاء إدخال اسم قالب العمل').\n"
            "4. Secondary Untranslated Elements: Sidebar navigation links display untranslated English labels 'AttendanceLog' and 'Scheduler'; Summary Card duration metric unit uses English 'h' ('48h') instead of Arabic 'س' / 'ساعة'; time pickers display English 'AM' and 'PM' instead of localized Arabic 'ص' and 'م'."
        )
        d["expected_result"] = (
            "1. Toast title must dynamically localize to Arabic 'خطأ' for errors and 'نجاح' for success across all shift types (Fixed, Flexible, Split) in both Creation and Edit flows.\n"
            "2. All navigation sidebar links must be fully translated ('AttendanceLog' -> 'سجل الحضور', 'Scheduler' -> 'المجدول').\n"
            "3. Metric units must adapt to active language ('48 ساعة' or '48 س').\n"
            "4. Time pickers must localize meridiem tokens to 'ص' and 'م' or use 24-hour time format."
        )

# Format defects_full_data.py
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

with open(DEFECTS_DATA_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(out_lines))

print("[SUCCESS] defects_full_data.py updated with common Toast notifications across Split, Flexible, Fixed (Create & Edit).")
