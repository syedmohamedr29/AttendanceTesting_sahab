# -*- coding: utf-8 -*-
import sys
import json

sys.path.append("d:/Code/Attendance Testing/scratch")
from defects_full_data import DEFECTS_DATA

DEFECTS_DATA = [d for d in DEFECTS_DATA if d["id"] != "UI-DEFECT-42"]

defect_42 = {
    "id": "UI-DEFECT-42",
    "date": "19-Nov-2026",
    "sev": "P2 - HIGH",
    "color": "Yellow",
    "module": "Company Calendar / Work Schedule (Version History · 'سجل الإصدارات' Localization)",
    "title": "Version History ('سجل الإصدارات') Audit Trail Entries, Metadata Keys & Timestamps Completely Unlocalized in Arabic Mode",
    "desc": "On the Version History landing page (/organization/company-schedule/work-schedule/version-history), when operating in Arabic RTL mode ('سجل الإصدارات'), the entire audit trail log is rendered in hardcoded English: (1) Initial creation description renders hardcoded English 'Work template created' instead of Arabic 'تم إنشاء جدول العمل'; (2) Change event metadata keys ('Work Type:', 'Day off:', 'Timings Changed', 'Weekly hours:') bypass Arabic localization; (3) Entity names inside diff strings (e.g. shift types 'Fixed', 'Flexible' and day abbreviations 'Thu', 'Fri', 'Sat', 'Sun') remain in English; (4) Timestamp column displays English Gregorian month abbreviations ('Nov') and English period ('pm') with scrambled RTL syntax ('Nov 2026, 5:26pm 19').",
    "actual_result": "1. Audit Log Unlocalized in Arabic UI: Even though the page title ('سجل الإصدارات') and action button ('عرض') are in Arabic, all audit log descriptions are 100% in English.\n2. Hardcoded English Creation Event: Version 1.0 displays 'Work template created' instead of Arabic 'تم إنشاء جدول العمل'.\n3. Unlocalized Metadata Keys & Diffs: Versions 2.0 & 3.0 display English change logs: 'Work Type: Fixed → Flexible · Day off: Thu–Sat → Sat–Sun · Timings Changed · Weekly hours: 34h → 50h'.\n4. English Day & Shift Names: Days ('Thu', 'Fri', 'Sat', 'Sun') and shift archetypes ('Fixed', 'Flexible') are not translated in change summaries.\n5. Date Formatting Flaw: Timestamps use English month 'Nov' and 'pm' with scrambled RTL syntax ('Nov 2026, 5:26pm 19') instead of Arabic DatePipe.",
    "act_img": "annotated_actual_version_history_arabic_unlocalized.png",
    "act_label": "Actual Version History (100% English Audit Strings, Unlocalized Keys & Scrambled Date)",
    "expected_result": "1. Fully Localized Audit Logs: All change events must pass through Arabic translation dictionaries (e.g. 'نوع الوردية: ثابتة ← مرنة · أيام العطلة: الخميس–السبت ← السبت–الأحد · تم تعديل الأوقات · الساعات الأسبوعية: 34 س ← 50 س').\n2. Localized Creation Event: Version 1.0 must display 'تم إنشاء جدول العمل'.\n3. Localized Days & Shift Archetypes: Shift types ('ثابتة' / 'مرنة') and days ('الخميس', 'الجمعة', 'السبت', 'الأحد') must be translated in change logs.\n4. Arabic DatePipe Formatting: Timestamps must use Arabic locale formatting ('19 نوفمبر 2026، 5:26 م') with proper RTL syntax.",
    "exp_img": "annotated_expected_version_history_arabic_localized.png",
    "exp_label": "Expected Figma V2 Specification (Fully Localized Arabic Audit Trail & Proper Dates)"
}

DEFECTS_DATA.append(defect_42)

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
