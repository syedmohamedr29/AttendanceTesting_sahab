# Attendance 2: UI Defects Report

**Document Version:** `v42.0 (25-Nov-2026)`  
**Target Environment:** `https://sp.dev.zoolwork.com` (Company: `Attendance 12` / Tenant: `Attendance`)  
**Design Reference:** Figma `V2_Scheduler & Policy` (Node `500-53768` & `3702-97230`) and `1 Holidays Creation (Company)` (Node `9135-104238`)  
**Confluence Page ID:** `1572143107` (Space: `Testing`)  
**Total Active Defects:** **104 Issues**  

---

## 1. Executive Summary & Defect Metrics

| Defect Severity | Count | Primary Impact Areas | Defect IDs (Ascending) |
| :--- | :--- | :--- | :--- |
| **P1 - CRITICAL** | **15** | Crash on switch, silent location failure, missing default schedule failure, flexible serialization blocker (`UI-36`), Edit Holiday English name missing (`UI-60`), 2027+ datepicker lockout (`UI-63`), location calendar submit dead click (`UI-71`), break duration calculation engine failure (`UI-79`), ledger deactivation failure on edit (`UI-85`), break delete dead click (`UI-87`), grace period edit 1505 blocker (`UI-96`), grace period delete dead click (`UI-97`), overtime edit 1505 blocker (`UI-99`), overtime delete dead click (`UI-100`), overtime ledger duplicate active failure (`UI-102`) | `CRIT-01..03`, `UI-36`, `UI-60`, `UI-63`, `UI-71`, `UI-79`, `UI-85`, `UI-87`, `UI-96..97`, `UI-99..100`, `UI-102` |
| **P2 - HIGH** | **70** | Layout direction, visual alignment, calculation mismatches, toast copy discrepancies, missing Arabic localization, datepicker past dates (`UI-64`), missing copy previous year (`UI-65`), missing tooltip (`UI-66`), missing remove holiday dialog (`UI-67`), overtime form discrepancies (`UI-72`), grace period dropdown vs numeric input (`UI-73`), break section border/divider omitted (`UI-74`), silent validation on unconfigured sub-rules (`UI-75`), break drawer & validation unlocalized (`UI-77`), break type/duration premature defaults (`UI-78`), break duration 15-min dropdown restriction (`UI-80`), break rule badge color mismatch (`UI-82`), break landing page unlocalized in Arabic (`UI-83`), delete modal orange button styling (`UI-86`), grace period missing '+ Add Leave' tier (`UI-88`), grace period weekly default (`UI-89`), grace period deduct 0 prepopulation (`UI-91`), grace period unlocalized in Arabic (`UI-94`), grace period edit arabic name not prepopulated (`UI-95`), grace period forced mandatory leave deduction (`UI-101`), overtime unlocalized in Arabic (`UI-103`), overtime buffer missing inline validation (`UI-104`), mislabeled CTA, missing inline policies | `UI-06..07`, `UI-10..35`, `UI-37..49`, `UI-54..55`, `UI-57`, `UI-62`, `UI-64..67`, `UI-72..75`, `UI-77..78`, `UI-80`, `UI-82..83`, `UI-86`, `UI-88..89`, `UI-91`, `UI-94..95`, `UI-101`, `UI-103..104`, `V2-01..02`, `V2-05` |
| **P3 - MEDIUM** | **19** | Inline validation, copy mismatches, dialog formatting, policy card header button mislabeled 'Create' (`UI-76`), creation toast copy mismatch (`UI-81`), edit toast copy mismatch (`UI-84`), grace period placeholders (`UI-90`), grace period create toast copy (`UI-92`), grace period edit toast copy (`UI-93`), overtime create toast copy (`UI-98`) | `UI-08`, `UI-50..53`, `UI-56`, `UI-58..59`, `UI-61`, `UI-68..70`, `UI-76`, `UI-81`, `UI-84`, `UI-90`, `UI-92..93`, `UI-98` |
| **Total Active** | **104** | **Full lifecycle UI testing across Attendance Policy (Overtime, Grace Period, Break), Localization, and Holiday Management** | **All 104 Active Defects** |

---

## 2. Master Defect Matrix (Sorted Ascending)

| Defect ID | Severity | Module | Title & Description | Actual Result (Live Portal) | Expected Result (Figma V2 Spec) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CRIT-DEFECT-01** | `P1 - CRITICAL` | Global / Multi-Company | **Company Switch Crash (Attendance 12 White Screen Failure)**<br>Switching companies from 'Attendance 1' to fresh company 'Attendance 12' triggers unhandled HTML 404 responses in the Angular router, destroying the DOM and locking the user in a total white screen crash. | App DOM is unmounted, console displays unhandled 404 error, user sees blank white screen requiring full manual page reload. | Seamless in-memory tenant/company switch updating reactive state without page unmount or DOM destruction. |
| **CRIT-DEFECT-02** | `P1 - CRITICAL` | Shift Template Form | **Silent Submission Failure when Company has 0 Locations**<br>When a new company has 0 work locations created, opening the Shift Template form renders an empty Location dropdown. Submitting the form fails completely silently with zero toast or validation message. | User clicks 'Add Shift', nothing happens, zero feedback displayed, form remains stuck. | Form should display an inline alert: 'No locations configured. Please add a location first' or automatically create and assign a Company Default location. |
| **CRIT-DEFECT-03** | `P1 - CRITICAL` | Shift Template Form | **Silent Failure & Swallowed Error when Company Default Schedule is Missing**<br>Creating a Shift Template on a fresh company before the Company Default Work Schedule is initialized causes backend 400 Cit.Attendance:1205. The Angular UI completely swallows this error. | Backend returns HTTP 400 Cit.Attendance:1205. UI displays zero toast error, zero alert banner, silently swallowing the rejection. | Clear user-facing alert guiding the user: 'Company Default Work Schedule must be initialized before creating location shift templates.' |
| **UI-DEFECT-06** | `P2 - HIGH` | Company Calendar | **Company Work Schedule Empty State Content & Button Copy Mismatch against Figma V2**<br>The empty state screen on fresh companies displays outdated copy and CTA button labels compared to the approved Figma V2 specification. | Empty state displays 'Add a shift for the company' with button labeled 'Add Shift'. | Empty state must display 'Create a work schedule for the company' with primary button labeled 'Create'. |
| **UI-DEFECT-07** | `P2 - HIGH` | Split Shift Form | **Split Shift Creation Blocked by Permanently Disabled Submit Button**<br>In Split Shift creation mode, even when valid start and end times are populated for both split intervals across working days, the primary CTA button remains permanently disabled. | 'Add Shift' button remains permanently in disabled state: <button disabled class='...'>Add Shift</button> despite all fields being valid. | CTA button 'Add Shift' should automatically enable as soon as valid intervals (e.g. Slot 1: 08-12, Slot 2: 16-20) are entered. |
| **UI-DEFECT-08** | `P3 - MEDIUM` | Shift Template Form | **Missing Inline Minimum Length Validation on Work Template Code**<br>The Short Code input displays helper text 'Exactly 7 letters or numbers', but typing fewer than 7 characters triggers zero immediate inline validation upon blur. | Typing 1 to 6 characters and blurring the field displays no error outline or validation message. | Field should immediately display red border and message 'Short code must be exactly 7 alphanumeric characters' upon input blur. |
| **UI-DEFECT-10** | `P2 - HIGH` | Localization | **Excessive Spacing and Detached Layout between Arabic Badge and Arabic Input Field**<br>The Arabic language toggle is rendered as a detached secondary field with excessive whitespace separating the badge from the input. | Arabic badge and Arabic input are detached with ~32px whitespace between them. | Unified bilingual input component where the Arabic badge is seamlessly integrated inside the right or left edge of the input box. |
| **UI-DEFECT-11** | `P2 - HIGH` | Global Layout | **Excessive Left and Right Horizontal Gutters / Rigid 1280px Max-Width**<br>Rigid container class max-w-7xl creates >200px empty horizontal margins on wide viewports or when the left navigation sidebar collapses. | Rigid 1280px max-width leaves massive blank horizontal gutters on modern monitors (> 1440px). | Fluid max-width (max-w-[1600px] or dynamic 96vw) maintaining consistent 24px margins across screen sizes. |
| **UI-DEFECT-12** | `P2 - HIGH` | Summary Card | **Summary Card Layout, Proportions & Sticky Positioning Mismatch against Figma V2**<br>The Summary Card is trapped in the first row of a 2-column grid above the full-width schedule card, has cramped proportions (~180px), uppercase labels, and lacks sticky positioning. | Summary Card is trapped in top row, narrow width, non-sticky scroll, uppercase casing. | Summary Card is positioned in dedicated right-hand sidebar spanning full form height, sticky during scroll (top: 24px), width 320px, sentence-case labels. |
| **UI-DEFECT-13** | `P2 - HIGH` | Shift Template Form | **Excessive Vertical Whitespace Between Form Sections 1 (Name/Code) and 2 (Shift Type)**<br>An excessive vertical gap (~48px) separates Section 1 (Name/Code row) from Section 2 (Shift Type), wasting screen real estate. | Vertical whitespace between Section 1 and Section 2 measures ~48px (margin-bottom: 2rem + padding-top: 1rem). | Vertical gap should be a tight, structured 20px (gap-5) as specified in Figma V2. |
| **UI-DEFECT-14** | `P2 - HIGH` | Work Schedule (Fixed) | **Work Schedule Days Order Mismatch against Figma V2 (Monday-First vs. Sunday-First GCC Week)**<br>Work Schedule row order starts on Monday (Mon, Tue, Wed, Thu, Fri, Sat, Sun) reflecting Western work week conventions rather than Sunday-first Saudi/GCC business conventions. | Schedule rows start on Monday and end on Sunday. | Schedule rows must start on Sunday (Sun, Mon, Tue, Wed, Thu, Fri, Sat) matching Saudi/GCC business week. |
| **UI-DEFECT-15** | `P2 - HIGH` | Shift Template Form | **Form Field Headers / Labels Mismatch against Figma V2 ('Work Template Name/Code' vs 'Name/Code')**<br>Primary form headers use obsolete, verbose labels 'Work Template Name' and 'Work Template Code' instead of clean, concise Figma V2 labels 'Name' and 'Code'. | Headers display 'Work Template Name' and 'Work Template Code'. | Headers must display concise labels 'Name' and 'Code' as per Figma V2 Node 3702-97230. |
| **UI-DEFECT-16** | `P2 - HIGH` | Shift Type Selection | **Shift Type Icons (Logos) & Subtitle Copy Mismatch against Figma V2**<br>Shift Type selector cards display legacy iconography (history clock, sync arrows, shuffle split) and outdated microcopy rather than the clean modern Figma V2 specifications. | Fixed shows history counter-clockwise clock; Flexible shows circular sync arrows; Split Shift shows crossed shuffle arrows. Subtitles display legacy verbose text. | Fixed: Clean clock icon with text 'Same start and end every working day'. Flexible: Clean sun-burst icon with text 'Set required hours per day or per week'. Split Shift: Clean angle brackets < > with text 'Two or more work intervals separated by breaks'. |
| **UI-DEFECT-17** | `P2 - HIGH` | Work Schedule · Fixed | **Work Schedule (Fixed) Card Controls, Layout & Component Styling Mismatch against Figma V2**<br>The Work Schedule Fixed card exhibits 6 major UI discrepancies against Figma V2: extraneous preview button, missing calendar icons, defaulting time to 12:00 AM, showing 0h 00m duration, redundant footer bar, and Western weekend defaults. | 1. Section header includes unimplemented Preview button.<br>2. Recurrence dropdowns lack calendar lead icon.<br>3. Inactive days show 12:00 AM instead of placeholder --:-- --.<br>4. Inactive days show 0h 00m duration instead of dash -.<br>5. Duplicate footer bar rendered inside card.<br>6. Days default to Western weekend (Mon-Fri working, Sat-Sun off). | 1. Only 'Copy first day' CTA in header.<br>2. Recurrence dropdowns contain calendar icon.<br>3. Inactive rows show placeholder --:-- -- for timings.<br>4. Inactive rows show dash '-' for duration.<br>5. Zero footer inside card.<br>6. GCC standard work week (Sun-Thu working, Fri-Sat off). |
| **UI-DEFECT-18** | `P2 - HIGH` | Work Schedule · Fixed | **Broken Shift Duration Calculation on Manual Input (10:00 AM - 05:00 PM Calculated as 1h 00m)**<br>Changing start time manually from 09:00 AM to 10:00 AM with end time 05:00 PM fails to recalculate correctly, erroneously displaying '1h 00m' instead of 7h 00m. | With start 10:00 AM and end 05:00 PM, row duration displays '1h 00m' and total duration calculates to 8h 00m instead of 42h 00m. | 10:00 AM to 05:00 PM must evaluate to exactly 7 hours 0 minutes ('7h 00m'). Total duration must reflect 35h 00m across 5 working days. |
| **UI-DEFECT-19** | `P2 - HIGH` | Work Schedule · Fixed | **Missing Hyphen ('-') Fallback Placeholder for 'Day off:' in Footer When 0 Days Off**<br>When all 7 days are toggled as working days (0 days off), the footer displays 'Day off: ' followed by empty blank space rather than a clear '-' placeholder. | Footer renders 'Day off: ' followed by empty whitespace, conflicting with Summary Card which shows 'Days Off: -'. | Footer must render 'Day off: -' when 0 days off are configured, matching the Summary Card placeholder convention. |
| **UI-DEFECT-20** | `P2 - HIGH` | Work Schedule · Fixed | **Toggle Switch Flickering Glitch & Incomplete End-Time Propagation in 'Copy First Day'**<br>Clicking 'Copy first day to all working days' causes day toggles to rapidly flicker on and off due to missing trackBy re-renders, and fails to copy the end time from the source row. | 1. Toggle switches rapidly flicker off and on when clicking 'Copy first day'.<br>2. First day (Mon) time is 09:00 AM - 06:00 PM (8h), but copying to Tue..Sun sets start time to 09:00 AM while end time remains stuck at 05:00 PM, causing row durations to calculate as 8h 00m incorrectly. | 1. Toggle switches remain completely static with zero visual flicker (using trackBy: day.id).<br>2. Both start time (09:00 AM) and end time (06:00 PM) propagate accurately to all working days. |
| **UI-DEFECT-21** | `P2 - HIGH` | Work Schedule · Fixed | **Work Schedule Footer Severe Layout Collapse, Text Clipping & Trailing Comma Punctuation Bug**<br>When alternating recurrence rules are applied across multiple days, the internal footer metrics container collapses, wrapping lines vertically, clipping duration numbers, and terminating with a dangling comma. | 1. 'Total Duration:' wraps into 4 disjointed vertical lines; the number '56' is vertically clipped by the container overflow.<br>2. 'Day off:' label wraps and text overflows.<br>3. The enumerated day-off list ends with an ungrammatical trailing comma ',' instead of a period '.'. | Clean single-line flex layout without wrapping or clipping; all numbers fully visible; day off list formatted with trailing period ('.'). (Or removed entirely per UI-DEFECT-23). |
| **UI-DEFECT-22** | `P2 - HIGH` | Work Schedule · Fixed | **Extraneous & Unimplemented 'Preview' Button in Work Schedule Header (Must Be Hidden)**<br>A 'Preview' button is rendered in the Work Schedule section header next to 'Copy first day to all working days'. The preview feature was discontinued in the new V2 design and has no backend functionality. | Header displays an active outline button labeled 'Preview' that does nothing when clicked. | The 'Preview' button must be completely removed from the DOM or hidden (display: none). Only the primary action 'Copy first day to all working days' should be rendered. |
| **UI-DEFECT-23** | `P2 - HIGH` | Work Schedule · Fixed | **Redundant Internal Bottom Footer in Work Schedule Card (Must Be Removed)**<br>The live UI renders a duplicate bottom footer inside the Work Schedule card showing Total Duration and Day off, which is not present in the new Figma V2 specification. | Work Schedule card contains an internal footer bar displaying 'Total Duration: 35 Hrs 0 Mins' and 'Day off: Fri (2nd, 4th & 5th Friday), Sat, Sun', creating visual duplication against the Summary Card. | Work Schedule card must have zero internal footer bar. All metrics (Total Weekly, Days Off, Alternating) belong exclusively in the right-hand Summary Card, leaving the schedule card clean with rounded bottom corners. |
| **UI-DEFECT-24** | `P2 - HIGH` | Summary Card & Work Schedule | **Missing Alternating Summary Card Metadata Row & Missing Recurrence Notification Banner Card**<br>When alternating week recurrence is selected (e.g. '2nd & 4th only' or '1st & 3rd only'), the UI fails to render the Alternating summary metric and omits the contextual guidance notification banner. | 1. Summary Card completely omits the 'Alternating' metadata row, showing only Total Weekly, Template Type, Shift Type, Working Days, and Days Off.<br>2. Work Schedule card bottom displays no contextual explanation banner card informing the user of off weeks. | 1. Summary Card displays dedicated 'Alternating' row: 'Sat · 2nd & 4th' (or respective day/weeks).<br>2. Work Schedule card bottom renders an informational notification banner card: [Calendar Icon] 'Saturday: 2nd & 4th week of the month — off on the remaining weeks.' with subtle blue tint (#EFF6FF) and border (#BFDBFE). |
| **UI-DEFECT-25** | `P2 - HIGH` | Global Responsive Layout | **Global Responsiveness Breakpoint Failure across All Functions (< 992px Viewports)**<br>The entire portal layout breaks when viewed on viewports narrower than 992px (tablets, split-screen desktop, high DPI scaling). Media query forces column direction, dropping critical controls below the fold. | At < 992px width, CSS rule @media (max-width: 991px) .ws-form { flex-direction: column; } triggers: Summary Card is pushed completely beneath the form fold; navigation sidebar disappears without a mobile hamburger menu; schedule day rows clip and overflow horizontally. | Fluid responsive grid layout: Summary Card transforms into a persistent sticky bottom action bar on mobile/tablet viewports; left navigation collapses into an accessible slide-out drawer menu; schedule day inputs wrap cleanly. |
| **UI-DEFECT-26** | `P2 - HIGH` | API / UI Integration | **Frontend Payload Serialization Inconsistencies (tenantName in Body, dayEnum String, recurrence String Array)**<br>Angular frontend serializes client DTO fields incorrectly when calling the shift creation API: injecting redundant tenantName, serializing enum values as strings instead of integers, and serializing recurrence as string names instead of integer arrays. | 1. Injects extraneous 'tenantName': {'en': 'Attendance', 'ar': 'Attendance'} into POST payload body.<br>2. Serializes 'dayEnum' as string abbreviation (e.g. 'Mon', 'Tue') instead of integer (1..7).<br>3. Serializes 'recurrenceOfMonth' as string array (['First', 'Second', 'Third', 'Fourth', 'Fifth']) instead of integer array ([1, 2, 3, 4, 5]).<br>4. Serializes 'templateType' as string 'Fixed' instead of integer 1. | Payload must strictly conform to backend .NET 9 DTO contract:<br>1. Omit tenantName (tenant is extracted from JWT claims).<br>2. Serialize 'dayEnum' as integer (1=Mon, 2=Tue, ..., 7=Sun).<br>3. Serialize 'recurrenceOfMonth' as integer array [1, 2, 3, 4, 5].<br>4. Serialize 'templateType' as integer enum (1=Fixed, 2=Flexible, 3=Split). |
| **UI-DEFECT-27** | `P2 - HIGH` | Shift Templates & Work Schedule (Fixed, Flexible, Split · Create & Edit) | **Toast Notification Title & Copy Inconsistency against Figma V2 (Common across Fixed, Flexible, and Split Shifts in Creation & Edit Flows)**<br>Upon successfully saving (creating or updating) a Shift Template across any shift type—Fixed, Flexible, or Split—the toast notification uses informal, generic copy rather than the descriptive, professional text specified in Figma V2. In Creation flow, it displays 'Success / Schedule created!'; in Edit flow, it displays 'Success / Schedule updated!' (or 'Schedule created!'). Furthermore, the notification card styling lacks the Figma V2 green status card treatment (#F0FDF4 background with #22C55E icon and dual title/body hierarchy). | 1. Common across All 3 Shift Types (Fixed, Flexible, Split): The identical generic toast appears regardless of which shift type is configured.<br>2. Common across Both Flows (Creation & Edit): Saving a new shift or modifying an existing shift triggers the same unaligned toast message format ('Success' header with terse body 'Schedule created!' or 'Schedule updated!').<br>3. Copy Mismatch: Live UI uses informal 'Schedule created!' / 'Schedule updated!' instead of Figma V2 'Shift created successfully' / 'Shift updated successfully'.<br>4. Missing Status Card Design: Notification renders as a generic floating banner lacking the Figma V2 green status container (#F0FDF4, border #BBF7D0, #22C55E check-circle icon). | 1. Creation Flow (Fixed, Flexible, Split): Toast must render with title 'Shift created successfully' (or 'Work schedule created successfully') and descriptive body 'Shift template has been created successfully'.<br>2. Edit Flow (Fixed, Flexible, Split): Toast must render with title 'Shift updated successfully' (or 'Work schedule updated successfully') and descriptive body 'Shift template has been updated successfully'.<br>3. Status Card Styling: Enclosed in a green status card container (#F0FDF4 background, #BBF7D0 border, #22C55E icon, structured title and body text, with close/dismiss button). |
| **UI-DEFECT-28** | `P2 - HIGH` | Company Calendar / Work Schedule | **Calendar Landing View Table Header & Component Styling Inconsistencies against Figma V2**<br>On the Calendar landing page 5-week schedule matrix, the table header row and cell components deviate heavily in color, container boundaries, and styling from the Figma V2 specification. | 1. Table header row (SUN..SAT) is unstyled pure white (#FFFFFF) with 0px borders and no background fill.<br>2. Off-day cells are flat, borderless, plain text floating in white space without pill containers.<br>3. Shift cards are outlined with bright blue borders (#3B82F6), creating high visual clutter across 25 cells.<br>4. Western weekend defaults (SUN & SAT off) are displayed instead of GCC standard (FRI & SAT off).<br>5. Redundant explanatory subtitle paragraph pushes the calendar matrix downwards. | 1. Table header row is enclosed in a structured band with subtle neutral fill (#F8FAFC) and 1px solid #E2E8F0 top and bottom dividers.<br>2. Off-day cells are rendered as shaded rounded pill containers (#F8FAFC, border #E2E8F0, text #94A3B8).<br>3. Shift cards have clean white background with subtle neutral grey border (#E2E8F0).<br>4. Saudi/GCC standard weekend (FRI & SAT off) is configured.<br>5. Minimalist header showing title 'Calendar' and tabs without redundant subtitle. |
| **UI-DEFECT-29** | `P2 - HIGH` | Shift Template Form / Frontend Serialization | **Frontend Injects Hardcoded Default Arabic Name ('ar': 'قالب عمل ثابت') into Payload When Arabic Name is Left Empty**<br>When a user fills the required English name (e.g. 'UI template') and leaves the optional Arabic name input completely empty, the Angular frontend automatically injects a hardcoded dummy Arabic string 'قالب عمل ثابت' into the request payload. Live backend testing proves the .NET 9 API fully supports omitted or empty Arabic names (HTTP 200 'Fixed work template created'). The frontend must never send a synthetic hardcoded Arabic translation; if the user does not provide an Arabic name, 'ar' must either be omitted or sent as null/empty. | 1. User leaves Arabic name input empty (placeholder 'الإسكان' visible).<br>2. Frontend injects hardcoded dummy value 'templateName': {'en': 'UI template', 'ar': 'قالب عمل ثابت'} into HTTP POST body.<br>3. The company database now permanently stores a synthetic Arabic name that the user never authorized or typed. | 1. If the user does not enter an Arabic name, the frontend must NOT inject a dummy or hardcoded value.<br>2. Payload should either omit 'ar' ('templateName': {'en': 'UI template'}) or pass 'ar': null / 'ar': ''.<br>3. Backend accepts omitted/null/empty 'ar' with HTTP 200, preserving true user intent. |
| **UI-DEFECT-30** | `P2 - HIGH` | Global Localization & Toast Notifications (Fixed, Flexible, Split · Create & Edit) | **Toast Notification Title 'Error' Not Localized in Arabic Mode (Common across Fixed, Flexible, and Split in Creation & Edit Flows)**<br>When running the application in Arabic language mode (dir='rtl'), submitting a form with missing mandatory fields or validation errors triggers a validation toast notification where the title is rendered in English as 'Error' instead of localized Arabic 'خطأ', while the body message is in Arabic ('الرجاء إدخال اسم قالب العمل'). This defect is common across all three shift types (Fixed, Flexible, and Split) and occurs identically in both Creation and Edit flows. Additionally, several UI elements remain untranslated in English ('AttendanceLog', 'Scheduler', '48h', and time picker meridiem indicators 'AM'/'PM'). | 1. Common across All 3 Shift Types (Fixed, Flexible, Split): Validation failure in Fixed, Flexible, or Split forms triggers the unlocalized English 'Error' title.<br>2. Common across Both Flows (Creation & Edit): Triggering validation during either new template creation or existing template editing produces the identical unlocalized toast.<br>3. Bilingual Discrepancy: Toast notification title displays English 'Error' instead of Arabic 'خطأ', while body message is in Arabic ('الرجاء إدخال اسم قالب العمل').<br>4. Secondary Untranslated Elements: Sidebar navigation links display untranslated English labels 'AttendanceLog' and 'Scheduler'; Summary Card duration metric unit uses English 'h' ('48h') instead of Arabic 'س' / 'ساعة'; time pickers display English 'AM' and 'PM' instead of localized Arabic 'ص' and 'م'. | 1. Toast title must dynamically localize to Arabic 'خطأ' for errors and 'نجاح' for success across all shift types (Fixed, Flexible, Split) in both Creation and Edit flows.<br>2. All navigation sidebar links must be fully translated ('AttendanceLog' -> 'سجل الحضور', 'Scheduler' -> 'المجدول').<br>3. Metric units must adapt to active language ('48 ساعة' or '48 س').<br>4. Time pickers must localize meridiem tokens to 'ص' and 'م' or use 24-hour time format. |
| **UI-DEFECT-31** | `P2 - HIGH` | Work Schedule · Flexible Hours | **Work Schedule (Flexible Hours) Card Controls, Layout & Styling Inconsistencies against Figma V2**<br>When selecting the 'Flexible' shift type on the Add Shift creation flow, the 'Work Schedule · Flexible hours' configuration card deviates substantially in default state, day order, interactive controls, and visual styling from the approved Figma V2 specification. | 1. Extraneous & Non-Functional 'Preview' Button: An active 'Preview' button is rendered in the top-right card header (absent in Figma V2).<br>2. Erroneous Default Initialization: Default duration initializes to 0 hours ('Hours per day: 0'), and all 7 days (Mon..Sun) are toggled OFF as 'Weekly Off', resulting in 'Total Weekly: 0h' and 'Working Days: 0' in the Summary Card (Figma V2 initializes with 8h/day and 5 active working days = 40h).<br>3. Western Day Ordering: Days are listed in Western order starting with Monday (Mon..Sun) instead of Saudi/GCC standard Sunday (Sun..Sat).<br>4. Active Day Row Controls Missing: Lacks recurrence calendar icon, lacks inline 'hours per day' label next to the input box, and lacks individual day duration badge ('8h 00m') on the right edge.<br>5. Redundant Internal Footer Bar: Card displays an internal footer bar ('Total Duration: 0 Hrs 0 Mins | Day off: Mon, Tue...') which does not exist in Figma V2.<br>6. Card & Toggle Styling Mismatches: Container boxes lack Figma V2 neutral shaded fill (#F8FAFC) and subtle borders; segmented pill toggle ('Per day' / 'Per week') lacks modern container styling.<br>7. Shift Type Icon & Copy: Uses sync/refresh icon with legacy copy instead of sunburst icon and modern copy ('Set required hours per day or per week'). | 1. Clean Card Header: Remove 'Preview' button from the card header.<br>2. Standard Saudi Default Initialization: Default 'Hours per day' to 8; initialize Sunday through Thursday as active working days (8h/day = 40h total weekly); default Friday and Saturday to 'Weekly Off'.<br>3. GCC Day Sequence: Order days strictly Sunday to Saturday (Sun, Mon, Tue, Wed, Thu, Fri, Sat).<br>4. Structured Active Day Rows: Include recurrence dropdown with calendar lead icon, inline 'hours per day' label, and right-aligned duration calculation badge ('8h 00m').<br>5. Clean Minimalist Container: Remove redundant card internal footer bar; enclose config controls in subtle shaded containers (#F8FAFC, border #E2E8F0).<br>6. Aligned Shift Selector: Display sunburst icon with modern copy 'Set required hours per day or per week'. |
| **UI-DEFECT-32** | `P2 - HIGH` | Work Schedule · Flexible Hours | **Flexible Hours Input Coerces Empty Value to '0' on Backspace, Suppressing Placeholder Text & Breaking Number Editing**<br>When editing the daily duration input in the 'Work Schedule · Flexible hours' section, typing a number (e.g. '6') and subsequently pressing Backspace to clear the field causes the Angular frontend to prematurely coerce the empty string to numeric 0. As a result, the input immediately resets to literal '0' (with cursor positioned as '0|') instead of remaining empty to reveal the intended HTML placeholder text ('hours'). This input coercing bug prevents users from cleanly clearing or replacing duration values without encountering awkward leading zeroes (e.g. typing '8' after backspacing produces '08' or fails to clear), violating standard web form input behavior and obscuring the input placeholder. | 1. When a day toggle (e.g. Monday) is switched ON, the hours input field defaults to literal numeric '0' instead of standard GCC default hours (8) or clean placeholder.<br>2. When user inputs a value (e.g. '6'), row duration updates to '6h 00m' and total duration updates to '6 Hrs 0 Mins'.<br>3. When user presses Backspace to clear the entered digit '6', the Angular input/model binding automatically coerces empty string ("") to 0 via Number("") || 0 or parseInt() fallback.<br>4. Literal '0' is immediately injected back into the input with the cursor placed after it ('0|'), preventing the field from ever being blank.<br>5. The HTML input placeholder text ('hours') is permanently suppressed and never visible during active editing.<br>6. Attempting to type a new number often results in concatenated values (e.g. '08') or requires manual text selection/highlighting. | 1. Pressing Backspace on an input value must allow the field to become completely empty ('').<br>2. When the field is empty, the input must gracefully display the grey placeholder text 'hours' (as shown in design/prototype state).<br>3. Input binding should maintain null or empty string in reactive form state while user is actively typing, without prematurely coercing empty string to 0 on the 'input' event.<br>4. Recalculation or fallback to 0 should only occur on 'blur' (focus loss) or form submission if left blank, allowing frictionless deletion and re-typing.<br>5. Initial toggle state should default to the master 'Hours per day' value (8 hours per Figma V2) rather than 0. |
| **UI-DEFECT-33** | `P2 - HIGH` | Work Schedule · Flexible Hours | **Missing Range & Format Validation on Flexible Daily Hours Input (Permits 106h/day & 742h/week; Fails 2-Digit Decimal Rule '23.99')**<br>The daily hours input fields in 'Work Schedule · Flexible hours' (both master 'Hours per day' and individual day rows) lack any maximum boundary constraints, digit length limits, or decimal format validation. The UI permits users to enter arbitrary numbers exceeding a 24-hour day (e.g. typing '106' hours per day), which cascades across all 7 days to calculate a total weekly duration of '742 Hrs 0 Mins' (exceeding the 168 physical hours in an entire week by over 4.4x). Per business rules and UI requirements, daily hours must be strictly validated to at most 2 digits before the decimal and up to 2 decimal places (e.g. max 23.99 hours), rejecting values >= 24 or > 2 integer digits. | 1. Master 'Hours per day' and daily row inputs accept arbitrary 3-digit or unlimited numeric inputs without bounds checking.<br>2. User typed '106' into 'Hours per day', and the UI accepted it without displaying any validation error or restricting input.<br>3. The value '106' cascaded across all 7 days (Mon-Sun), each displaying '106' hours per day and row duration '106h 00m'.<br>4. Footer calculation computed 'Total Duration: 742 Hrs 0 Mins', which exceeds the total hours in a week (168 hours) by 574 hours.<br>5. The input fails to enforce the required specification: max 2 digits before decimal, max 2 decimal digits, and max upper limit of 23.99 (e.g. '23.99'). | 1. Daily hours input must enforce strict numeric bounds: Minimum 0.01 (or 0.25) and Maximum 23.99 (or 24.00) hours per day.<br>2. Input format must restrict values to at most 2 integer digits and up to 2 decimal places (Regex: /^(?:[0-9]|[1-9][0-9])(?:\.[0-9]{1,2})?$/ with max 23.99).<br>3. Any attempt to enter values >= 24 or > 2 integer digits (such as '106') must be blocked on input, or flag an inline validation error: 'Daily hours cannot exceed 23.99'.<br>4. Cascaded and calculated weekly duration must never exceed 168 hours (7 days x 24 hours).<br>5. Stepper controls (^ v) and direct input must clamp at 23.99. |
| **UI-DEFECT-34** | `P2 - HIGH` | Work Schedule · Flexible Hours | **Flexible Hours Duration Conversion & Rounding Flaws (Off-by-One Truncation '0.99'->'0.98', '1h 60m' Overflow, and Negative Hours Accepted '-1h 00m')**<br>Live automated UI testing across 36 scenarios (Positive, Boundary Value Analysis, and Negative) on the Flexible Hours duration input revealed three severe calculation and conversion defects in the Angular frontend: 1) Round-Trip Truncation Loop: Entering decimal hours (e.g. '0.99', '1.99', '23.99', '24.00') triggers an internal conversion to minutes via Math.floor(hours * 60) and then back to hours via (minutes / 60), which mutates user input downwards (typing '0.99' becomes '0.98', '24.00' becomes '23.98' with '23h 59m'). 2) Minute Rollover Failure ('1h 60m' bug): Entering '1.999' results in a display of '1h 60m' instead of rolling over 60 minutes into the next hour ('2h 00m'). 3) Negative Hours Permitted: Entering negative values ('-1.00', '-0.99') is accepted without validation, calculating negative duration '-1h 00m' and '-1h 01m'. | 1. User types '0.99' in master input, but row input mutates to '0.98' (0h 59m) due to round-trip Math.floor(0.99 * 60) / 60 truncation.<br>2. Typing '24.00' is forcibly altered to '23.98' (23h 59m), refusing full 24-hour days.<br>3. Typing '1.999' displays broken duration '1h 60m' (fails to roll over 60 minutes to 2h 00m).<br>4. Entering '-1.00' or '-0.99' calculates negative working durations '-1h 00m' and '-1h 01m'.<br>5. Clearing input or entering leading decimals (.50, .75) snaps value to 0 (UI-DEFECT-32). | 1. Two-way binding must preserve user input without downward mutation ('0.99' must stay '0.99').<br>2. Minute conversion must properly roll over: 60 minutes must increment the hour and display '2h 00m', NEVER '1h 60m'.<br>3. Minimum bound min=0.00 must strictly reject negative inputs (-1.00, -0.99).<br>4. Full 24.00 hours must be accepted and calculate '24h 00m'. |
| **UI-DEFECT-35** | `P2 - HIGH` | Work Schedule · Flexible Hours | **'Copy first day to all working days' Action Missing in Flexible 'Per week' Mode (Suppresses Recurrence Copying)**<br>In the 'Work Schedule · Flexible hours' configuration card, switching the 'Hours are set' segmented toggle from 'Per day' to 'Per week' causes the header action 'Copy first day to all working days' to completely disappear from the DOM. While daily hours inputs are hidden in 'Per week' mode, daily recurrence rules (e.g. 'Every Week', '1st & 3rd only', '2nd & 4th only') are still configured per day across all active rows. By suppressing the 'Copy first day' CTA in 'Per week' mode, users are forced to manually adjust each day's recurrence dropdown individually instead of replicating the pattern in one click. Additionally, this conditional removal causes layout flickering and action button inconsistency in the card header. | 1. When 'Hours are set' is toggled to 'Per day', the card header displays 'Copy first day to all working days' alongside 'Preview'.<br>2. When 'Hours are set' is toggled to 'Per week', the 'Copy first day to all working days' CTA is completely removed from the card header.<br>3. Days still have individual recurrence dropdowns (e.g. Monday set to '1st & 3rd only', Tuesday set to 'Every Week').<br>4. Users cannot bulk-copy the recurrence pattern from Day 1 to remaining working days, forcing tedious manual configuration of all 6 remaining days.<br>5. Switching between 'Per day' and 'Per week' causes layout shift and inconsistent header actions. | 1. 'Copy first day to all working days' CTA must remain persistently available in both 'Per day' and 'Per week' modes.<br>2. In 'Per week' mode, clicking 'Copy first day' must replicate the active recurrence selection (e.g. '1st & 3rd only') across all active working days.<br>3. The card header layout remains stable without jarring disappearing elements when switching between 'Per day' and 'Per week'. |
| **UI-DEFECT-36** | `P1 - CRITICAL` | Work Schedule · Flexible Hours (Per week) | **CRITICAL BLOCKER IN UI: Flexible 'Per week' Mode Fails to Serialize 'totalWorkDurationInMinutes' & 'workDurationInMinutes', Crashing with 'SomethingWentWrong' (Unable to Test in UI)**<br>CRITICAL QA BLOCKER (UNABLE TO TEST IN UI): When creating a Flexible Work Schedule/Shift Template in 'Per week' mode (flexibleType: 'Weekly'), entering weekly hours (e.g. 168 or 167.98 hours) and clicking 'Add Shift' triggers an unhandled error toast 'Error: SomethingWentWrong'. Code analysis of the Angular bundle (chunk 6992 -> buildFlexibleTemplatePayload) reveals that the frontend calculates totalWorkDurationInMinutes by summing individual daily slot durations (sumTotals). In 'Per week' mode, daily row inputs are hidden from the DOM, leaving all daily durations at 0. The frontend completely fails to bind or convert the master 'Hours per week' input into total minutes (Math.round(weeklyHours * 60)). Consequently, the HTTP POST payload transmits totalWorkDurationInMinutes: 0 and workDurationInMinutes: 0 for all days. The backend .NET 9 API validator (CreateFlexiWorkTemplateCommandValidator) rejects the payload because Weekly flexible templates strictly require totalWorkDurationInMinutes > 0, returning HTTP 400 and triggering the generic unhandled toast error. Because submission always fails, QA is completely blocked from testing Flexible 'Per week' mode end-to-end (creation, calendar projection, employee assignment, and edit mode). | 1. CRITICAL BLOCKER IN UI: QA is completely unable to test Flexible 'Per week' shift templates end-to-end.<br>2. User sets 'Hours are set' to 'Per week' and enters valid weekly hours (e.g. 167.98h or 168h).<br>3. Summary Card calculates 'Total Weekly: 167h 59m' (or '168h 00m') with 7 working days.<br>4. Clicking 'Add Shift' fails immediately with red error toast: 'Error / SomethingWentWrong'.<br>5. Network inspection reveals the frontend payload transmits totalWorkDurationInMinutes: 0 (or omits it) and workDurationInMinutes: 0 for all 7 days in flexiTimeSlots.<br>6. The master 'Hours per week' value entered by the user is completely dropped and never passed in the request payload.<br>7. Backend rejects totalWorkDurationInMinutes: 0 with HTTP 400 Bad Request, blocking creation and testing of any Flexible Weekly schedule. | 1. In 'Per week' mode, buildFlexibleTemplatePayload must read the master 'Hours per week' input and convert it to total minutes: Math.round(Number(weeklyHours) * 60).<br>2. For 167.98h, payload must transmit totalWorkDurationInMinutes: 10079; for 168h, transmit totalWorkDurationInMinutes: 10080.<br>3. In flexiTimeSlots, active working days must have isWorkingDay: true with valid recurrence rules and appropriate duration representation.<br>4. Backend accepts the payload with HTTP 200/201 Success: 'Flexible work template created successfully'.<br>5. UI displays success toast and navigates cleanly without throwing 'SomethingWentWrong'. |
| **UI-DEFECT-37** | `P2 - HIGH` | Work Schedule · Flexible Hours (Per day & Per week Controls) | **Flexible Hours Stepper Down Arrow Decrements into Negative Values (-1, -2, -3) Due to Missing 'min=0' Constraint (Applies to Both 'Per day' & 'Per week')**<br>In the 'Work Schedule · Flexible hours' section, the number inputs for both master 'Hours per day' (in 'Per day' mode) and 'Hours per week' (in 'Per week' mode) fail to configure a minimum boundary (min='0' or [min]='0'). When the input is at 0 (or empty) and the user clicks the stepper Down arrow (v), the input continuously decrements into negative numbers (-1, -2, -3, etc.). Because negative working hours are physically impossible, the input stepper must be strictly constrained to only allowed positive values. The down arrow must clamp and disable at 0 (or 0.00 / 0.01), preventing decrement into negative numbers. Furthermore, the up arrow (^) should clamp at the maximum allowable positive value (23.99 / 24.00 hours for daily, and 168.00 hours for weekly). | 1. In 'Per day' mode, clicking the Down arrow (v) on the master 'Hours per day' input decrements below 0 into negative integers (e.g. -1, -2, -3).<br>2. In 'Per week' mode, clicking the Down arrow (v) on the master 'Hours per week' input similarly decrements below 0 into negative integers (e.g. -1, -2).<br>3. The number input element lacks HTML/component attributes min='0' and max='24' / max='168'.<br>4. The stepper spinner controls never disable or clamp, allowing users to decrement unbounded into negative numbers and produce invalid negative schedule calculations. | 1. Stepper controls on both 'Hours per day' and 'Hours per week' must enforce a strict lower bound of 0 ([min]='0' or min='0.00').<br>2. Clicking the Down arrow (v) must STOP at 0 (or 0.00 / 0.01) and become disabled/inactive, preventing any decrement into negative values.<br>3. Clicking the Up arrow (^) must clamp at the maximum allowable positive threshold (23.99 or 24.00 for daily, 168.00 for weekly).<br>4. Only positive numbers must be permitted through stepper controls or direct typing. |
| **UI-DEFECT-38** | `P2 - HIGH` | Global Localization & Toast Notifications (Arabic Mode · Error Handling) | **Backend API Error Toast 'Error / SomethingWentWrong' Completely Unlocalized in Arabic Mode & Leaks Technical Exception Code**<br>In Arabic language mode (dir='rtl'), submitting a shift form that triggers a backend API failure (such as HTTP 400 Bad Request due to missing or invalid payloads like UI-DEFECT-36) pops up an error toast notification at the top-right that is completely unlocalized in English. The toast header displays English 'Error' instead of Arabic 'خطأ', and the toast body displays the raw internal PascalCase technical exception string 'SomethingWentWrong' instead of a human-friendly Arabic message (e.g. 'حدث خطأ غير متوقع، يرجى المحاولة مرة أخرى'). This violates internationalization standards and exposes raw technical code strings directly to end users. | 1. Complete Absence of Arabic Localization: Despite the entire screen being in Arabic RTL (header 'رواتب سحاب | إنشاء جدول العمل', button 'إضافة وردية'), the error toast contains zero Arabic text.<br>2. Unlocalized Title: Toast title displays English 'Error' instead of Arabic 'خطأ'.<br>3. Leaked Developer Exception Code: Toast body displays raw PascalCase code string 'SomethingWentWrong' without translation or friendly context.<br>4. Triggered across all shift creation/edit forms upon backend API validation rejection. | 1. Localized Toast Title: In Arabic mode, the toast header must dynamically translate to Arabic 'خطأ'.<br>2. User-Friendly Localized Body: The toast body must display a polite, localized Arabic message (e.g. 'حدث خطأ غير متوقع، يرجى المحاولة مرة أخرى' or localized backend validation errors).<br>3. Zero Developer Code Leakage: Technical PascalCase strings (e.g. 'SomethingWentWrong') must never be exposed to users in the UI.<br>4. Toast layout must conform to RTL standards with the icon on the right and dismiss button on the left. |
| **UI-DEFECT-39** | `P2 - HIGH` | Company Calendar / Work Schedule (Split Shift Card & Working Days Counter) | **Calendar Card Working Days Count Miscalculation ('6 working days a week' for 5 Configured Days) & Missing 'Split Shift' Badge and Action Kebab Menu**<br>On the Company Calendar / Work Schedule landing view (sp.dev.zoolwork.com/organization/company-schedule/work-schedule), newly created Split Shift template cards exhibit multiple severe display and calculation defects: (1) For a template configured with 5 working days (Sun, Mon, Tue, Wed, Thu @ 8h/day = 40h/wk) and 2 weekly off days (Fri, Sat = 'Off'), the header pill badge miscalculates and displays '6 working days a week' instead of '5 working days a week'; (2) The green shift type badge '[icon] Split Shift' is completely absent from the card header; and (3) The three-dots action kebab menu ('⋮') on the top-right corner of the card header is completely missing, preventing users from editing, duplicating, or deleting the template directly from the card. | 1. Working Days Count Miscalculation: The header pill badge displays '6 working days a week' despite only 5 days being active working days (Sun-Thu 8h/day = 40h/wk) and Fri & Sat explicitly marked as 'Off'.<br>2. Shift Type Badge Missing: The green pill badge '[icon] Split Shift' is completely absent next to the template title 'Split Schedule'.<br>3. Action Menu Missing: The 3-dots kebab menu ('⋮') is completely omitted from the card header, preventing template management/editing from the card header. | 1. Working Days Count Accurate: The header badge must accurately calculate active working days and display '5 working days a week' (matching 5 active days and 40h/wk total).<br>2. Shift Type Badge Rendered: The green shift type pill '[icon] Split Shift' must render prominently next to the template title as specified in Figma V2 (and consistent with other templates like 'Work Template Name').<br>3. Action Kebab Menu Rendered: The three-dots action menu ('⋮') must be present on the top-right of the card header for template actions (Edit, Duplicate, Delete). |
| **UI-DEFECT-40** | `P2 - HIGH` | Company Calendar / Work Schedule (View Page Architecture & Layout) | **Calendar & Work Schedule View Page Comprehensive Layout, Header & Shift Card Design Inconsistencies against Figma V2**<br>A detailed design and layout audit of the Calendar / Work Schedule landing view (sp.dev.zoolwork.com/organization/company-schedule/work-schedule) against the approved Figma V2 design ('Calendar' view) reveals widespread visual and structural inconsistencies: (1) Missing Page Header shell: lacks the '← Back' breadcrumb link, the prominent H1 'Calendar' title, and the explanatory subtitle ('Calendar information provides details about the company's working schedule, holiday list, and yearly calendar.'); (2) Missing Shift Type Badge: the green rounded badge '[icon] Split Shift' is completely absent beside template titles; (3) Miscalculated Working Days: header pill displays '6 working days a week' for a 5-day schedule; (4) Missing Action Menu: the three-dots kebab menu ('⋮') on the card header is missing; (5) Shift Timing Typography Breakdown: split shift intervals are broken into 3 cramped, stacked lines ('09:00-13:00 ·' / '17:00-21:00' / '8h') instead of Figma's clean single-line format ('08:00–12:00 · 12:01–16:00' with en-dash and middle dot) + duration on line 2; (6) Cell Border Clutter: active cells use heavy, high-contrast blue borders (#2563EB) rather than Figma's neutral border (#CBD5E1); and (7) Off-Day Symmetry Failure: 'Off' days are rendered as flat, borderless text instead of uniform rounded rectangular container cards matching the dimensions of shift cells. | 1. Page Header Missing: The page directly starts with tab headers ('Work Schedule | Holiday List | Yearly Calendar'), omitting the '← Back' link, 'Calendar' title, and explanatory subtitle.<br>2. Shift Type Badge Omitted: Shift cards omit the green rounded pill badge '[icon] Split Shift' specified in Figma.<br>3. Working Days Count Miscalculated: The badge displays '6 working days a week' even though only 5 days (Sun-Thu 8h/day = 40h/wk) are working days and Fri/Sat are Off.<br>4. Card Action Kebab Menu Missing: The three-dots menu ('⋮') is completely absent from the top-right of the card header.<br>5. Timing Typography Cramping: Split shift timings are stacked across 3 lines per cell, causing vertical bloating and clutter across the 5-week schedule matrix.<br>6. Cell Border Visual Weight: Active shift cells are outlined with dark blue borders (#2563EB), violating the neutral grey border (#CBD5E1) design.<br>7. Off Cells Lack Containers: 'Off' day cells are unbordered, flat text, breaking grid symmetry with active shift cells. | 1. Complete Page Header: Render '← Back' navigation link, large title 'Calendar', and description 'Calendar information provides details about the company's working schedule, holiday list, and yearly calendar.' above tab headers.<br>2. Shift Type Badge: Prominently render the green rounded pill badge '[icon] Split Shift' next to template title.<br>3. Accurate Working Days Badge: Dynamically calculate and display '5 working days a week' for 5 active days.<br>4. Action Kebab Menu: Render '⋮' menu button on the top-right of the card header for Edit, Duplicate, and Delete actions.<br>5. Clean Timing Typography: Render split shift intervals horizontally on a single line ('08:00–12:00 · 12:01–16:00') using en-dash and middle dot, followed by duration on line 2 ('7h 59m').<br>6. Neutral Borders & Subtle Styling: Shift cells styled with subtle 1px #CBD5E1 borders.<br>7. Containerized Off Cells: Render 'Off' days in full-size rounded container cards matching the shape and dimensions of shift cells. |
| **UI-DEFECT-41** | `P2 - HIGH` | Work Schedule Templates · Edit Shift Mode (/attendance/ShiftsRotation/templates/edit/...) | **Edit Shift UI & Form Field Labels Inconsistencies against Figma V2 ('EditShift' Title, 'Name/Code' Labels, Missing Code Immutability Notice & Missing Copy/Preview Actions)**<br>Exploratory testing and design verification of the Edit Shift page against the approved Figma V2 design reveals multiple severe label, typography, and functional component omissions: (1) Page Header Typo: Header renders 'EditShift' with missing whitespace between words instead of 'Edit Shift'; (2) Incorrect Form Field Labels: Field headers display generic 'Name' and 'Code' instead of Figma's enterprise labels 'Work Template Name' and 'Work Template Code'; (3) Missing Immutability Helper Notice: Under the disabled/immutable code input, Figma specifies the helper notice 'The code cannot be changed after the work template is created.', which is completely missing in the live UI; (4) Missing Header Actions: 'Work Schedule · Fixed' card omits the 'Copy first day to all working days' link and 'Preview' button; (5) Shift Type Card Icons & Subtitles: Flexible displays sun icon + 'Set required hours per day or per week' (Figma: refresh loop icon + 'Employee start at any time, ensuring that required hours are met'), and Split Shift displays '<>' code icon + 'Two or more work intervals separated by breaks' (Figma: split arrows + 'Two shifts in a day with long break in between'); (6) Dropdown Clutter: Live day rows clutter recurrence dropdowns with redundant calendar icons inside 'Every Week'. | 1. Page Title Concatenation: Page title renders 'EditShift' without a space between 'Edit' and 'Shift'.<br>2. Field Labels Incorrect: Displays abbreviated 'Name' and 'Code' instead of Figma's 'Work Template Name' and 'Work Template Code'.<br>3. Missing Code Immutability Warning: No explanatory helper text under the disabled code input ('The code cannot be changed after the work template is created.').<br>4. Missing Schedule Actions: 'Copy first day to all working days' link and 'Preview' button are absent from the Work Schedule card header.<br>5. Shift Type Icons & Copy Mismatch: Flexible displays sun icon [sun] with outdated copy, and Split Shift displays code icon [<>] with outdated copy.<br>6. Dropdown Visual Clutter: Every Week recurrence selector displays redundant internal calendar icon. | 1. Proper Page Title: Render 'Edit Shift' with standard whitespace separation and 'V1.73' version badge.<br>2. Standard Field Labels: Render 'Work Template Name' and 'Work Template Code' as specified in Figma V2.<br>3. Immutability Helper Text: Render 'The code cannot be changed after the work template is created.' under Work Template Code.<br>4. Work Schedule Header Actions: Include 'Copy first day to all working days' blue action link and 'Preview' button.<br>5. Accurate Shift Type Cards: Flexible displays refresh loop icon with 'Employee start at any time...', Split Shift displays split arrows with 'Two shifts in a day...'.<br>6. Clean Day Rows: Recurrence dropdown renders clean text 'Every Week' with chevron, without redundant calendar icons. |
| **UI-DEFECT-42** | `P2 - HIGH` | Company Calendar / Work Schedule (Version History · 'سجل الإصدارات' Localization) | **Version History ('سجل الإصدارات') Audit Trail Entries, Metadata Keys & Timestamps Completely Unlocalized in Arabic Mode**<br>On the Version History landing page (/organization/company-schedule/work-schedule/version-history), when operating in Arabic RTL mode ('سجل الإصدارات'), the entire audit trail log is rendered in hardcoded English: (1) Initial creation description renders hardcoded English 'Work template created' instead of Arabic 'تم إنشاء جدول العمل'; (2) Change event metadata keys ('Work Type:', 'Day off:', 'Timings Changed', 'Weekly hours:') bypass Arabic localization; (3) Entity names inside diff strings (e.g. shift types 'Fixed', 'Flexible' and day abbreviations 'Thu', 'Fri', 'Sat', 'Sun') remain in English; (4) Timestamp column displays English Gregorian month abbreviations ('Nov') and English period ('pm') with scrambled RTL syntax ('Nov 2026, 5:26pm 19'). | 1. Audit Log Unlocalized in Arabic UI: Even though the page title ('سجل الإصدارات') and action button ('عرض') are in Arabic, all audit log descriptions are 100% in English.<br>2. Hardcoded English Creation Event: Version 1.0 displays 'Work template created' instead of Arabic 'تم إنشاء جدول العمل'.<br>3. Unlocalized Metadata Keys & Diffs: Versions 2.0 & 3.0 display English change logs: 'Work Type: Fixed → Flexible · Day off: Thu–Sat → Sat–Sun · Timings Changed · Weekly hours: 34h → 50h'.<br>4. English Day & Shift Names: Days ('Thu', 'Fri', 'Sat', 'Sun') and shift archetypes ('Fixed', 'Flexible') are not translated in change summaries.<br>5. Date Formatting Flaw: Timestamps use English month 'Nov' and 'pm' with scrambled RTL syntax ('Nov 2026, 5:26pm 19') instead of Arabic DatePipe. | 1. Fully Localized Audit Logs: All change events must pass through Arabic translation dictionaries (e.g. 'نوع الوردية: ثابتة ← مرنة · أيام العطلة: الخميس–السبت ← السبت–الأحد · تم تعديل الأوقات · الساعات الأسبوعية: 34 س ← 50 س').<br>2. Localized Creation Event: Version 1.0 must display 'تم إنشاء جدول العمل'.<br>3. Localized Days & Shift Archetypes: Shift types ('ثابتة' / 'مرنة') and days ('الخميس', 'الجمعة', 'السبت', 'الأحد') must be translated in change logs.<br>4. Arabic DatePipe Formatting: Timestamps must use Arabic locale formatting ('19 نوفمبر 2026، 5:26 م') with proper RTL syntax. |
| **UI-DEFECT-43** | `P2 - HIGH` | Company Calendar / Work Schedule (Routing, Navigation Shell & Version History) | **Angular SPA Routing Flaw: Stacking Duplicate Page Headers & Duplicate System Version Topbars ('V1.73') on Version History Navigation (Disappears upon F5 Refresh)**<br>When navigating to the Version History screen (/organization/company-schedule/work-schedule/version-history) from the template card's three-dots action menu ('⋮' -> 'Version History'), an Angular router outlet lifecycle flaw prevents the parent Calendar view shell from unmounting. As a result, the parent 'Calendar' header (with '← Back', 'Calendar' title, subtitle, and tabs) remains permanently stuck in the DOM, while the child 'Version History' page (with breadcrumb 'Calendar / Version History', title 'Version History', and table) is rendered directly underneath. This produces double vertically stacked page titles and duplicate system topbars ('V1.73', bell icon, globe icon, avatar) on the same screen. Crucially, this defect occurs strictly during client-side SPA router navigation; performing a hard browser refresh (F5) directly on the URL correctly loads a single clean header, proving an underlying router hierarchy and component teardown failure. | 1. Stuck Parent Header: Navigating from the Calendar view card menu leaves the parent 'Calendar' header and tabs stuck at the top of the viewport.<br>2. Double Stacked Page Titles: Both 'Calendar' (Parent) and 'Version History' (Child) titles render concurrently in the same view.<br>3. Duplicate System Topbars: System version indicator 'V1.73', notification bell, language switcher globe, and user profile avatar render twice in vertical succession.<br>4. SPA Routing Inconsistency: Defect occurs on first-time client-side router navigation, but disappears after hard page reload (F5), confirming a router outlet teardown failure in Angular. | 1. Clean Component Teardown: Navigating to '/version-history' must cleanly unmount and destroy the parent Calendar header and tab container.<br>2. Single Header Shell: Version History must render as a standalone view with only its own breadcrumb and H1 title ('Version History').<br>3. Single Root Topbar: Only one system version indicator ('V1.73') and utility header bar must render at the root application layout.<br>4. Consistent Viewport State: Viewport state must be identical whether arrived at via in-app router navigation or direct URL hard refresh. |
| **UI-DEFECT-44** | `P2 - HIGH` | Company Calendar / Company Holiday List (sp.dev.zoolwork.com/organization/company-schedule/holiday-list) | **Company Holiday List Table Layout & Architecture Gaps against Figma V2 (Missing 'Duration' Column, Missing Per-Row 'Status' Badges, Missing 'Copy Previous Year' Action, and Plural Label Mismatch)**<br>Comprehensive functional and visual evaluation of the Company Holiday List against Figma specification '1 Holidays Creation (Company)' (Node 9135-104238) reveals critical structural layout omissions in the main holiday table and action bar:
1. Missing 'Duration' Column: In Figma V2, every holiday row prominently displays a calculated 'Duration' column (e.g. '1 Day', '2 Days', '3 Days'). In the live table, this column is completely omitted (only 'Name', 'Type', 'Date' exist).
2. Missing Per-Row 'Status' Column: In Figma V2, each holiday row carries an independent status badge ('Draft' or 'Published'). In the live UI, the table lacks a 'Status' column; publication status is only tracked globally as a top banner warning ('Unpublished Changes' / 'You have pending changes').
3. Missing 'Copy Previous Year' Action: In Figma V2 (Row 1 & Row 5), both the empty state landing and the populated holiday table action bar feature a primary 'Copy Previous Year' action allowing administrators to import the previous calendar year. In the live UI, this action is completely missing from both views, forcing manual re-entry.
4. Button Label Pluralization Mismatch: The empty state button is labeled 'Add Holidays' (plural), whereas Figma V2 specifies '+ Add Holiday' (singular). | 1. Live table headers are restricted to ['Name', 'Type', 'Date']; 'Duration' column is completely missing.<br>2. Table omits per-row publication 'Status' badges ('Draft' / 'Published').<br>3. 'Copy Previous Year' action button is completely absent from both empty state landing and top action bar.<br>4. Primary CTA button displays plural 'Add Holidays' instead of Figma singular '+ Add Holiday'. | 1. Table headers must conform to Figma V2: ['Holiday Name', 'Holiday Type', 'Duration', 'Dates', 'Status', Actions].<br>2. 'Duration' column must compute and display total holiday length (e.g. '1 Day', '2 Days').<br>3. 'Status' column must render individual status chips ('Draft' in neutral; 'Published' in green).<br>4. 'Copy Previous Year' action button must be rendered on empty state and top action bar.<br>5. Action button label must be singular '+ Add Holiday'. |
| **UI-DEFECT-45** | `P2 - HIGH` | Company Calendar / Company Holiday List (Row Actions & Lifecycle Permissions) | **Row Action Kebab Menu '⋮' Permanently Disabled for Past Holidays in Current Year, Completely Blocking Edit and Delete Operations without Tooltip or User Guidance**<br>In the Company Holiday List table, the action kebab menu ('⋮') is hardcoded to be disabled (disabled='', class='p-disabled') for any holiday whose start date has passed (startDate < today), via the Angular component method 'isPastHolidayInCurrentYear(a)'. As demonstrated on company Attendance 12, a holiday created for 15 Nov 2026 - 16 Nov 2026 renders with a completely disabled, unclickable kebab button, whereas a future holiday (30 Nov 2026) enables the menu. This creates a severe administrative blocker: company administrators cannot edit, view details, rectify typos, or delete past holidays created in error. Furthermore, no disabled tooltip, helper text, or visual affordance is provided to explain to the user why the action is disabled. In Figma V2 (Row 3 & Row 4), the kebab menu '⋮' remains accessible across the list for administrative maintenance with proper audit trail controls. | 1. Past holidays in the current year have their row action button permanently disabled (disabled='', class='p-disabled').<br>2. Clicking the kebab button produces no response; administrators cannot access 'Edit' or 'Delete'.<br>3. Zero tooltip, hover state, or informational banner explains why the row is locked.<br>4. Any clerical error in a past date cannot be corrected or deleted by company administrators. | 1. Kebab menu '⋮' must remain active across all holidays in accordance with Figma V2.<br>2. Clear tooltip and confirmation flow must protect historical audit trails without disabling row actions entirely. |
| **UI-DEFECT-46** | `P2 - HIGH` | Company Calendar / Company Holiday List ('Add Holidays' Creation Modal) | **Holiday Creation Modal Silent Validation Failure on Incomplete/Empty Submission (Submit Button Triggers No API Call, Zero Inline Errors, and No Toast Feedback)**<br>In the 'Add Holidays - 2026' creation modal, clicking the 'Submit' button when required fields are empty (e.g. 'Holiday Name', 'Holiday Type', 'Start Date', 'End Date') or when an extra row has been added via '+ Add Holiday' but left unfilled triggers a completely silent failure. The 'Submit' button remains visually enabled, no HTTP API request is dispatched to the backend, no red border highlights or inline error labels appear beneath invalid inputs, and no toast notification is displayed. The modal remains indefinitely open without communicating to the user what went wrong or which specific inputs need attention. | 1. Clicking 'Submit' on empty/incomplete modal produces zero visual feedback or reaction.<br>2. No red input validation borders or helper error texts appear beneath empty fields.<br>3. No toast notification or error banner is triggered.<br>4. Submit button does not disable or display a loading/invalid state. | 1. Form must validate all mandatory inputs upon submission and highlight errors with red borders and helper copy.<br>2. Multi-row empty rows must be highlighted or ignored gracefully. |
| **UI-DEFECT-47** | `P2 - HIGH` | Company Calendar / Company Holiday List (Confirmation Dialogs & Modal Copy) | **Holiday Modal & Confirmation Dialog Copy Inconsistencies against Figma V2 (Grammatical Typo: Missing Question Mark in Delete Prompt, Abbreviated Modal Titles, and Subtext Gaps)**<br>Dialog and modal copy across the holiday management lifecycle deviates from the Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238) with notable grammatical and typographical defects:
1. Delete Confirmation Prompt Missing Question Mark: In the Delete confirmation modal, the confirmation sentence reads: 'Are you sure you want to delete this holiday' with a missing question mark ('?') at the end.
2. Abbreviated Modal Title: The Delete modal title is abbreviated to 'Delete' instead of the Figma V2 title 'Delete Holiday'.
3. Publish Confirmation Title & Button Copy: In the live UI, the publish dialog is titled 'Publish Holidays' with buttons 'Cancel' and 'Confirm', whereas Figma V2 specifies title 'Publish Holiday List?' with buttons 'Cancel' and 'Publish'.
4. Add Modal Title Concatenation: Modal title is rendered as 'Add Holidays - 2026' rather than the clean Figma V2 title 'Add Holiday'. | 1. Delete confirmation prompt text lacks a question mark: 'Are you sure you want to delete this holiday'.<br>2. Delete modal header displays abbreviated 'Delete' instead of 'Delete Holiday'.<br>3. Publish modal uses title 'Publish Holidays' and action button 'Confirm'.<br>4. Creation modal title concatenates year: 'Add Holidays - 2026'. | 1. Confirmation prompt must include question mark: 'Are you sure you want to delete this holiday?'.<br>2. Modal title must be 'Delete Holiday'. |
| **UI-DEFECT-48** | `P2 - HIGH` | Company Calendar / Holiday List - Add Holidays Modal (i18n & Data Contract) | **Missing Arabic Holiday Name ('holidayName.ar') Input Field in Add Holiday Creation Modal**<br>When adding new company holidays via the Add Holidays modal in the web portal, the modal form provides only a single text field labeled 'Name' (which only serializes the English name). There is no dedicated input field, tab, or bilingual toggle for entering the Arabic holiday name ('holidayName.ar'). Consequently, holiday entries created via UI lack an Arabic name, displaying empty or falling back to raw English text when the portal is switched to Arabic RTL mode. Enterprise multi-locale compliance mandates bilingual support for Saudi/GCC labor portal requirements. | 1. Add Holidays modal provides only a single 'Name' field (mapped to English name).<br>2. Form lacks any input field or bilingual toggle for Arabic holiday name ('holidayName.ar').<br>3. Created holidays appear blank or unlocalized in Arabic portal view. | 1. Form must support bilingual entry for both English and Arabic holiday names per enterprise requirements.<br>2. In Arabic locale, an Arabic name field ('اسم العطلة') must be provided, serializing 'holidayName.ar' in the POST payload.<br>3. In English locale, either parallel dual inputs ('Name (EN)' & 'Name (AR)') or dynamic locale-aware inputs must be available. |
| **UI-DEFECT-49** | `P2 - HIGH` | Company Calendar / Holiday List - Add Holidays Modal (Form Reactivity & Validation) | **Primary 'Submit' Button Remains Enabled on Unfilled / Blank Add Holiday Form**<br>In the Add Holidays modal, the primary 'Submit' action button remains active, highlighted, and clickable immediately upon opening, even when all row fields (Name, Type, Start Date, End Date) are completely blank. Clicking 'Submit' performs no field-level error highlighting and sends empty/invalid requests. In reactive Angular forms, the submission button must strictly observe '[disabled]="form.invalid"' until all required fields pass validation. | 1. 'Submit' button is enabled by default on initial open with completely empty fields.<br>2. No reactive form validation prevents the user from clicking Submit on a blank form.<br>3. Premature clicks produce silent failures or unhandled server 400 Bad Request responses. | 1. 'Submit' button must remain disabled ('[disabled]="form.invalid"') until all required fields (Holiday Name, Holiday Type, Start Date, End Date) in all rows are validly filled.<br>2. Visual styling must display a muted disabled state (opacity 0.5, cursor: not-allowed).<br>3. Re-enable dynamically only when form validation passes. |
| **UI-DEFECT-50** | `P3 - MEDIUM` | Company Calendar / Holiday List - Past Years View (Empty State UX) | **Misleading Empty State Subtext on Historical / Past Years ("Add holidays for the selected year.")**<br>When filtering or viewing historical/past years (e.g. 2025) where no holidays are registered, the empty state displays: "No holidays added / Add holidays for the selected year." However, the system intentionally restricts and hides the "+ Add Holiday" button for past years to preserve historical attendance integrity. Directing users to "Add holidays for the selected year" when no add action is available creates confusion and user frustration. | 1. Past year empty state displays actionable directive: "Add holidays for the selected year."<br>2. The '+ Add Holiday' button is not available or disabled for past years, making the prompt contradictory and impossible to fulfill. | 1. Empty state copy for historical / past years must be purely descriptive and non-actionable.<br>2. Recommended copy: "No holidays were recorded for this year." (or "No holidays added for the selected year.") without any directive instructing the user to add holidays. |
| **UI-DEFECT-51** | `P3 - MEDIUM` | Company Calendar / Holiday List - Add Holidays Modal (Row Controls & Layout) | **Premature Remove Row Icon ('⊖') Rendered on Initial / Single Row in Add Modal**<br>In the Add Holidays modal, the initial row (Row 1) immediately displays a disabled remove row icon ('⊖') on the right. According to Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), Row 1 should not display any remove icon; the remove button should only appear when two or more rows exist (on newly added rows 'index > 0'), ensuring a clean layout and preventing confusion over whether the initial row can be deleted. | 1. Initial single row (Row 1) renders a disabled remove icon ('⊖') taking up unnecessary visual clutter.<br>2. Discrepancy against Figma V2 where Row 1 has no trailing remove button. | 1. Per Figma V2 design, the initial row (Row 1) must render cleanly without any remove button.<br>2. Remove icons ('⊖') should only appear once additional rows are appended via '+ Add Holiday' ('rows.length > 1'). |
| **UI-DEFECT-52** | `P3 - MEDIUM` | Company Calendar / Holiday List - Add Holidays Modal (Table Headers) | **Column Header Mislabeled as Generic 'Name' Instead of Figma V2 'Holiday Name'**<br>In the Add Holidays modal table, the first column header is labeled with the generic title 'Name' instead of 'Holiday Name' as specified in Figma V2 design ('1 Holidays Creation (Company)', Node 9135-104238). Furthermore, the input placeholder inside the field is 'Holiday Name', creating an inconsistent label-to-placeholder hierarchy where the placeholder is more descriptive than the column header. | 1. Column 1 header is labeled as generic 'Name'.<br>2. Inconsistent with the main Holiday List table and Figma V2 specification. | 1. Column 1 header must read 'Holiday Name' matching Figma V2 design.<br>2. Input placeholder should guide user input (e.g. 'e.g. National Day') or maintain consistent hierarchy. |
| **UI-DEFECT-53** | `P3 - MEDIUM` | Company Calendar / Holiday List - Add Holidays Modal (Dropdown Selectors) | **Holiday Type Dropdown Placeholder Displays 'Holiday Type' Instead of Figma V2 'Select Type'**<br>In the Add Holidays modal, the unselected dropdown selector in Column 2 displays placeholder text 'Holiday Type' with a dropdown arrow. Per Figma V2 design ('1 Holidays Creation (Company)', Node 9135-104238), the dropdown placeholder must be action-oriented: 'Select Type', while the column header is 'Type' (or 'Holiday Type'). Displaying 'Holiday Type' inside the dropdown box duplicates the header and deviates from the Figma component standard. | 1. Dropdown placeholder displays 'Holiday Type'.<br>2. Deviates from Figma V2 action-oriented placeholder 'Select Type'. | 1. Dropdown placeholder text must read 'Select Type' in its unselected state per Figma V2 specification.<br>2. Column header remains 'Type' or 'Holiday Type'. |
| **UI-DEFECT-54** | `P2 - HIGH` | Company Calendar / Holiday List - Add Holidays Modal (Arabic RTL Localization) | **Modal Column Headers 'Start Date' & 'End Date' Hardcoded in English in Arabic Mode**<br>When navigating the application in Arabic RTL mode, the Add Holidays modal ('إضافة عطلات - 2026') displays Column 3 and Column 4 headers hardcoded in English as 'Start Date' and 'End Date'. While the modal title, submit buttons, and first two column headers ('الاسم', 'النوع') are localized, the date headers remain in English due to hardcoded template strings rather than i18n translation tokens. | 1. Column 3 header displays English 'Start Date' in Arabic RTL mode.<br>2. Column 4 header displays English 'End Date' in Arabic RTL mode. | 1. Column 3 header must be localized to: 'تاريخ البدء' (or 'تاريخ البداية').<br>2. Column 4 header must be localized to: 'تاريخ الانتهاء' (or 'تاريخ النهاية').<br>3. Angular template must bind i18n translation keys with translate pipe. |
| **UI-DEFECT-55** | `P2 - HIGH` | Company Calendar / Holiday List - Add Holidays Modal (Datepicker Reactivity) | **End Date Fails to Auto-Populate When Start Date is Selected or Changed**<br>In the Add Holidays modal, when a user selects a Start Date (e.g. '16 Nov 2026'), the End Date field does not automatically pre-populate with the selected Start Date. Since the overwhelming majority of statutory and company holidays are single-day observances, enterprise UX patterns and Figma specifications require End Date to automatically synchronize with Start Date upon initial selection, while allowing the user to subsequently extend End Date for multi-day spans. Requiring users to open the datepicker twice for single-day holidays increases input fatigue and error rates. | 1. Selecting a Start Date leaves the End Date field completely unpopulated ('DD / MM / ...').<br>2. Changing an already selected Start Date does not update End Date, forcing redundant manual datepicker interactions. | 1. Selecting Start Date should automatically populate End Date with the same date if End Date is blank or equal to previous Start Date.<br>2. Datepicker minDate for End Date must dynamically clamp to Start Date to prevent inverted ranges. |
| **UI-DEFECT-56** | `P3 - MEDIUM` | Company Calendar / Holiday List - Toast Feedback & Copy | **Holiday Creation Toast Notification Title & Copy Mismatch against Figma V2**<br>Upon submitting valid holidays in the Add Holidays modal, the toast alert displays generic text: Title: 'Success', Body: 'Holiday List has been added successfully'. Per the approved Figma V2 design ('1 Holidays Creation (Company)', Node 9135-104238), the toast notification specification requires: Title: 'Added Successfully', Body: 'Holidays added successfully'. The current copy uses generic system defaults and grammatically incorrect singular 'Holiday List' when adding individual holidays. | 1. Toast notification title displays 'Success'.<br>2. Toast notification body displays 'Holiday List has been added successfully'. | 1. Toast title must be 'Added Successfully' per Figma V2.<br>2. Toast body must be 'Holidays added successfully' per Figma V2. |
| **UI-DEFECT-57** | `P2 - HIGH` | Company Calendar / Holiday List - Landing Table (Arabic RTL Localization) | **Holiday List Table 'Date' Column Header & Cell Formats Unlocalized in Arabic Mode**<br>On the main Holiday List landing table in Arabic RTL mode ('قائمة العطلات'), the first column header displays hardcoded English 'Date' instead of Arabic 'التاريخ'. In addition, date values inside the table cells render English Latin month abbreviations (e.g. 'Nov 2026 05') instead of properly localized Arabic month names and numerals ('05 نوفمبر 2026'). This breaks Arabic UI consistency and violates Saudi portal localization requirements. | 1. Column 1 header displays English 'Date' in Arabic RTL mode.<br>2. Date values inside table cells use English Latin month abbreviation ('Nov 2026 05') instead of Arabic localization. | 1. Table column header must display 'التاريخ' in Arabic RTL mode.<br>2. Date formatting must respect Arabic locale (e.g. '05 نوفمبر 2026' or '05/11/2026') using Angular DatePipe with Arabic locale provider. |
| **UI-DEFECT-58** | `P3 - MEDIUM` | Company Calendar / Holiday List - Publish Confirmation Dialog (Component Design) | **Extraneous 'X' (Close Icon) Implemented in 'Publish Holidays' Dialog Header Deviating from Figma V2**<br>When triggering holiday publication via the 'Publish' button on the Holiday List page, the 'Publish Holidays' confirmation dialog renders an extraneous 'X' close button in the top-right corner of the modal card. According to Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), confirmation prompts must not include an 'X' close button in the header; dismissal and action are strictly governed by the explicit 'Cancel' and 'Confirm' buttons. Adding a close button breaks design system parity and permits ambiguous dismissals without explicit confirmation. | 1. 'Publish Holidays' confirmation modal renders a redundant 'X' close icon in the top-right corner.<br>2. Inconsistent with Figma V2 specification which explicitly excludes the close icon. | 1. Remove the 'X' close button from the 'Publish Holidays' modal dialog header.<br>2. Dialog dismissal must be handled solely via 'Cancel' button or backdrop click, matching Figma V2 design system standard. |
| **UI-DEFECT-59** | `P3 - MEDIUM` | Company Calendar / Holiday List - Table Card Action Bar (Component Styling) | **Table Card '+ Add Holiday' Button Incorrectly Styled as Primary Solid Filled Button Instead of Figma V2 Ghost Link**<br>On the Company Holiday List landing page, the '+ Add Holiday' action button inside the table card header is rendered as a prominent solid blue button (class 'btn-primary' with solid background '#0066CC' and white text). Per the approved Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), table card header actions must be styled as clean text/ghost link buttons (transparent background with brand blue text '#0747A6' and plus icon). Rendering it as a solid filled button introduces visual clutter and directly competes with the primary page-level 'Publish' CTA button above it, violating design system visual hierarchy. | 1. '+ Add Holiday' button is styled as a solid blue primary button ('btn-primary') with white text.<br>2. Card-level action visually clashes with the top-level 'Publish' primary button, disrupting page hierarchy. | 1. '+ Add Holiday' must be styled as a ghost / text link action with transparent background and blue text ('color: #0747A6' / '#003882').<br>2. Maintain clear visual hierarchy: page actions = Solid Primary Button; inner card table actions = Text Link / Ghost Button. |
| **UI-DEFECT-60** | `P1 - CRITICAL` | Company Calendar / Holiday List - Edit Holiday Modal (Form Architecture & Testing Blocker) | **CRITICAL BLOCKER IN UI: Edit Holiday Modal Completely Omits English Name Input Field, Breaking Holiday Contract and Blocking Edit Flow Testing against Figma V2**<br>CRITICAL QA BLOCKER (UNABLE TO TEST EDIT FLOW): When clicking 'Edit' from the row kebab menu on any holiday entry, the 'Edit Holiday' modal renders in a broken, incomplete state: the primary English Holiday Name text input field is completely omitted and missing from the DOM next to the sun icon. Only the secondary Arabic name input (tagged with 'Arabic' prefix) is rendered. Because English Holiday Name is a mandatory domain attribute in the API contract, attempting to save modifications either sends null/empty English name (failing validation) or corrupts the record. Furthermore, users and QA engineers are completely blocked from viewing, reviewing, or editing existing English holiday names. Additionally, the modal exhibits visual discrepancies against Figma V2 (Node 9135-104238): the Holiday Type dropdown renders verbose 'Public Holiday' instead of Figma 'Public', and Date inputs use text format with embedded calendar icons instead of clean DD / MM / YYYY inputs. | 1. CRITICAL BLOCKER IN UI: QA and end-users are completely unable to test or execute the Edit Holiday workflow.<br>2. In the 'Edit Holiday' modal, the English Holiday Name input field is completely missing next to the sun icon, leaving an awkward blank gap.<br>3. Only the Arabic name input ('الإسم') is rendered with an 'Arabic' tag.<br>4. English holiday name cannot be viewed, edited, or updated.<br>5. Dropdown displays 'Public Holiday' instead of Figma V2 'Public'.<br>6. Date pickers display text strings with redundant inner calendar icons instead of Figma V2 DD / MM / YYYY layout. | 1. Edit Holiday modal must provide dual name input fields matching Figma V2 specification (Node 9135-104238):<br>   - Row 1: English Holiday Name input field (e.g. 'Founding Day') bound to 'holidayName.en'.<br>   - Row 2: Arabic Holiday Name input with 'Arabic' tag (e.g. 'الإسكان') bound to 'holidayName.ar'.<br>2. Holiday Type dropdown must display concise values per Figma V2 ('Public', 'National', 'Religious').<br>3. Date inputs must follow Figma V2 format: DD / MM / YYYY with clean borders and external calendar icon.<br>4. Saving changes must transmit updated English and Arabic names with HTTP 200/204 success, fully unblocking the Edit flow. |
| **UI-DEFECT-61** | `P3 - MEDIUM` | Company Calendar / Holiday List - Toast Notifications & Feedback | **Holiday Deletion Toast Notification Title & Copy Mismatch against Figma V2**<br>Upon confirming deletion of a holiday entry on the Company Holiday List page, the toast notification displays: Title = 'Success', Body = 'Holiday List has been deleted successfully'. Per the approved Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), the deletion toast notification requires: Title = 'Deleted Successfully', Body = 'Holidays deleted successfully'. The live copy uses generic system defaults and grammatically/semantically incorrect phrasing: phrasing it as 'Holiday List has been deleted successfully' misleads users into believing the entire annual holiday calendar list was deleted, rather than a single holiday item. | 1. Deletion toast notification title displays generic 'Success'.<br>2. Deletion toast notification body displays 'Holiday List has been deleted successfully'.<br>3. Misleading phrasing implies the entire annual calendar was wiped out rather than a single holiday record. | 1. Toast notification title must be 'Deleted Successfully' per Figma V2 design.<br>2. Toast notification body must be 'Holidays deleted successfully' per Figma V2 design.<br>3. Update toast service call to reflect accurate item deletion status. |
| **UI-DEFECT-62** | `P2 - HIGH` | Company Calendar / Holiday List - Row Action Controls & Business Rule Enforcement | **Row Action Three-Dot Menu ('⋮') Remains Enabled on Current Date Holiday (Business Rule Mandates Disabling for Past and Current Dates; Only Strictly Future Dates Permitted)**<br>On the Company Holiday List landing table, the row action three-dot menu ('⋮') remains fully enabled and clickable for holidays occurring on the current calendar date (today = '20 Nov 2026'). Per the established domain business rules, company holidays are operational attendance rules: the three-dot kebab action menu MUST be disabled for both past holidays (date < today) AND current day holidays (date == today) to preserve active operational shift integrity. Only strictly future day holidays (date > today) should have the three-dot action menu enabled. Frontend date comparison logic strictly checks 'holidayDate < today' rather than 'holidayDate <= today' (or 'isSameOrBefore(today, "day")'), allowing ongoing current-day holidays to be edited or deleted while active. | 1. Three-dot kebab menu ('⋮') is active and enabled for holidays falling on the current calendar date ('20 Nov 2026').<br>2. Users can open the kebab menu and trigger Edit or Delete operations on active ongoing holidays.<br>3. Violates the business rule requiring kebab actions to be disabled for both past and current dates. | 1. The three-dot action menu ('⋮') must be disabled whenever holiday date is on or before the current date ('holiday.startDate <= currentDate').<br>2. Three-dot menu must ONLY be enabled for strictly future holiday dates ('holiday.startDate > currentDate').<br>3. Display a disabled visual style (opacity, cursor: not-allowed) or informative tooltip explaining that past and ongoing holidays cannot be modified. |
| **UI-DEFECT-63** | `P1 - CRITICAL` | Company Calendar / Holiday List - Future Year Planning (Datepicker & Creation Controls) | **CRITICAL BLOCKER IN UI: Unable to Add Holidays for Future Years (Calendar Months / Dates Disabled in 2027+ and '+ Add Holiday' Button Missing on Future Year Landing Page)**<br>CRITICAL QA & ENTERPRISE SCHEDULING BLOCKER: When attempting to configure company holidays for future years (e.g. 2027), users and HR administrators are completely blocked by dual frontend failures:
1. Datepicker Months / Dates Disabled in Future Years: In the 'Add Holidays' modal, navigating the datepicker forward to 2027 reveals that all 12 months ('Jan' through 'Dec') are disabled and greyed out. The datepicker artificially clamps 'maxDate' to the current calendar year ('31 Dec 2026'), preventing any future date selection.
2. Missing Creation Controls on Future Year Page: When switching the main Holiday List landing page dropdown to 2027, the empty state displays 'No holidays added / Add holidays for the selected year.', but the '+ Add Holiday' button is completely missing from the DOM (Count: 0).
Business Impact: Organizations must configure statutory and company holidays for the upcoming year (Y+1 = 2027) well in advance to enable future shift rosters, work templates, rotation cycles, and employee holiday planning. While the backend .NET 9 API fully supports creating next year's calendar ('yearlyCalendar.year = Y+1', Ref: DOC-B-02), the UI completely locks out future year holiday creation. | 1. CRITICAL BLOCKER: Users are unable to add or configure holidays for future years (e.g. 2027).<br>2. Datepicker in 'Add Holidays' modal disables all 12 months in 2027, preventing date selection.<br>3. Main landing page on future year 2027 completely omits the '+ Add Holiday' button.<br>4. Zero operational pathway exists in the UI to initialize or schedule next year's holidays. | 1. Datepicker must allow selecting dates across the supported multi-year horizon (current year and upcoming planning year, Y+1 = 2027).<br>2. Main Holiday List landing page must display the '+ Add Holiday' button on future years (e.g. 2027) to allow creating and publishing upcoming annual holiday schedules.<br>3. Creation modal must dynamically adapt to the selected year context (e.g. 'Add Holidays - 2027'). |
| **UI-DEFECT-64** | `P2 - HIGH` | Company Calendar / Holiday List - Datepicker Component (Validation & minDate Constraint) | **Datepicker Fails to Disable Past Dates & Past Months in Current Year Holiday Calendar, Allowing Selection of Invalid Dates Blocked by API ('Cit.Attendance:1706')**<br>In the 'Add Holidays' modal for the current calendar year (2026), the datepicker component fails to bind a minimum selectable date ('minDate'). Consequently, all historical dates (e.g. 1 through 19 Nov 2026) and all previous months (January through October 2026) remain fully enabled, clickable, and selectable in the UI. When a user selects any past date and submits, the backend .NET 9 API strictly rejects the creation command with HTTP 400 Bad Request: 'Cit.Attendance:1706: For current year, holiday dates must be future dates.' (Ref: Suite Test Cases HC-DTO-68 & HC-BUS-19). Permitting users to pick past dates that the system prohibits creates user confusion and submission failures. The UI datepicker must default to the current date and automatically disable past dates and past months. | 1. Datepicker enables past days (1 to 19 Nov 2026) and permits backward navigation ('<') to previous months in the current year.<br>2. Users can select past dates and submit the form.<br>3. Submission triggers unhandled failure or backend HTTP 400 error 'Cit.Attendance:1706: For current year, holiday dates must be future dates.'<br>4. Frontend fails to proactively constrain user input to valid domain boundaries. | 1. Datepicker must bind '[minDate]="today"' (or current date + 1 day for strictly future dates) for current-year holiday creation.<br>2. In the calendar popup, all past dates (1 to 19 Nov) must be visually disabled (greyed out with 'p-disabled' class and cursor: not-allowed).<br>3. Backward month navigation arrow ('<') must be disabled when viewing the current month, preventing navigation to past months (Jan - Oct 2026).<br>4. Prevent users from selecting invalid historical dates before form submission. |
| **UI-DEFECT-65** | `P2 - HIGH` | Company Calendar / Holiday List — Annual Rollover & Empty State Component ('Copy Previous Year') | **Complete Omission of 'Copy Previous Year' Workflow in Holiday List: Empty State Missing Action Button, Confirmation Dialog Omitted, and Rollover Logic Unimplemented**<br>Per the approved Figma V2 specification ('1 Holidays Creation (Company)' — Node 9135-104238: 'Copy Previous Year'), when an administrator views an empty calendar year (e.g. 2027) or resets a calendar year, the empty state must provide two primary onboarding pathways: 1) A secondary action button '[Copy from Previous Year]' (or 'Copy from last year') alongside 2) The primary '[+ Add Holidays]' button, accompanied by clear guidance text: 'Add holidays manually or copy from last year. This is a one-time setup.' When clicked, the application must display a confirmation dialog ('Copy Holidays from Previous Year: This will copy all holidays from the previous year to the selected year. You can remove and modify them before publishing.') with 'Cancel' and 'Copy Holidays' actions. Confirming loads the 'Add Holidays - [Year]' creation modal pre-populated with the previous calendar year's holidays (e.g. Founding Day, Saudi Flag Day, Eid al-Fitr, National Day), allowing effortless annual holiday rollover. In the live implementation on sp.dev.zoolwork.com, this entire workflow is completely omitted from development: the empty state renders only a single '+ Add Holidays' button with generic text 'Add holidays for the selected year.', the copy button is absent, the confirmation modal is missing, and administrators are forced to re-enter all recurring annual national and religious holidays manually. | 1. Live empty state card renders only one single button: '+ Add Holidays'.<br>2. 'Copy from Previous Year' secondary action button is completely absent from the UI.<br>3. Empty state subtitle is generic: 'Add holidays for the selected year.' instead of Figma V2 copy: 'Add holidays manually or copy from last year. This is a one-time setup.'<br>4. 'Copy Holidays from Previous Year' confirmation modal is not implemented.<br>5. No automated data-mapping exists to carry forward recurring holidays into subsequent years (e.g. 2027), forcing tedious, error-prone manual re-entry. | 1. Empty state card must feature two distinct CTA buttons: secondary '[Copy from Previous Year]' and primary '[+ Add Holidays]'.<br>2. Subtitle copy must match Figma V2: 'Add holidays manually or copy from last year. This is a one-time setup.'<br>3. Clicking 'Copy from Previous Year' must launch the Figma V2 confirmation dialog: 'Copy Holidays from Previous Year / This will copy all holidays from the previous year to the selected year. You can remove and modify them before publishing.'<br>4. Confirming must open 'Add Holidays - [Year]' modal with prior year holidays pre-populated into the rows, allowing immediate verification, date adjustment, and submission. |
| **UI-DEFECT-66** | `P2 - HIGH` | Company Calendar / Holiday List — Row Action Kebab Menu & Tooltip Component ('Can't Edit & Delete Past days') | **Missing Informative Tooltip on Disabled Three-Dot Action Menu for Past and Current Date Holidays ('Only future holidays can be edited or deleted.')**<br>Per the approved Figma V2 specification ('1 Holidays Creation (Company)' — Node 9135-104238: 'Can't Edit & Delete Past days'), holiday entries whose dates have passed or are active cannot be modified or deleted to safeguard roster and payroll integrity. When an administrator hovers over the disabled row action three-dot kebab menu ('⋮') for any past holiday (e.g. Founding Day - 22 Feb 2026) or active current-day holiday, the UI must display a contextual dark tooltip popover with pointer stating: 'Only future holidays can be edited or deleted.' In the live implementation on sp.dev.zoolwork.com, although the kebab button is rendered disabled (p-disabled), the tooltip directive is completely missing from development. Hovering over or interacting with the disabled three-dot icon yields no tooltip, info menu, title attribute, or guidance, leaving administrators confused about why the action menu cannot be clicked. | 1. Hovering over the disabled three-dot menu ('⋮') on past date holidays (e.g. '02 Nov 2026 - 05 Nov 2026') renders no tooltip or popover.<br>2. No HTML title attribute or accessibility aria-description explains the disabled state.<br>3. The UI provides zero feedback to users regarding business rules preventing past/current holiday edits or deletions. | 1. In accordance with Figma V2 ('Can't Edit & Delete Past days'), hovering over the disabled three-dot icon must trigger a dark tooltip popover: 'Only future holidays can be edited or deleted.'<br>2. Tooltip must be styled per Figma design system: dark background (#172B4D / #091E42), rounded corners (4px/8px), white text (#FFFFFF), and an arrow pointer anchored to the kebab button.<br>3. Tooltip must also display for screen readers (aria-describedby) and touch/keyboard focus. |
| **UI-DEFECT-67** | `P2 - HIGH` | Company Calendar / Holiday List — Add Holidays Modal ('Remove Holiday' Row Deletion Flow) | **Complete Omission of 'Remove Holiday' Confirmation Dialog and Success Toast Feedback in Creation Modal: Rows Deleted Silently Without User Protection or Feedback**<br>Per the approved Figma V2 specification ('1 Holidays Creation (Company)' — Node 9135-104238: 'Remove Holiday'), removing a holiday row in the 'Add Holidays' modal is a guarded multi-step interaction designed to prevent accidental data loss. When an administrator clicks the remove icon ('⊖') on any holiday row (e.g. Founding Day, Eid al-Fitr), the UI must display a dedicated confirmation modal titled 'Remove' featuring a warning icon, explicit question copy 'Are you sure you want to remove this holiday?', and two actions: 'Cancel' (secondary) and 'Remove' (primary destructive orange/red). Upon user confirmation, the selected row must be removed from the modal table, and a green success toast notification ('Removed Successfully / Holidays removed successfully') must be displayed in the upper right. In the live portal on sp.dev.zoolwork.com, this entire guarded removal workflow is completely omitted: clicking the remove icon immediately deletes the row in memory with zero confirmation, no warning dialog appears, no success toast is triggered, and accidental clicks permanently wipe out user row input with no undo capability. | 1. Clicking the '-' remove icon on any row in the Add Holidays modal deletes the row immediately without prompting for confirmation.<br>2. Dedicated confirmation modal ('Remove / Are you sure you want to remove this holiday?') is completely missing from development.<br>3. No feedback toast notification ('Removed Successfully / Holidays removed successfully') appears after row deletion.<br>4. Accidental clicks permanently destroy populated row inputs with no recovery mechanism. | 1. Clicking the '-' remove icon must launch the Figma V2 confirmation dialog: 'Remove / Are you sure you want to remove this holiday?' with [Cancel] and destructive [Remove] buttons.<br>2. Upon confirming removal, the target row must be removed from the table while keeping the modal open.<br>3. A green success toast notification must display: 'Removed Successfully / Holidays removed successfully'. |
| **UI-DEFECT-68** | `P3 - MEDIUM` | Configuration / Holidays — Location Filter Dropdown Component ('Location' vs 'All Locations') | **Location Filter Dropdown Placeholder / Default Label Mislabeled as 'All Locations' Instead of Figma V2 Specification 'Location'**<br>On the Configuration > Holidays landing page (List of Holiday Plans), administrators configure and view location-specific holiday plans. In the approved Figma V2 design specification ('2 Holidays Creation (Location)' — Node 9135-104238), the location filter dropdown component above the table card is labeled and placeholder-texted concisely as 'Location' with a standard dropdown chevron. In the live implementation on sp.dev.zoolwork.com, the dropdown is mislabeled as 'All Locations'. While 'All Locations' represents the default filter scope, displaying it as the default control label deviates from the approved design system naming convention, creates inconsistency with other single-select filter components, and clutters the interface. | 1. In Configuration > Holidays ('List of Holiday Plans'), the filter dropdown displays default label 'All Locations'.<br>2. Discrepancy against Figma V2 where the component is explicitly specified with label/placeholder 'Location'. | 1. The dropdown component default label / placeholder must strictly match Figma V2 design specification: 'Location'.<br>2. In Arabic locale, the placeholder must translate to 'الموقع' ('Location') rather than 'جميع المواقع' ('All Locations'). |
| **UI-DEFECT-69** | `P3 - MEDIUM` | Configuration / Holidays — Location Holiday Plan Details ('Inherited from Company' Status Tag / Pill Component) | **'Inherited from Company' Tag / Badge Styling Discrepancy: Boxy Rectangle (border-radius: 4px) Instead of Figma V2 Rounded Capsule Pill (border-radius: 9999px)**<br>On the Location Holiday Plan Details page (and the List of Holiday Plans table), location-specific holiday plans that inherit from the company master schedule display an 'Inherited from Company' status tag next to the location name header (e.g. 'Holidays — Attendance 12 HQ'). In the approved Figma V2 design specification ('2 Holidays Creation (Location)' — Node 9135-104238), this status tag is explicitly designed as a fully rounded capsule pill: 'border-radius: 9999px' (or '50rem') producing smooth semi-circular end caps, framed by a distinct thin 1px blue outline border ('#4C9AFF' / '#0747A6') with symmetrical horizontal padding ('padding: 2px 10px'). In the live implementation on sp.dev.zoolwork.com, the tag renders as a standard boxy Bootstrap-style badge with 'border-radius: 4px' (flat vertical side edges), a faint background fill, cramped padding, and no crisp outline stroke, breaking design system fidelity. | 1. The 'Inherited from Company' tag renders with boxy rounded corners (border-radius: 4px) and flat vertical edges.<br>2. Faint background fill with negligible or absent border stroke.<br>3. Cramped padding violating design system status pill token. | 1. Tag must be styled as a full capsule pill using 'border-radius: 9999px' (or '50rem') with completely circular end caps.<br>2. Distinct 1px solid blue border stroke ('#4C9AFF' or '#0747A6') on transparent / faint blue background.<br>3. Symmetrical horizontal padding ('2px 10px') and 11px medium typography. |
| **UI-DEFECT-70** | `P3 - MEDIUM` | Configuration / Holidays — Location Holiday Plan Details ('Customise Location Holidays' Confirmation Dialog) | **'Customise Location Holidays' Confirmation Dialog Formatting & Spelling Inconsistency: Missing Paragraph Break and CTA Button Spelling Clash ('Customize' vs 'Customise')**<br>On the Location Holiday Plan Details page, clicking 'Customise' on an inherited location plan displays the 'Customise Location Holidays' confirmation dialog. In the approved Figma V2 design specification ('2 Holidays Creation (Location)' — Node 9135-104238), the dialog body copy is formatted into two distinct, separated paragraphs: 1) 'This will make this location independent from the company holiday calendar.' followed by a paragraph line break, and 2) 'Future company updates will not automatically apply here.' Furthermore, both the dialog title and the primary CTA button consistently use British spelling: 'Customise'. In the live implementation on sp.dev.zoolwork.com: 1) The body text is collapsed into a single continuous, unbroken 3-line block without the paragraph break, and 2) The primary CTA button is labeled with American spelling 'Customize' (with a 'z'), directly contradicting the modal title 'Customise Location Holidays' (with an 's') and Figma V2. | 1. Dialog body text runs together in one single unbroken paragraph without the required line/paragraph break before 'Future company updates...'.<br>2. Primary action button is labeled 'Customize' (American spelling with 'z'), conflicting with the modal title 'Customise Location Holidays' (with 's') and Figma V2.<br>3. Dialog displays an info icon '(i)' instead of the warning/alert icon '(!)' specified in Figma V2. | 1. Dialog body copy must be formatted into two distinct paragraphs with vertical line separation: Paragraph 1 ('This will make this location independent from the company holiday calendar.') and Paragraph 2 ('Future company updates will not automatically apply here.').<br>2. Primary CTA button must be spelled 'Customise' with an 's' to match the modal title and Figma V2 design specification.<br>3. Modal icon should display the warning notice circle '(!)' per Figma V2. |
| **UI-DEFECT-71** | `P1 - CRITICAL` | Configuration / Holidays — Location Customized Holiday Plan ('Add Holidays' Modal Submission Blocker) | **CRITICAL TESTING BLOCKER: Inability to Add Holidays to Customized Location Calendar ('Submit' Button Unresponsive / Fails to Process Submission)**<br>On the Location Holiday Plan Details page (sp.dev.zoolwork.com/attendance/Configuration/holidays/{calendarId}) for a customized location plan ('Customized by Location'), administrators attempt to add location-specific holidays via the '+ Add Holiday' modal. In the live portal, clicking the 'Submit' button produces no action: the button is completely unresponsive or fails silently without triggering the PATCH command to /api/companies/{companyId}/holidaylist/{id}/{year}?locationId=... or displaying any user feedback. Furthermore, if fields are unfilled or partially filled, the button remains styled in an active/enabled blue state with zero inline validation messages (no red text, no invalid input styling). This issue is a critical functional blocker: QA and HR administrators are completely blocked from adding holidays to customized location schedules, preventing verification of the location holiday creation, edit, and deletion flows against the Figma V2 specification ('2 Holidays Creation (Location)'). | 1. CRITICAL BLOCKER: Clicking the 'Submit' button in the 'Add Holidays - 2026' modal on a customized location plan does not execute submission; the button is unresponsive.<br>2. No network request is dispatched or unhandled failure occurs, leaving the modal stuck open.<br>3. Silent validation failure: When fields are unfilled/invalid, the button remains visually enabled without displaying inline field errors or guidance.<br>4. QA testing for Location Holiday creation, edit, and publication workflows is completely blocked. | 1. Clicking 'Submit' on a valid form must dispatch the PATCH command to update the location holiday calendar and successfully persist the new holiday.<br>2. Upon successful submission, the modal must close and display a green success toast: 'Added Successfully / Holidays added successfully' per Figma V2.<br>3. If any required field is empty, the button must either be disabled or clicking it must immediately highlight required fields with red validation messages ('Holiday Name is required', 'Please select a Holiday Type').<br>4. Fully unblock testing of location holiday workflows. |
| **UI-DEFECT-72** | `P2 - HIGH` | Attendance Policy — Overtime Policy (Create / Edit Drawer) | **Overtime Policy: Form Design Discrepancies (Free Text Multipliers, Missing Holiday Row, Missing Calculation Info Card, Missing Arabic Placeholder, & Split Radio Labels)**<br>In the Create Overtime Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), deep design fidelity comparison against approved Figma V2 specification (Node 500-53768) reveals six major discrepancies: 1. Multiplier Controls: 'Working day' and 'Day Off' are implemented as free text/number inputs prefilled with '1.5' and a static 'x' suffix tag, instead of Figma-specified rate multiplier dropdowns ('Select v' offering 1x, 1.5x, 2x) to enforce valid rates. 2. Missing Holiday Multiplier Row: In Figma, Calculation formula specifies three distinct rows ('Working day', 'Day Off', and 'Holiday'). In the live UI, the 'Holiday' multiplier row is completely omitted / missing. 3. Missing Calculation Informational Callout Card: Figma specifies an informative callout box below the formula ('More about overtime calculation' displaying formula 'Overtime = No. of overtime hrs * [Total cost per hr + (Overtime multiple * hour base cost)]' with an SAR calculation example). This entire card is omitted in live UI. 4. Missing Arabic Placeholder: The Arabic secondary policy name input is blank and missing the Figma-specified placeholder 'الإسكان'. 5. Radio Option Layout & Typography: In Figma, radio options feature inline formatting (bold title followed immediately by explanation on the same line: 'All Extra Hrs: All extra hours beyond shifts are overtime.'). Live UI breaks each option into two distinct vertical lines, creating excessive vertical bloat. 6. Title Casing Mismatch: Live UI renders 'Day off' (lowercase 'off') instead of Figma's 'Day Off'. | 1. Calculation formula multipliers implemented as free text inputs prefilled with '1.5' & static 'x' tag instead of dropdown selectors.<br>2. 'Holiday' multiplier row is completely missing from the Calculation formula section.<br>3. Informative callout card 'More about overtime calculation' (with formula & SAR example) is omitted.<br>4. Arabic policy name input is completely blank with zero placeholder text (missing 'الإسكان').<br>5. Radio button options are split into two vertical lines with redundant bold headers instead of inline flowing sentences.<br>6. Label renders 'Day off' (lowercase) instead of 'Day Off'. | 1. Calculation formula multipliers must be implemented as dropdown selectors ('Select v' with 1x, 1.5x, 2x) per Figma V2.<br>2. Calculation formula must include all 3 rows: 'Working day', 'Day Off', and 'Holiday'.<br>3. Form must include the 'More about overtime calculation' callout card displaying the overtime formula and SAR example below the formula rows.<br>4. Arabic policy name field must display the placeholder 'الإسكان'.<br>5. Radio button labels must be concise inline sentences: bold title followed by description on the same line.<br>6. Field label must match Figma title casing: 'Day Off'. |
| **UI-DEFECT-73** | `P2 - HIGH` | Attendance Policy — Grace Period Policy (Create / Edit Drawer) | **Grace Period Policy: Deviation Controls Implemented as Dropdowns & Complete Omission of '+ Add Leave' Multi-Tier Allocation**<br>In the Grace Period Policy creation drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), administrators configure deviation thresholds and leave deductions. In the approved Figma V2 specification (Node 500-53768), 'Late check-in' and 'Early check-out' are designed as numeric text inputs with placeholder '[ e.g. 15 ] Mins' allowing flexible threshold minutes. In the live portal, they are incorrectly implemented as dropdown selectors ('Select v'). Furthermore, under 'Deduct day(s) from leave balance in the following orders', Figma provides a prominent '+ Add Leave' button allowing administrators to establish cascading multi-tier leave balance deductions (e.g. 1st Annual Leave, 2nd Casual Leave) before falling back to unpaid Absent. In the live UI, the '+ Add Leave' action is completely omitted, forcing a single hardcoded leave type, and fields default to hardcoded values ('Weekly' and '0') rather than selectable options. | 1. 'Late check-in' and 'Early check-out' are implemented as dropdown selects instead of flexible numeric text inputs with 'Mins' suffix.<br>2. Complete omission of '+ Add Leave' button, restricting administrators to a single leave deduction rule and preventing multi-tier leave balance allocation.<br>3. Hardcoded defaults ('Weekly', '0') applied without user selection. | 1. Late check-in and Early check-out must be numeric text inputs with placeholder '[ e.g. 15 ] Mins' per Figma V2.<br>2. A '+ Add Leave' button must be implemented under leave deduction order, enabling sequential deduction tiers before fallback to Absent.<br>3. Frequency selector ('times per') must offer clean options (Weekly, Bi-Weekly, Monthly) via dropdown. |
| **UI-DEFECT-74** | `P2 - HIGH` | Attendance Policy — Break Policy (Container Card & Layout) | **Break Policy: Breaks Section Container Card Border & Horizontal Divider Line Omitted from Live UI**<br>In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the Breaks configuration section lacks the structural card container border and visual division specified in Figma V2 (Node 500-53768). In Figma, the entire breaks area is wrapped in a dedicated, rounded card container (border: 1px solid #E4E7EC, border-radius: 8px) and a full-width horizontal divider line (<hr>) separates the break list from the Total Duration calculation footer. In the live portal, the enclosing card border is missing (elements sit bare directly on the white drawer canvas) and the horizontal divider line is completely omitted, leaving awkward empty whitespace. | 1. Breaks section lacks the enclosing rounded card border container; elements sit bare on the canvas.<br>2. Horizontal divider line separating '+ Add Break' from Total Duration is completely missing. | 1. Entire Breaks section must be enclosed in a rounded container card (#E4E7EC, 8px radius) per Figma V2.<br>2. A clean horizontal divider line must separate the break entries from the total duration footer. |
| **UI-DEFECT-75** | `P2 - HIGH` | Attendance Policy — Global (Overtime, Grace Period, & Break Modals) | **Global Policy Modals: Silent Validation Failure on Incomplete Rules & Missing Inline Field Error Highlighting**<br>Across all three Attendance Policy creation drawers (Overtime, Grace Period, and Break), form validation behavior fails to meet enterprise design standards and Figma specifications. When a user clicks the primary 'Create' button without entering a Policy Name, the portal displays only a transient floating toast in the top-right corner ('Error / Please enter a policy name'). Critically, the Policy Name input field receives zero inline visual feedback: no red border highlight, no border color state change, and no red helper text ('Policy Name is required'). Even worse, when required sub-rules (such as calculation formula multipliers, deviation rules, or break durations) are left unconfigured or cleared, clicking 'Create' produces ZERO response: no toast appears, no inline error is shown, and no API request is dispatched, leading users to believe the button has frozen or crashed. | 1. Missing inline error styling (no red border, no red helper message) on Policy Name and required inputs upon validation failure.<br>2. Incomplete sub-rules cause silent validation failure where clicking 'Create' produces zero feedback or request dispatch.<br>3. Form validation relies exclusively on a transient toast that disappears after 3 seconds, leaving no persistent error context. | 1. When validation fails, invalid/required fields must receive red border outlines (#DE350B) and persistent inline helper text (e.g. 'Policy Name is required').<br>2. Sub-rule validation must provide explicit inline error guidance rather than failing silently.<br>3. 'Create' button should either remain disabled until mandatory inputs are satisfied or provide comprehensive field-level error messages upon click. |
| **UI-DEFECT-76** | `P3 - MEDIUM` | Attendance Policy — Policy Landing Table Card Headers | **Policy List Table Card Header CTA Mislabeled ('Create' vs 'Create Policy') & Tab Header Capitalization Inconsistency**<br>On the Policy landing page (sp.dev.zoolwork.com/attendance/Configuration/policy) across all three policy tabs (Overtime, Grace Period, Break), the primary action button on empty states and table card headers is labeled simply 'Create'. In approved Figma V2 (Node 500-53768), the primary CTA is explicitly labeled 'Create Policy'. Furthermore, Figma V2 exhibits inconsistent title casing across the three tab table headers ('Overtime Policy list' vs 'Grace period Policy list' vs 'Break Policy List'). Both the live UI and specifications require standardization to clear, professional title casing ('Create Policy' and 'Overtime Policy List', 'Grace Period Policy List', 'Break Policy List'). | 1. Primary button is mislabeled 'Create' instead of 'Create Policy' across all policy list headers.<br>2. Title casing inconsistencies across tab headers in Figma specifications ('Overtime Policy list' vs 'Grace period Policy list' vs 'Break Policy List'). | 1. Primary action button on table headers must be labeled 'Create Policy' per Figma V2 specifications.<br>2. Standardize tab table header titles to uniform Title Case: 'Overtime Policy List', 'Grace Period Policy List', 'Break Policy List'. |
| **UI-DEFECT-77** | `P2 - HIGH` | Attendance Policy — Break Policy (Arabic Localization & Toast) | **Create Break Policy Drawer & Validation Toast Completely Unlocalized in Arabic Mode**<br>When the portal is switched to Arabic locale (ar), the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy) exhibits severe localization breakdowns. While the outer page tabs and bottom buttons ('إنشاء', 'إلغاء') are in Arabic, virtually the entire drawer content remains hardcoded in English: 1. Drawer Header: 'Create Break Policy' (unlocalized; expected 'إنشاء سياسة استراحة'). 2. Field & Section Labels: 'Policy Name' (expected 'اسم السياسة') and 'Breaks' (expected 'فترات الاستراحة'). 3. Table Column Headers: 'Name', 'Type', 'Duration' (expected 'الاسم', 'النوع', 'المدة'). 4. Action Link: 'Add Break +' (expected '+ إضافة استراحة'). 5. Calculation Summary: 'Total Duration' (expected 'إجمالي المدة') and duration units 'Mins 30' / 'Mins 0' (expected '30 دقيقة' / '0 دقيقة'). 6. Validation Toast Notification: Upon clicking 'إنشاء' with an empty policy name, the floating toast displays an Arabic title 'خطأ' but an unlocalized English body 'Please enter a policy name' (expected 'يرجى إدخال اسم السياسة'). | 1. Drawer header 'Create Break Policy' remains in English in Arabic locale.<br>2. Field and section labels ('Policy Name', 'Breaks') are rendered in English.<br>3. Break table column headers ('Name', 'Type', 'Duration') are unlocalized.<br>4. Primary action text 'Add Break +' is displayed in English.<br>5. Summary label 'Total Duration' and unit strings ('Mins 30', 'Mins 0') are unlocalized in English.<br>6. Validation error toast has an Arabic title ('خطأ') but hardcoded English message body ('Please enter a policy name'). | 1. Drawer header must be localized to 'إنشاء سياسة استراحة' in Arabic mode.<br>2. Field and section labels must be translated to 'اسم السياسة' and 'فترات الاستراحة'.<br>3. Table headers must be translated to 'الاسم', 'النوع', and 'المدة'.<br>4. Action link must be localized to '+ إضافة استراحة'.<br>5. Summary label and units must be localized to 'إجمالي المدة' and '30 دقيقة' / '0 دقيقة'.<br>6. Validation toast message body must be fully localized: 'يرجى إدخال اسم السياسة'. |
| **UI-DEFECT-78** | `P2 - HIGH` | Attendance Policy — Break Policy (Default State & Validation) | **Create Break Policy: Break Type ('Paid') and Duration ('30 Mins') Dropdowns Prematurely Pre-selected by Default Instead of Unselected Placeholder State ('Select ∨')**<br>In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the initial state of the break configuration row violates Figma V2 design specifications and enterprise form standards. Upon opening the drawer, Break Type is prematurely pre-selected to 'Paid', Duration is pre-selected to '30 Mins', and Break Name is pre-filled with 'Lunch Break'. In the approved Figma V2 specification (Node 500-53768), Break Type must display an unselected placeholder 'Select ∨' requiring deliberate administrator interaction, Break Duration must display an unselected numeric input with placeholder '[ e.g. 30 ] [ mins ]', and Break Name must be empty. Defaulting to 'Paid' and '30 Mins' introduces significant payroll risk: administrators may unintentionally create paid break entitlements that incur employer payroll obligations without explicit selection. Furthermore, pre-selecting values bypasses form validation rules that should verify mandatory selection of break attributes. | 1. Break Type dropdown is prematurely pre-selected to 'Paid' by default upon drawer opening.<br>2. Break Duration dropdown is prematurely pre-selected to '30 Mins' by default.<br>3. Break Name input is pre-filled with 'Lunch Break' instead of displaying an empty placeholder.<br>4. Form defaults bypass required selection validation and risk accidental creation of unauthorized paid breaks. | 1. Break Type dropdown must display the clean, unselected placeholder 'Select ∨' per Figma V2.<br>2. Break Duration must display an unselected numeric input with placeholder '[ e.g. 30 ]' and unit badge '[ mins ]'.<br>3. Break Name input must be empty initially, allowing users to enter custom break names.<br>4. User must actively click the dropdown to select a break type (Paid or Unpaid). |
| **UI-DEFECT-79** | `P1 - CRITICAL` | Attendance Policy — Break Policy (Calculation Engine) | **Break Policy: Total Duration Calculation Engine Failure (Displays '0 Mins' Despite Configured Break Durations)**<br>In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the calculation engine for Total Duration fails to sum active break row durations. When an administrator configures a break duration (e.g. Row 1 with 30 Mins), the 'Total Duration' field fails to recalculate dynamically and remains stuck displaying '0 Mins'. In Figma V2 (Node 500-53768), Total Duration must dynamically sum all configured break durations in real time (e.g. 30 Mins). This is a critical functional state management defect in the Angular component's reactive FormArray valueChanges subscription. | 1. 'Total Duration' displays '0 Mins' even when Break Row 1 duration is set to '30 Mins'.<br>2. Real-time duration summation fails to execute upon selecting or modifying break durations. | 1. 'Total Duration' must dynamically sum and display the total duration across all active break rows (e.g. '30 Mins') per Figma V2.<br>2. Real-time updates must trigger on duration input change. |
| **UI-DEFECT-80** | `P2 - HIGH` | Attendance Policy — Break Policy (Duration Control & Row Actions) | **Break Policy: Duration Control Restricted to Rigid 15-Minute Dropdown Instead of Flexible Numeric Input with Unit Badge ('mins')**<br>In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the Break Duration input control deviates from approved Figma V2 specifications (Node 500-53768). In Figma, Break Duration is specified as a flexible numeric text input with placeholder '[ e.g. 30 ]' and an attached unit badge '[ mins ]', supporting any custom duration required by company policy (e.g. 10, 20, 25, 45, 60 mins). In the live portal, it is implemented as a rigid dropdown selector ('30 Mins v') with fixed 15-minute presets, preventing granular break durations like 10-minute prayer breaks or 20-minute rest intervals. Additionally, on mandatory Row 1, a disabled delete row icon ('-') is prematurely rendered (in Figma, Row 1 has no delete icon; '-' appears only dynamically on Row 2+). | 1. Break Duration is restricted to a rigid dropdown selector with 15-minute presets instead of a numeric text input with 'mins' suffix badge.<br>2. Mandatory Row 1 prematurely displays a disabled delete row icon ('-'). | 1. Break Duration must be implemented as a numeric text input with placeholder '[ e.g. 30 ]' and unit suffix badge '[ mins ]' per Figma V2.<br>2. Row 1 must have no delete icon; '-' must only appear on Row 2+. |
| **UI-DEFECT-81** | `P3 - MEDIUM` | Attendance Policy — Global (Creation Toast Notification Copy & Icon) | **Attendance Policy Creation Toast Notification Copy, Dynamic Policy Name Interpolation, & Icon Mismatch vs Approved Figma V2 Design**<br>Upon successfully creating a policy across Attendance Policy tabs (Break, Overtime, Grace Period) at sp.dev.zoolwork.com/attendance/Configuration/policy, the top-right green success toast notification displays three discrepancies against Figma V2 specifications (Node 500-53768): 1. Toast Title: In the live portal, the title is a generic static label 'Success'. In Figma, the title is descriptive and module-specific: 'Break Created Successfully' (or 'Overtime Created Successfully', 'Grace Period Created Successfully'). 2. Message Body & Dynamic Interpolation: In the live UI, the message is a static lowercase sentence 'Break policy created' that completely ignores the user's entered policy name. In Figma, the toast dynamically interpolates the created policy's name: '{policy_name} created successfully' (e.g. 'Production break created successfully'). 3. Leading Icon: Live UI renders an exclamation mark inside a circle (!), which denotes an alert/warning rather than success. Figma specifies a clean green circular checkmark (✓). | 1. Toast title displays generic static text 'Success' instead of 'Break Created Successfully'.<br>2. Toast message body displays static 'Break policy created' without dynamic policy name interpolation.<br>3. Leading icon is an exclamation circle (!) rather than a success checkmark (✓). | 1. Toast title must be module-specific Title Case: 'Break Created Successfully' (or Overtime / Grace Period) per Figma V2.<br>2. Toast message body must dynamically interpolate the created policy name: '{policy_name} created successfully' (e.g. 'Production break created successfully').<br>3. Leading icon must be a green circular checkmark (✓). |
| **UI-DEFECT-82** | `P2 - HIGH` | Attendance Policy — Break (Break Rules Badge Color Scheme & Pill Styling) | **Break Policy List Table 'Break Rules' Badges Rendered in Purple/Violet Instead of Approved Figma V2 Primary Blue for Paid Breaks**<br>In the Break Policy List table (sp.dev.zoolwork.com/attendance/Configuration/policy, Break tab), the 'Break Rules' column displays rule pills for each configured break within a policy. When comparing the live portal against approved Figma V2 specifications (V2_Scheduler & Policy - Node 500-53768), multiple design-fidelity discrepancies exist: 1. Color Token & Semantic Inconsistency: In Figma, Paid breaks (e.g. 'Lunch: 30 Mins (Paid)') are strictly specified with a Primary Blue color theme (Background: #EFF8FF, Border: #B2DDFF, Text: #175CD3), while Unpaid breaks (e.g. 'Tea: 15 Mins (Unpaid)') use a Neutral Slate/Grey theme (Background: #F2F4F7, Border: #EAECF0, Text: #344054). In the live portal, Paid breaks are rendered in an unauthorized Purple/Violet theme (Background: #F9F5FF, Border: #D6BBFB, Text: #6941C6), violating the design system's status token palette. 2. Badge Padding & Spacing: Badges in the live UI exhibit overly compressed vertical padding (2px vs Figma 6px) and tight horizontal gaps (4px vs Figma 8px), resulting in cramped text and crowded wrapping when multiple breaks are assigned. 3. Visual Hierarchy: The dual-tone system (Blue for Paid, Grey for Unpaid) is broken, confusing HR administrators reviewing policy structures at a glance. | 1. Paid break pills are rendered in Purple/Violet (text #6941C6, border #D6BBFB, bg #F9F5FF) instead of Primary Blue.<br>2. Badge padding is cramped (approx 2px 8px vs Figma 6px 12px) with tight spacing between consecutive pills.<br>3. Visual contrast between Paid and Unpaid break rules fails to conform to Figma's dual-tone status system. | 1. Paid break badges must strictly render with Figma V2 Primary Blue tokens: Background #EFF8FF, Border 1px solid #B2DDFF, Text color #175CD3 (or #0066FF).<br>2. Unpaid break badges must render with Neutral Slate tokens: Background #F2F4F7, Border 1px solid #EAECF0, Text color #344054.<br>3. Badge dimensions must maintain 6px 12px padding, 9999px rounded pill radius, and 8px horizontal gap between adjacent break pills. |
| **UI-DEFECT-83** | `P2 - HIGH` | Attendance Policy — Break (Arabic Localization & Landing Page Table) | **Break Policy Landing Page Table Card Header, Column Headers, CTA Button, & Duration Units Completely Unlocalized in Arabic Mode**<br>When viewing the Break Policy Landing Page table at sp.dev.zoolwork.com/attendance/Configuration/policy in Arabic RTL mode, major interface elements fail to localize and remain hardcoded in English: 1. Primary Action CTA Button: The blue button displays English 'Create Policy' instead of Arabic 'إنشاء سياسة' (or 'إنشاء سياسة استراحة'). 2. Card Header Title: The section title displays English 'Break Policy List' instead of Arabic 'قائمة سياسات الاستراحة'. 3. Table Column Headers: While the first column 'الاسم' (Name) is localized, the remaining two column headers are in English: 'Break Rules' (should be 'قواعد الاستراحة') and 'Total Durations' (should be 'إجمالي المدة'). 4. Duration Cell Formatting: Under 'Total Durations', durations render with the English token 'Mins' in reversed order ('Mins 45', 'Mins 60') instead of localized Arabic '45 دقيقة' / '60 دقيقة'. 5. Break Rules Badge Units: Inside the break rule pills, durations retain English 'Mins' (e.g. '(مدفوعة) policy: 15 Mins') instead of Arabic 'دقيقة'. | 1. Primary CTA button displays English text 'Create Policy' instead of Arabic 'إنشاء سياسة'.<br>2. Table card header title displays English text 'Break Policy List' instead of Arabic 'قائمة سياسات الاستراحة'.<br>3. Table headers 'Break Rules' and 'Total Durations' remain hardcoded in English instead of 'قواعد الاستراحة' and 'إجمالي المدة'.<br>4. Total Durations table cells render English string 'Mins 45' and 'Mins 60' with reversed numeral order instead of Arabic '45 دقيقة' and '60 دقيقة'.<br>5. Break Rules pills retain English token 'Mins' (e.g., '(مدفوعة) policy: 15 Mins') instead of Arabic 'دقيقة'. | 1. Primary CTA button must be localized to Arabic: 'إنشاء سياسة' (or 'إنشاء سياسة استراحة').<br>2. Card header title must be localized to Arabic: 'قائمة سياسات الاستراحة'.<br>3. All table headers must be localized to Arabic: 'الاسم' (Name), 'قواعد الاستراحة' (Break Rules), and 'إجمالي المدة' (Total Duration).<br>4. Duration cells and badge duration tokens must render localized Arabic unit 'دقيقة' with proper RTL numeral order (e.g., '45 دقيقة', '15 دقيقة'). |
| **UI-DEFECT-84** | `P3 - MEDIUM` | Attendance Policy — Global (Edit Policy Toast Notification Copy & Action State) | **Attendance Policy Edit Flow Toast Notification Copy, Lifecycle Action State, & Icon Mismatch vs Approved Figma V2 (Displays 'Break policy created' Instead of 'Break Edited Successfully')**<br>Upon successfully updating/editing an existing Attendance Policy (such as adding a break rule to an existing Break Policy) at sp.dev.zoolwork.com/attendance/Configuration/policy, the top-right green success toast notification displays three critical discrepancies against approved Figma V2 specifications (Node 500-53768): 1. Action & Title Mismatch: The live UI displays a generic static title 'Success' and erroneously displays 'Break policy created' in the body text—falsely informing the user that a new policy was created instead of acknowledging that an existing policy was updated/edited. In Figma, the toast title is specifically 'Break Edited Successfully' (or 'Overtime Edited Successfully', 'Grace Period Edited Successfully'). 2. Dynamic Policy Name Interpolation: Live UI shows static lowercase text 'Break policy created', failing to dynamically interpolate the edited policy name. In Figma, the message dynamically reads '{policy_name} edited successfully' (e.g. 'Production break edited successfully'). 3. Leading Icon: Live UI renders an alert exclamation mark inside a circle (!), whereas Figma specifies an affirmative circular green checkmark (✓). | 1. Toast title displays generic static label 'Success' instead of 'Break Edited Successfully'.<br>2. Toast body displays erroneous lifecycle action 'Break policy created' on an Edit operation, failing to indicate the policy was edited and ignoring dynamic policy name interpolation.<br>3. Leading icon is an exclamation circle (!) rather than a success checkmark (✓). | 1. Toast title must be module-specific Title Case: 'Break Edited Successfully' (or Overtime / Grace Period) per Figma V2.<br>2. Toast message body must confirm edit action with dynamic policy name: '{policy_name} edited successfully' (e.g. 'Production break edited successfully').<br>3. Leading icon must be a green circular checkmark (✓). |
| **UI-DEFECT-85** | `P1 - CRITICAL` | Attendance Policy — API / Backend Ledger (Policy Mutation, State Deactivation & Deletion Blocker) | **Backend Policy Mutation Fails to Deactivate Previous Ledger (isActive Remains True on Edit), Generating Duplicate Active Policies & Causing HTTP Error on Policy Removal**<br>A critical data integrity and backend ledger failure was identified during Attendance Policy edit and deletion operations at sp.dev.zoolwork.com/attendance/Configuration/policy: 1. Ledger Mutation Flaw: When an existing policy (e.g. 'Break policy') is updated/edited, the backend executes a 'CREATE' methodology instead of an in-place mutation or immutable ledger versioning with proper deactivation. 2. Missing Deactivation (isActive Remains True): The existing/historical policy ledger record is NOT set to 'isActive: false'; instead, both the old record (45 Mins duration) and the new record (90 Mins duration) remain flagged as 'isActive: true' under the identical tenant and policy name. 3. Duplicate Entities in GET Query: When GET /attpolicies?state=active is fetched, the query returns multiple conflicting active records for the same policy, causing duplicate rows in the UI table. 4. Policy Removal Blocker: When attempting to remove/delete or confirm deactivation of the policy, the backend encounters ambiguity or unhandled foreign key constraints and fails with an HTTP error (visible as red failed /break requests in DevTools Network tab), completely blocking QA and administrators from removing the policy. | 1. Backend fails to set 'isActive: false' on the previous policy ledger upon edit, leaving multiple ledger records active concurrently.<br>2. GET /attpolicies?state=active returns duplicate records with identical names (e.g., two 'Break policy' records with 45 mins and 90 mins).<br>3. Policy removal flow fails completely with HTTP error (red failed /break calls in DevTools Network tab), blocking policy deletion. | 1. On policy edit (PATCH/PUT), the backend must either update the entity in-place or, if using an append-only ledger pattern, atomically set the previous ledger record's 'isActive' flag to 'false'.<br>2. GET /attpolicies?state=active must return strictly one active record per policy entity.<br>3. Policy deletion/removal endpoint must execute cleanly without HTTP errors, successfully deactivating the target policy record. |
| **UI-DEFECT-86** | `P2 - HIGH` | Attendance Policy — Global (Delete Policy Confirmation Modal Design & Localization) | **Delete Policy Confirmation Modal Design Discrepancies (Orange CTA vs Destructive Red, Punctuation Spacing) & Complete Omission of Arabic Localization**<br>When triggering policy deletion from the three-dot action menu across Attendance Policy tabs (Break, Overtime, Grace Period) at sp.dev.zoolwork.com/attendance/Configuration/policy, the confirmation dialog displays critical design token and localization discrepancies: 1. Destructive Button Color Inconsistency: The 'Delete' primary action CTA is styled with an orange background (#FA6400 / #FDAD43), violating Figma V2 design guidelines where irreversible destructive deletions strictly use Destructive Red (#D92D20 / #F04438). This creates an internal visual clash with the modal's red trash can icon badge (#D92D20). 2. Complete Omission of Arabic Localization: In Arabic mode, the modal remains 100% hardcoded in English (Title 'Delete Policy', body 'Are you sure you want to delete Break policy ?', and buttons 'Cancel' / 'Delete') and fails to flip to RTL orientation. 3. Typography & Punctuation Errors: The body sentence contains an ungrammatical space before the question mark ('Break policy ?' instead of 'Break policy?'). 4. Modal Header Casing & Context: Modal displays generic title 'Delete Policy' instead of module-specific title 'Delete Break Policy' (or Overtime / Grace Period). | 1. 'Delete' CTA button is styled in Orange (#FA6400) instead of Figma's Destructive Red (#D92D20).<br>2. Modal remains entirely in English in Arabic locale (Title, body text, and buttons), with zero RTL layout mirroring.<br>3. Body copy has an erroneous space before the question mark: 'Are you sure you want to delete Break policy ?'.<br>4. Modal title is generic 'Delete Policy' rather than module-specific 'Delete Break Policy'. | 1. Primary destructive 'Delete' button must use Figma V2 Destructive Red token (#D92D20 / #F04438) matching the red icon badge.<br>2. In Arabic mode, all text must be localized: Title 'حذف السياسة' (or 'حذف سياسة الاستراحة'), body 'هل أنت متأكد من رغبتك في حذف "{policy_name}"؟', and buttons 'إلغاء' / 'حذف' with mirrored RTL layout.<br>3. Punctuation spacing must be corrected with no space before the question mark.<br>4. Modal title must be module-specific Title Case: 'Delete Break Policy' (or Overtime / Grace Period). |
| **UI-DEFECT-87** | `P1 - CRITICAL` | Attendance Policy — Global (Policy Deletion Confirmation Modal Dead Click / Frontend Blocker) | **Critical Testing Blocker: 'Delete' Button in Delete Policy Confirmation Modal is Completely Unresponsive (Dead Click), Failing to Dispatch API Call and Blocking Policy Deletion**<br>When attempting to delete an Attendance Policy (e.g. 'Policy 1' or 'Break policy') from the policy list table at sp.dev.zoolwork.com/attendance/Configuration/policy, the user opens the three-dot menu, clicks 'Delete', and is presented with the 'Delete Policy' confirmation dialog ('Are you sure you want to delete Policy 1 ?'). However, clicking the primary 'Delete' confirmation button results in a completely dead click: 1. Zero Network Traffic: The frontend event handler fails to dispatch any HTTP request (DELETE, PATCH, or POST) to the backend API; DevTools Network panel remains completely static (frozen at 4/9 requests with zero pending/dispatched calls). 2. UI Lock / No Feedback: The modal neither enters a loading state, nor dismisses, nor displays any validation or error toast feedback. 3. Critical Workflow Blocker: Administrators and QA engineers are completely blocked from deleting, cleaning up, or testing the deletion lifecycle of any Attendance Policy across Break, Overtime, and Grace Period modules. | 1. Clicking 'Delete' in the confirmation modal is completely unresponsive (dead click).<br>2. No HTTP API request (DELETE / PATCH / POST) is dispatched to the backend (Network panel shows 0 new requests).<br>3. Modal remains frozen open with zero user feedback, blocking policy deletion. | 1. Clicking 'Delete' must immediately trigger the policy deletion API endpoint with a visible button loading spinner.<br>2. Upon successful deletion, the modal must dismiss, the table must refresh to remove the deleted policy row, and a green success toast ('Break Deleted Successfully' / 'Policy deleted successfully') must be displayed.<br>3. If an API error occurs (e.g. Cit.Attendance:1505), inline error toast or banner must inform the user. |
| **UI-DEFECT-88** | `P2 - HIGH` | Attendance Policy — Grace Period (Multi-Tier Leave Deduction & Card Container) | **Grace Period Policy: Complete Omission of '+ Add Leave' Multi-Tier Deduction Workflow & Container Card Border Styling**<br>In the Create Grace Period Policy modal at sp.dev.zoolwork.com/attendance/Configuration/policy, the Leave Type deduction configuration card completely omits the '+ Add Leave' multi-tier allocation button specified in approved Figma V2 (Node 500-53768). In Figma, administrators can click '+ Add Leave' to define sequential deduction tiers across leave types (e.g. deduct first from Annual Leave balance, then Casual Leave, before fallback to Absent). In the live portal, this workflow is omitted entirely, restricting administrators to a single unexpandable Leave Type dropdown directly followed by Absent. Additionally, the outer container card lacks the defined #E4E7EC border outline and rounded 8px corner radius. | 1. Complete omission of '+ Add Leave' action button, restricting deduction configuration to a single tier.<br>2. Inability to define multi-tier sequential leave deduction order prior to Absent fallback.<br>3. Container card border outline (#E4E7EC) is omitted from the live UI. | 1. A dedicated '+ Add Leave' primary action link/button must be rendered below the primary Leave Type dropdown per Figma V2.<br>2. Clicking '+ Add Leave' must dynamically append sequential leave balance deduction dropdown tiers.<br>3. Container card must render with 1px solid #E4E7EC border and 8px border-radius. |
| **UI-DEFECT-89** | `P2 - HIGH` | Attendance Policy — Grace Period (Deviation Frequency & Deduction Default Values) | **Grace Period Policy: Deviation Frequency Dropdown Prematurely Pre-Selected with 'Weekly' by Default Instead of Unselected Placeholder State ('Select ∨')**<br>In the Create Grace Period Policy modal (sp.dev.zoolwork.com/attendance/Configuration/policy), the deviation frequency dropdown under 'When deviations are' ('times per') is prematurely pre-populated with 'Weekly' by default upon modal opening. In contrast, all peer dropdowns in the same form ('Late check-in', 'Early check-out', 'more than', 'Leave Type') correctly initialize with the unselected placeholder 'Select ∨'. Pre-selecting 'Weekly' bypasses deliberate administrator choice, creates inconsistency with peer form controls, and risks unintentional weekly deduction rules if the user intended monthly or alternate intervals. Per Figma V2 Node 500-53768, all deviation controls must open in an unselected placeholder state ('Select ∨'). | 1. In the 'When deviations are' section, the frequency interval dropdown ('times per') is hardcoded to 'Weekly' by default upon modal opening.<br>2. All peer dropdowns in the same modal ('more than', 'Late check-in', 'Early check-out', 'Leave Type') correctly initialize to unselected placeholder 'Select ∨'.<br>3. Pre-selecting 'Weekly' bypasses explicit user selection and risks accidental submission of weekly deduction policies without active user intent. | 1. Per Figma V2 'V2_Scheduler & Policy' (Node 500-53768), the frequency dropdown must initialize in an unselected placeholder state ('Select ∨'), exactly matching peer dropdowns in the form.<br>2. The user must be required to actively select their desired frequency interval ('Weekly', 'Monthly', etc.) prior to policy creation. |
| **UI-DEFECT-90** | `P3 - MEDIUM` | Attendance Policy — Grace Period (Policy Name Placeholders) | **Grace Period Policy: Policy Name Input Placeholders Inconsistent vs Figma V2 (Arabic Input Missing Placeholder 'الإسكان' & English Inconsistency)**<br>In the Create Grace Period Policy modal at sp.dev.zoolwork.com/attendance/Configuration/policy, the Policy Name input fields display placeholder discrepancies against Figma V2: 1. Arabic Name Placeholder: In Figma V2, the Arabic Name input displays designated placeholder text 'الإسكان' (Housing). In the live UI, the field is completely blank with no placeholder. 2. English Name Placeholder: Live UI displays 'Enter policy name' whereas Figma specifies a clean input with no placeholder text. | 1. Arabic Policy Name input has no placeholder (empty) instead of Figma designated 'الإسكان'.<br>2. English Policy Name input displays extraneous placeholder 'Enter policy name' vs Figma clean field. | 1. Arabic Policy Name input must display placeholder 'الإسكان' per Figma V2 design system.<br>2. Policy Name inputs must follow consistent placeholder conventions across all policy creation forms. |
| **UI-DEFECT-91** | `P2 - HIGH` | Attendance Policy — Grace Period (Deduct Days Number Input Formatting & Leading Zero Defect) | **Grace Period Policy 'Deduct' Days Field Value Pre-populated with '0' as Active Value Instead of Placeholder, Causing Appended Leading Zero ('03.5') on User Input**<br>In the Create Grace Period Policy modal at sp.dev.zoolwork.com/attendance/Configuration/policy, the 'Deduct' day(s) field exhibits a critical form interaction and input formatting defect: 1. Value vs Placeholder Misimplementation: The input field is initialized with an active string/numeric value of '0' (controlled state value={0}) rather than being initialized empty with an optional placeholder (as specified in approved Figma V2 Node 500-53768, which shows a blank input). 2. Lack of Auto-Clear / Selection on Focus: When the user clicks or focuses the input field, the pre-populated '0' is not cleared, nor is it highlighted/selected. 3. Input String Corruption: As the user enters a desired numeric deduction value (e.g. '3.5' or '1'), the keystrokes are appended after the initial zero, resulting in corrupt values with leading zeros such as '03.5' or '01'. The user is forced to perform manual backspace deletion to fix the value, risking backend API validation rejections and payroll deduction calculation discrepancies. | 1. 'Deduct' input is pre-populated with active value '0' rather than an empty placeholder.<br>2. Focusing the input field does not clear or select the '0'.<br>3. Entering numbers appends to the zero, resulting in invalid leading-zero strings (e.g., '03.5' instead of '3.5'). | 1. The 'Deduct' day(s) field must open completely blank per Figma V2, with no hardcoded pre-populated value.<br>2. If a default numeric value is ever used, focusing the input must auto-select all text or clear the initial zero upon first keystroke.<br>3. Input sanitization must strip unnecessary leading zeros and ensure clean decimal values (e.g. '3.5' instead of '03.5'). |
| **UI-DEFECT-92** | `P3 - MEDIUM` | Attendance Policy — Grace Period (Creation Toast Notification) | **Attendance Policy: Grace Period Creation Toast Notification Copy ('Success' vs 'Grace period Created Successfully'), Dynamic Name Interpolation, & Leading Icon Mismatch**<br>In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), creating a Grace Period policy triggers a toast notification with multiple design discrepancies vs approved Figma V2 (Node 500-53768): 1. Title Copy: Live toast displays generic static text 'Success'. Figma V2 specifies 'Grace period Created Successfully'. 2. Subtitle Copy & Name Interpolation: Live toast displays static text 'Grace period policy created' without dynamic interpolation of the newly created policy name. In Figma V2, the toast dynamically interpolates '<Policy Name> created successfully' (e.g. 'Production OT created successfully' / 'Production GP created successfully'). 3. Leading Icon: Live toast renders an exclamation mark '(!)' inside a circular warning badge rather than the approved semantic green dual-ring checkmark '(✓)'. | 1. Toast header displays generic static copy 'Success' instead of 'Grace period Created Successfully'.<br>2. Toast body displays static text 'Grace period policy created' without dynamic interpolation of the newly created policy name.<br>3. Leading icon renders as an alert exclamation '(!)' instead of semantic checkmark '(✓)'. | 1. Toast header must display 'Grace period Created Successfully' per approved Figma V2 design (Node 500-53768).<br>2. Toast body must dynamically interpolate the configured policy name: '<Policy Name> created successfully'.<br>3. Leading icon must render the dual-ring success checkmark '(✓)' (#12B76A). |
| **UI-DEFECT-93** | `P3 - MEDIUM` | Attendance Policy — Grace Period (Edit Flow Toast Notification) | **Attendance Policy Edit Flow: Grace Period Toast Notification Erroneously Displays 'Grace period policy created' Instead of 'Grace period Edited Successfully' with Dynamic Policy Name Interpolation**<br>In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), modifying an existing Grace Period policy triggers an erroneous toast notification: 1. Action Verb Mismatch: Saving changes to an existing Grace Period policy erroneously triggers the creation toast 'Grace period policy created' instead of the dedicated edit confirmation 'Grace period Edited Successfully'. 2. Subtitle Copy & Name Interpolation: Live toast displays static text without dynamic policy name interpolation. Figma V2 specifies '<Policy Name> edited successfully' (e.g. 'Production GP edited successfully'). 3. Icon Mismatch: Toast displays an alert exclamation mark '(!)' instead of the semantic success checkmark '(✓)'. | 1. Editing an existing Grace Period policy erroneously displays 'Grace period policy created' instead of 'Grace period Edited Successfully'.<br>2. Header displays generic 'Success' rather than specific edit confirmation.<br>3. Toast fails to dynamically interpolate the edited policy name.<br>4. Leading icon displays alert exclamation mark '(!)' instead of semantic success checkmark '(✓)'. | 1. Toast header must display 'Grace period Edited Successfully' per approved Figma V2 design (Node 500-53768).<br>2. Toast body must dynamically interpolate the edited policy name: '<Policy Name> edited successfully'.<br>3. Leading icon must render semantic success checkmark '(✓)'. |
| **UI-DEFECT-94** | `P2 - HIGH` | Attendance Policy — Grace Period (Arabic Localization & RTL) | **Grace Period Policy: Landing Page Table Headers, Column Headers, Units, and All Action Toaster Messages (Create, Edit, Delete) Completely Unlocalized in Arabic Mode**<br>When switching the portal to Arabic RTL mode at sp.dev.zoolwork.com/attendance/Configuration/policy (Tab 'فترة السماح'), the Grace Period landing page table, column headers, units, and all operational feedback notifications fail Arabic localization: 1. Table Card Header: Displays raw English 'Grace period Policy list' instead of Arabic ('قائمة سياسة فترة السماح'). 2. Table Column Headers: 4 out of 5 columns display in raw English: 'Late Check-in allowed', 'Early Check-out allowed', 'Deviations applicable', and 'Deduct days - leave balance from' (only 'الاسم' is localized). 3. Units & Data Badges: Duration badges render in English with reversed RTL word order ('mins 30', 'mins 15', 'days 0') instead of localized Arabic ('30 دقيقة', '0 يوم'). 4. Action Toaster Feedback: Triggering Create, Edit, or Delete actions displays English toasts ('Success', 'Grace period policy created', 'Grace period Edited Successfully', 'Grace period deleted successfully') without Arabic translation ('تم إنشاء سياسة فترة السماح بنجاح', 'تم تعديل سياسة فترة السماح بنجاح', 'تم حذف سياسة فترة السماح بنجاح'). 5. Delete Dialog: Confirmation modal copy remains in English. | 1. Table card header renders in English 'Grace period Policy list' in Arabic RTL mode.<br>2. Four table column headers remain in English ('Late Check-in allowed', 'Early Check-out allowed', 'Deviations applicable', 'Deduct days - leave balance from').<br>3. Duration and deduction units display in English with inverted RTL word order ('mins 30', 'days 0').<br>4. All operational toaster feedback notifications (Create, Edit, Delete) trigger in English with zero Arabic translation.<br>5. Delete confirmation modal displays unlocalized English text. | 1. Table card header must render localized Arabic 'قائمة سياسة فترة السماح' per approved Figma V2 (Node 500-53768 & Node 3702-97230).<br>2. All column headers must be fully localized into Arabic (e.g. 'السماح بتسجيل الدخول المتأخر', 'السماح بتسجيل الخروج المبكر', 'الانحرافات المطبقة', 'خصم الأيام من رصيد الإجازة').<br>3. Units must display in proper Arabic RTL format (e.g. '30 دقيقة', '0 يوم').<br>4. All action feedback toasts must display in grammatically correct Arabic with dynamic policy name interpolation ('تم إنشاء سياسة [اسم السياسة] بنجاح', 'تم تعديل سياسة [اسم السياسة] بنجاح', 'تم حذف سياسة [اسم السياسة] بنجاح'). |
| **UI-DEFECT-95** | `P2 - HIGH` | Attendance Policy — Grace Period (Edit Flow Form Binding & Bilingual State) | **Attendance Policy Edit Flow: Grace Period Policy Arabic Name ('name.ar') Fails to Pre-populate in Form Input Field, Risking Silent Data Loss on Save**<br>In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), editing an existing Grace Period policy demonstrates a severe frontend state-binding failure: 1. Field Binding Omission: While the English policy name ('name.en') correctly pre-populates into the 'Policy Name' input, the 'Arabic' input field remains completely blank. 2. Backend Verification: DevTools Network inspection proves that the policy payload successfully includes the bilingual Arabic string ('name': { 'en': 'Create Grace Period Policy', 'ar': 'إنشاء سياسة فترة السماح' }), verifying that the backend database stores the Arabic translation. 3. Silent Data Loss Hazard: If an administrator edits any other policy attribute (e.g. deviation minutes, deviation threshold, or deduction days) and submits the form via 'Save Changes', the empty Arabic input field serializes an empty string or null into the PATCH/PUT payload, silently overwriting and wiping out the existing Arabic translation in the database. | 1. In the 'Edit Grace Period Policy' modal, the Arabic policy name input field is completely blank upon opening.<br>2. The loaded API entity contains a valid Arabic name ('name.ar': 'إنشاء سياسة فترة السماح'), but the UI fails to bind it to the form control.<br>3. Saving policy changes sends an empty/null Arabic name, resulting in silent data loss of bilingual policy names. | 1. The 'Edit Grace Period Policy' modal must correctly pre-populate both 'name.en' and 'name.ar' from the loaded policy record.<br>2. The Arabic input state must be initialized with 'policy.name?.ar || ""' on modal mount.<br>3. Saving policy edits must preserve the existing Arabic translation unless explicitly cleared or modified by the administrator. |
| **UI-DEFECT-96** | `P1 - CRITICAL` | Attendance Policy — Grace Period (API Contract & Edit Mutation Blocker) | **CRITICAL TESTING BLOCKER: Grace Period Policy Edit Flow Fails with Error 'Cit.Attendance:1505' ('Another policy already has exactly the same settings'), Blocking Policy Modifications**<br>In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), clicking 'Save Changes' in the 'Edit Grace Period Policy' modal fails with a fatal HTTP API error and leaves the modal permanently stuck open: 1. Duplicate Settings Validation Error: The backend rejects the edit request with error code 'Cit.Attendance:1505' and message 'Another policy of this type already has exactly the same settings. The policy "Create Grace Period Policy" (4863ee68-ae85-4e4...) already exists with these settings'. 2. Root Cause: The backend uniqueness validation logic compares the submitted policy settings against all active policies without excluding the ID of the policy currently being edited ('WHERE id != currentPolicyId'), OR because the edit mutation methodology creates a new ledger entry while the previous ledger record remains active ('isActive: true'), generating an immediate duplicate collision against itself. 3. Total Testing & Administrative Blocker: Administrators are completely unable to update, fine-tune, or correct existing Grace Period policies. 4. Zero Frontend Error Feedback: The frontend completely ignores the API rejection, failing to display any error banner, inline field notification, or toast message, leaving the user trapped on the modal. | 1. Clicking 'Save Changes' in the Edit Grace Period Policy modal dispatches an API request that immediately fails with error 'Cit.Attendance:1505'.<br>2. Backend rejects the request claiming another policy already has the exact same settings, erroneously matching the existing record being edited.<br>3. The modal remains stuck open, the button is non-functional, and zero error feedback is rendered on the UI.<br>4. Complete administrative inability to edit or update existing Grace Period policies. | 1. Editing a Grace Period policy must successfully update and save policy parameters via PATCH/PUT API.<br>2. Backend uniqueness validation must exclude the current policy ID being updated ('Id != currentId').<br>3. Previous ledger versions must be deactivated ('isActive = false') atomically when creating new ledger entries.<br>4. Frontend must display a clear, localized success toast upon save ('Grace period Edited Successfully') or an explicit error banner if the API rejects the request. |
| **UI-DEFECT-97** | `P1 - CRITICAL` | Attendance Policy — Grace Period (Delete Flow Frontend Blocker) | **CRITICAL TESTING BLOCKER: 'Delete' Action in Grace Period Policy Row / Modal is Completely Non-Functional — Frontend Fails to Dispatch DELETE API Call, Permanently Blocking Policy Deletion**<br>In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Grace Period'), attempting to delete a policy via the row three-dot kebab menu ('Delete') and confirmation dialog fails completely on the frontend: 1. Dead Click / Zero API Dispatch: Clicking the 'Delete' confirmation button produces no network request in DevTools Network tab. The frontend fails to invoke the deletion mutation API, leaving the policy unchanged in the table. 2. Systematic Across Policy Tables: This defect mirrors the critical deletion failure identified in Break Policy (UI-DEFECT-87), demonstrating a systematic frontend disconnect where delete dialog action buttons are not hooked to the attendance policy delete API service. 3. Total Functional Blocker: QA and administrators cannot delete or remove obsolete, duplicate, or test Grace Period policies, permanently cluttering active policies. | 1. Clicking 'Delete' for a Grace Period policy fails to dispatch any HTTP request to the backend.<br>2. The DevTools Network tab displays zero requests upon confirming deletion.<br>3. The policy remains permanently in the list, completely blocking administrators from deleting Grace Period policies. | 1. Confirming deletion must dispatch 'DELETE /api/companies/{companyId}/attpolicies/{id}'.<br>2. Upon successful 200/204 response, the deleted policy must be removed from the table list.<br>3. A localized success toast ('Grace period deleted successfully' / 'تم حذف سياسة فترة السماح بنجاح') must be displayed. |
| **UI-DEFECT-98** | `P3 - MEDIUM` | Attendance Policy — Overtime (Creation Toast Notification) | **Overtime Policy: Creation Toast Notification Copy ('Success' vs 'Overtime Created Successfully'), Dynamic Name Interpolation, & Leading Icon Mismatch ('(!)' vs '(✓)')**<br>Upon submitting the Create Overtime Policy drawer/modal, the toast notification suffers from multiple discrepancies against Figma V2 specification (Node 500-53768): 1. Header Mismatch: Displays generic 'Success' instead of approved 'Overtime Created Successfully'. 2. Static Copy & Zero Dynamic Name Interpolation: Subtitle statically displays 'Overtime policy created' without interpolating the policy name ('<Policy Name> created successfully'), leaving administrators without confirmation of the policy created. 3. Leading Icon Mismatch: Employs an amber/red alert warning exclamation icon '(!)' instead of an green checkmark '(✓)' success icon. 4. Arabic RTL Failure: Toast messages remain in English in Arabic RTL mode instead of displaying 'تم إنشاء سياسة العمل الإضافي بنجاح'. Exact parity with UI-DEFECT-90 (Break) and UI-DEFECT-92 (Grace Period). | 1. Toast header displays generic 'Success'.<br>2. Toast body displays static 'Overtime policy created' with zero dynamic policy name interpolation.<br>3. Leading icon is an alert exclamation '(!)' instead of a checkmark circle '(✓)'.<br>4. Toast remains in English when creating in Arabic RTL mode. | 1. Toast title must be 'Overtime Created Successfully'.<br>2. Toast body must dynamically interpolate the policy name: '<Policy Name> created successfully' (e.g. 'Production OT created successfully').<br>3. Leading icon must be a green checkmark circle '(✓)'.<br>4. In Arabic RTL mode, display 'تم إنشاء سياسة العمل الإضافي بنجاح'. |
| **UI-DEFECT-99** | `P1 - CRITICAL` | Attendance Policy — Overtime (Edit Flow Backend Blocker) | **CRITICAL TESTING BLOCKER: Overtime Policy Edit Flow Fails with Error 'Cit.Attendance:1505' ('Another policy of this type already has exactly the same settings. Change at least one setting') — Backend Validator Fails to Exclude Current Policy ID, Permanently Blocking Policy Modifications**<br>In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Overtime'), editing an existing policy and clicking 'Save Changes' fails with HTTP 400 'Cit.Attendance:1505': 1. Backend Self-Collision: The backend uniqueness validator checks active overtime policies for duplicate settings without excluding the record's own ID ('Id != currentPolicyId'). 2. Save Blocked Without Multiplier Mutation: If an administrator edits the policy name, Arabic name, or description, or saves without altering multiplier numbers, the backend rejects the update with error 'The policy “...” already has exactly the same settings. Change at least one setting.'. 3. Modal Stuck Permanently: The drawer/modal remains stuck open with an error toast, completely preventing normal policy maintenance. Exact parity with UI-DEFECT-96 (Grace Period). | 1. Clicking 'Save Changes' triggers backend HTTP 400 error 'Cit.Attendance:1505': 'The policy “...” already has exactly the same settings. Change at least one setting.'.<br>2. The edit modal remains permanently stuck open, blocking the user from saving.<br>3. The backend uniqueness query self-collides against the active policy record being updated. | 1. Modifying and saving an Overtime policy must successfully update MongoDB and return HTTP 200 OK.<br>2. The uniqueness validator must exclude the current policy ID being updated: 'p.Id != currentPolicyId'.<br>3. Upon saving, the drawer must close smoothly and display 'Overtime Edited Successfully' with dynamic name interpolation. |
| **UI-DEFECT-100** | `P1 - CRITICAL` | Attendance Policy — Overtime (Delete Flow Frontend Blocker) | **CRITICAL TESTING BLOCKER: 'Delete' Action in Overtime Policy Row / Confirmation Modal is Completely Non-Functional — Frontend Fails to Dispatch DELETE API Call (Dead Click, 0 Network Activity), Permanently Blocking Policy Deletion**<br>In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Overtime'), attempting to delete a policy via the row three-dot kebab menu ('Delete') and confirmation dialog fails completely on the frontend: 1. Dead Click / Zero API Dispatch: Clicking the 'Delete' button in the confirmation modal produces 0 HTTP requests in DevTools Network tab. The frontend fails to dispatch any DELETE request to '/api/companies/{companyId}/attpolicies/{id}'. 2. Policy Remains Active: The policy is never deleted from MongoDB or removed from the reactive table state. 3. Systematic Across All Policy Tables: This defect mirrors the critical deletion dead-clicks identified in Break Policy (UI-DEFECT-87) and Grace Period Policy (UI-DEFECT-97), confirming a global frontend flaw across policy delete dialogs. 4. Total QA / Admin Blocker: Administrators cannot delete obsolete or invalid test Overtime policies. | 1. Confirming deletion produces 0 network requests in DevTools.<br>2. The frontend fails to invoke the policy deletion mutation API.<br>3. The Overtime policy remains permanently in the list, completely blocking administrators from deleting policies. | 1. Confirming deletion must dispatch 'DELETE /api/companies/{companyId}/attpolicies/{id}'.<br>2. Upon successful 200/204 response, the deleted policy must be removed from the table list.<br>3. A localized success toast ('Overtime policy deleted successfully' / 'تم حذف سياسة العمل الإضافي بنجاح') must be displayed. |
| **UI-DEFECT-101** | `P2 - HIGH` | Attendance Policy — Grace Period (Leave Deduction Optionality) | **Grace Period Policy: Forced Mandatory Leave Type Deduction When User Does Not Wish to Deduct Leave (Missing 'Not Applicable' Option in Dropdown & Inflexible HR Workflow)**<br>In the Grace Period Policy creation and edit drawers, the 'Leave Type' dropdown forces the user to select an active leave type ('Annual Leave', 'Casual Leave', 'Sick Leave') with no option to select 'Not Applicable' or leave it empty: 1. Backend Schema Disconnect: In backend GracePeriodPolicyDto, GracePeriodLeaveDeductionType explicitly supports '0 = NotApplicable'. The backend was architected to allow optional leave deduction for companies that only track tardiness without deducting balances. 2. Frontend Mandate: The UI forces selecting a leave type even when 'Deduct 0 day(s)' is specified, persisting an invalid leave type linkage. 3. Saudi Labor Law & Compliance: Forcing leave deductions for tardiness without optionality risks illegal deductions from statutory Sick Leave (Article 117) or Annual Leave (Article 109). 4. Inflexible HR Workflow: Employers who manage attendance tardiness through payroll salary deductions or disciplinary warnings rather than deducting leave days are blocked from configuring a compliant Grace Period policy. | 1. UI forces mandatory selection of Leave Type ('Annual Leave', 'Casual Leave', 'Sick Leave').<br>2. Dropdown omits 'Not Applicable' / 'None', preventing users from creating Grace Period policies without leave deduction.<br>3. Even with 'Deduct 0 days', the UI requires picking a leave type. | 1. Leave deduction must be completely optional: UI must provide an unselected state ('Select ∨') or an explicit 'Not Applicable' option (matching backend GracePeriodLeaveDeductionType.NotApplicable = 0).<br>2. If user specifies 'Deduct 0 day(s)', the UI must not force selecting an active leave type.<br>3. Alternatively, provide a toggle checkbox ('Deduct from leave balance') to enable or disable leave deduction entirely for tardiness, ensuring full compliance with Saudi Labor Law (Articles 109 & 117). |
| **UI-DEFECT-102** | `P1 - CRITICAL` | Attendance Policy — Overtime (Ledger Deactivation Failure) | **CRITICAL ARCHITECTURAL / API BLOCKER: Overtime Policy Backend Ledger Fails to Deactivate Previous Record on Edit ('isActive' Remains True), Creating Duplicate Active Policies in Table and Ledger**<br>In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Overtime'), editing an existing policy setting and saving causes the backend to insert a new document while failing to set 'isActive: false' on the previous policy version: 1. Multiple Active Policies: 'GET /api/companies/{companyId}/attpolicies?state=active&type=overtime' returns multiple documents with 'isActive: true' for the same policy identity. 2. Duplicate Table Rows: The live Overtime landing page table renders 3 active rows simultaneously with identical policy names ('Overtime Audit 3697') with differing multipliers ('Working day: 1.5x', 'Working day: 2x', 'Working day: 2.5x'). 3. Payroll Calculation Corruption: Conflicting active overtime policies in the same company create non-deterministic overtime wage calculations in payroll shifts. Exact parity with UI-DEFECT-85 (Break Policy). | 1. Modifying and saving an Overtime policy leaves prior policy versions with 'isActive: true'.<br>2. 'GET /attpolicies?state=active&type=overtime' returns multiple active records for the same policy.<br>3. The Overtime table displays duplicate active rows for the same policy name. | 1. Policy modification must update MongoDB in-place or atomically set 'isActive: false' on the prior policy document.<br>2. Only exactly ONE active overtime policy per configured type may exist in the active ledger.<br>3. The Overtime table must display exactly one row per policy. |
| **UI-DEFECT-103** | `P2 - HIGH` | Attendance Policy — Overtime (Arabic RTL Localization) | **Overtime Policy: Table Rule Labels ('All Extra Time'), Multiplier Badges ('Working day: 1.5x'), Card Header, & Toasts Completely Unlocalized in Arabic RTL Mode**<br>When accessing the Overtime Policy module in Arabic RTL mode (/attendance/Configuration/policy, Tab 'العمل الإضافي'), key UI elements remain in English: 1. Table Rule Labels: Table cells display hardcoded English 'All Extra Time' instead of Arabic 'جميع الساعات الإضافية'. 2. Multiplier Badges: Table displays English 'Working day: 1.5x' / 'Working day: 2x' instead of Arabic 'يوم عمل: 1.5x'. 3. Card Header: Title displays English 'Overtime Policy list' instead of Arabic 'قائمة سياسات العمل الإضافي'. 4. Operational Toaster Messages: Create and Edit toast notifications render in English ('Success' / 'Overtime policy created') instead of Arabic ('تم إنشاء سياسة العمل الإضافي بنجاح'). Exact parity with UI-DEFECT-83 (Break) and UI-DEFECT-94 (Grace Period). | 1. Table rule cell renders in English: 'All Extra Time'.<br>2. Multiplier badges render in English: 'Working day: 1.5x'.<br>3. Card header renders in English: 'Overtime Policy list'.<br>4. Operation toasts render in English instead of Arabic. | 1. Table rule cell must display localized Arabic string: 'جميع الساعات الإضافية'.<br>2. Multiplier badges must display: 'يوم عمل: 1.5x', 'يوم راحة: 2x', 'عطلة رسمية: 2.5x'.<br>3. Card header must display: 'قائمة سياسات العمل الإضافي'.<br>4. Toast notifications must display localized Arabic text: 'تم إنشاء سياسة العمل الإضافي بنجاح'. |
| **UI-DEFECT-104** | `P2 - HIGH` | Attendance Policy — Overtime (Buffer Duration Validation) | **Overtime Policy: Buffer Time Checkbox Triggers Error Toast with Zero Inline Field Highlighting & Missing Inline Error Feedback**<br>In the Create/Edit Overtime Policy drawer, checking 'Set a buffer time before overtime starts.' enables buffer duration. Submitting the form without specifying a duration displays a floating toast 'Error: Please enter a valid buffer duration', but completely fails to provide inline visual validation: 1. Zero Field Highlighting: The buffer duration input field container is not styled with red border error highlighting (.ng-invalid.ng-dirty). 2. Missing Inline Error Label: No inline text message ('Buffer duration is required') appears beneath the input. 3. Usability Violation: Users in a complex multi-field drawer must guess which field caused the submission block. Exact parity with UI-DEFECT-75 (Global Policy Modals: Silent Validation Failure & Missing Inline Highlighting). | 1. Submitting with enabled buffer time and empty duration triggers toast 'Please enter a valid buffer duration'.<br>2. The input field displays zero red border highlighting or error state.<br>3. Zero inline error label is displayed beneath the field. | 1. When buffer duration is invalid, the input must receive red border error styling ('border-color: #D92D20').<br>2. An inline error label must be displayed beneath the input: 'Buffer duration is required' / 'مدة التخزين المؤقت مطلوبة'.<br>3. Client-side form validation must prevent submission before triggering API errors. |
| **V2-DEFECT-01** | `P2 - HIGH` | Shift Templates Tab | **Shift Templates CTA Button Mislabeled 'Create Work Plan'**<br>On the Templates landing tab, the primary header button is erroneously labeled 'Create Work Plan' instead of 'Create Shift Template'. | CTA button is labeled 'Create Work Plan' despite being on the Shift Templates tab. | CTA button must be labeled 'Create Shift Template' matching Figma V2 navigation. |
| **V2-DEFECT-02** | `P2 - HIGH` | Work Plan Creation | **Work Plan Creation Missing Inline Attendance Policy Selectors**<br>Work Plan wizard lacks inline policy attachment selectors (Grace Period, Overtime, Break Deduction) specified in Figma V2. | Work Plan form has zero policy selection controls, requiring detached multi-page configuration. | Inline selector dropdowns for Grace Period Policy, Overtime Policy, and Break Deduction Policy directly on the creation screen. |
| **V2-DEFECT-05** | `P2 - HIGH` | Global Localization | **Global Arabic RTL Layout Direction Failure**<br>Switching the UI language to Arabic updates text strings but fails to switch the HTML document direction to dir='rtl', keeping sidebar and controls on the left. | Arabic text renders inside an LTR container (dir='ltr'), sidebar remains on the left, alignment is inverted. | Full RTL orientation: html dir='rtl', navigation sidebar flips to the right, inputs align right-to-left. |

---

## 3. Granular Defect Breakdown & Evidence Cards

### CRIT-DEFECT-01: Company Switch Crash (Attendance 12 White Screen Failure)

- **Module:** Global / Multi-Company
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 18-Nov-2026
- **Description:** Switching companies from 'Attendance 1' to fresh company 'Attendance 12' triggers unhandled HTML 404 responses in the Angular router, destroying the DOM and locking the user in a total white screen crash.

#### Actual Result (Live Portal)
- App DOM is unmounted, console displays unhandled 404 error, user sees blank white screen requiring full manual page reload.

**Actual Evidence Screenshot:**
![Actual Crash Composite (White Screen & 404 Logs)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_company_switch_crash.png)

#### Expected Result (Figma V2 Specification)
- Seamless in-memory tenant/company switch updating reactive state without page unmount or DOM destruction.

**Expected Specification Screenshot (Figma V2):**
*No expected screenshot required*

---

### CRIT-DEFECT-02: Silent Submission Failure when Company has 0 Locations

- **Module:** Shift Template Form
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 18-Nov-2026
- **Description:** When a new company has 0 work locations created, opening the Shift Template form renders an empty Location dropdown. Submitting the form fails completely silently with zero toast or validation message.

#### Actual Result (Live Portal)
- User clicks 'Add Shift', nothing happens, zero feedback displayed, form remains stuck.

**Actual Evidence Screenshot:**
![Actual Form with Empty Location Dropdown](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/att12_fixed_ready.png)

#### Expected Result (Figma V2 Specification)
- Form should display an inline alert: 'No locations configured. Please add a location first' or automatically create and assign a Company Default location.

**Expected Specification Screenshot (Figma V2):**
*No expected screenshot required*

---

### CRIT-DEFECT-03: Silent Failure & Swallowed Error when Company Default Schedule is Missing

- **Module:** Shift Template Form
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 18-Nov-2026
- **Description:** Creating a Shift Template on a fresh company before the Company Default Work Schedule is initialized causes backend 400 Cit.Attendance:1205. The Angular UI completely swallows this error.

#### Actual Result (Live Portal)
- Backend returns HTTP 400 Cit.Attendance:1205. UI displays zero toast error, zero alert banner, silently swallowing the rejection.

**Actual Evidence Screenshot:**
![Actual Screen (Swallowed Backend Error)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/att12_fixed_ready.png)

#### Expected Result (Figma V2 Specification)
- Clear user-facing alert guiding the user: 'Company Default Work Schedule must be initialized before creating location shift templates.'

**Expected Specification Screenshot (Figma V2):**
*No expected screenshot required*

---

### UI-DEFECT-06: Company Work Schedule Empty State Content & Button Copy Mismatch against Figma V2

- **Module:** Company Calendar
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** The empty state screen on fresh companies displays outdated copy and CTA button labels compared to the approved Figma V2 specification.

#### Actual Result (Live Portal)
- Empty state displays 'Add a shift for the company' with button labeled 'Add Shift'.

**Actual Evidence Screenshot:**
![Actual Empty Calendar Copy ('Add Shift')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_empty_calendar_copy.png)

#### Expected Result (Figma V2 Specification)
- Empty state must display 'Create a work schedule for the company' with primary button labeled 'Create'.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Empty Calendar Copy ('Create')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_empty_calendar_copy.png)

---

### UI-DEFECT-07: Split Shift Creation Blocked by Permanently Disabled Submit Button

- **Module:** Split Shift Form
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** In Split Shift creation mode, even when valid start and end times are populated for both split intervals across working days, the primary CTA button remains permanently disabled.

#### Actual Result (Live Portal)
- 'Add Shift' button remains permanently in disabled state: <button disabled class='...'>Add Shift</button> despite all fields being valid.

**Actual Evidence Screenshot:**
![Actual Permanently Disabled CTA in Split Mode](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_split_disabled_submit.png)

#### Expected Result (Figma V2 Specification)
- CTA button 'Add Shift' should automatically enable as soon as valid intervals (e.g. Slot 1: 08-12, Slot 2: 16-20) are entered.

**Expected Specification Screenshot (Figma V2):**
*No expected screenshot required*

---

### UI-DEFECT-08: Missing Inline Minimum Length Validation on Work Template Code

- **Module:** Shift Template Form
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 18-Nov-2026
- **Description:** The Short Code input displays helper text 'Exactly 7 letters or numbers', but typing fewer than 7 characters triggers zero immediate inline validation upon blur.

#### Actual Result (Live Portal)
- Typing 1 to 6 characters and blurring the field displays no error outline or validation message.

**Actual Evidence Screenshot:**
![Actual Short Code Field (No Blur Error)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/att12_fixed_ready.png)

#### Expected Result (Figma V2 Specification)
- Field should immediately display red border and message 'Short code must be exactly 7 alphanumeric characters' upon input blur.

**Expected Specification Screenshot (Figma V2):**
*No expected screenshot required*

---

### UI-DEFECT-10: Excessive Spacing and Detached Layout between Arabic Badge and Arabic Input Field

- **Module:** Localization
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** The Arabic language toggle is rendered as a detached secondary field with excessive whitespace separating the badge from the input.

#### Actual Result (Live Portal)
- Arabic badge and Arabic input are detached with ~32px whitespace between them.

**Actual Evidence Screenshot:**
![Actual Detached Arabic Input Spacing](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_name_spacing.png)

#### Expected Result (Figma V2 Specification)
- Unified bilingual input component where the Arabic badge is seamlessly integrated inside the right or left edge of the input box.

**Expected Specification Screenshot (Figma V2):**
![Expected Unified Arabic Input Field (Figma V2)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_arabic_name_spacing.png)

---

### UI-DEFECT-11: Excessive Left and Right Horizontal Gutters / Rigid 1280px Max-Width

- **Module:** Global Layout
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** Rigid container class max-w-7xl creates >200px empty horizontal margins on wide viewports or when the left navigation sidebar collapses.

#### Actual Result (Live Portal)
- Rigid 1280px max-width leaves massive blank horizontal gutters on modern monitors (> 1440px).

**Actual Evidence Screenshot:**
![Actual Excessive Lateral Gutters (>200px)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_left_right_padding.png)

#### Expected Result (Figma V2 Specification)
- Fluid max-width (max-w-[1600px] or dynamic 96vw) maintaining consistent 24px margins across screen sizes.

**Expected Specification Screenshot (Figma V2):**
![Expected Fluid Responsive Container (Figma V2)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_left_right_padding.png)

---

### UI-DEFECT-12: Summary Card Layout, Proportions & Sticky Positioning Mismatch against Figma V2

- **Module:** Summary Card
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** The Summary Card is trapped in the first row of a 2-column grid above the full-width schedule card, has cramped proportions (~180px), uppercase labels, and lacks sticky positioning.

#### Actual Result (Live Portal)
- Summary Card is trapped in top row, narrow width, non-sticky scroll, uppercase casing.

**Actual Evidence Screenshot:**
![Actual Trapped Summary Card Layout](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_summary_card_mismatch.png)

#### Expected Result (Figma V2 Specification)
- Summary Card is positioned in dedicated right-hand sidebar spanning full form height, sticky during scroll (top: 24px), width 320px, sentence-case labels.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Sticky Right-Hand Summary Card](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_summary_card_figma.png)

---

### UI-DEFECT-13: Excessive Vertical Whitespace Between Form Sections 1 (Name/Code) and 2 (Shift Type)

- **Module:** Shift Template Form
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** An excessive vertical gap (~48px) separates Section 1 (Name/Code row) from Section 2 (Shift Type), wasting screen real estate.

#### Actual Result (Live Portal)
- Vertical whitespace between Section 1 and Section 2 measures ~48px (margin-bottom: 2rem + padding-top: 1rem).

**Actual Evidence Screenshot:**
![Actual Excessive Vertical Gap (~48px)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_section_vertical_gap.png)

#### Expected Result (Figma V2 Specification)
- Vertical gap should be a tight, structured 20px (gap-5) as specified in Figma V2.

**Expected Specification Screenshot (Figma V2):**
![Expected Compact 20px Vertical Gap (Figma V2)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_section_vertical_gap.png)

---

### UI-DEFECT-14: Work Schedule Days Order Mismatch against Figma V2 (Monday-First vs. Sunday-First GCC Week)

- **Module:** Work Schedule (Fixed)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** Work Schedule row order starts on Monday (Mon, Tue, Wed, Thu, Fri, Sat, Sun) reflecting Western work week conventions rather than Sunday-first Saudi/GCC business conventions.

#### Actual Result (Live Portal)
- Schedule rows start on Monday and end on Sunday.

**Actual Evidence Screenshot:**
![Actual Monday-First Row Ordering](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_day_order.png)

#### Expected Result (Figma V2 Specification)
- Schedule rows must start on Sunday (Sun, Mon, Tue, Wed, Thu, Fri, Sat) matching Saudi/GCC business week.

**Expected Specification Screenshot (Figma V2):**
![Expected Sunday-First Row Ordering (GCC Standard)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_day_order.png)

---

### UI-DEFECT-15: Form Field Headers / Labels Mismatch against Figma V2 ('Work Template Name/Code' vs 'Name/Code')

- **Module:** Shift Template Form
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** Primary form headers use obsolete, verbose labels 'Work Template Name' and 'Work Template Code' instead of clean, concise Figma V2 labels 'Name' and 'Code'.

#### Actual Result (Live Portal)
- Headers display 'Work Template Name' and 'Work Template Code'.

**Actual Evidence Screenshot:**
![Actual Form Headers ('Work Template Name / Code')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_form_field_labels.png)

#### Expected Result (Figma V2 Specification)
- Headers must display concise labels 'Name' and 'Code' as per Figma V2 Node 3702-97230.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Form Headers ('Name' & 'Code')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_form_field_labels.png)

---

### UI-DEFECT-16: Shift Type Icons (Logos) & Subtitle Copy Mismatch against Figma V2

- **Module:** Shift Type Selection
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** Shift Type selector cards display legacy iconography (history clock, sync arrows, shuffle split) and outdated microcopy rather than the clean modern Figma V2 specifications.

#### Actual Result (Live Portal)
- Fixed shows history counter-clockwise clock; Flexible shows circular sync arrows; Split Shift shows crossed shuffle arrows. Subtitles display legacy verbose text.

**Actual Evidence Screenshot:**
![Actual Shift Type Cards (Legacy Icons & Copy)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_shift_type_icons.png)

#### Expected Result (Figma V2 Specification)
- Fixed: Clean clock icon with text 'Same start and end every working day'. Flexible: Clean sun-burst icon with text 'Set required hours per day or per week'. Split Shift: Clean angle brackets < > with text 'Two or more work intervals separated by breaks'.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Shift Type Cards (Modern Icons & Microcopy)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_shift_type_icons.png)

---

### UI-DEFECT-17: Work Schedule (Fixed) Card Controls, Layout & Component Styling Mismatch against Figma V2

- **Module:** Work Schedule · Fixed
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** The Work Schedule Fixed card exhibits 6 major UI discrepancies against Figma V2: extraneous preview button, missing calendar icons, defaulting time to 12:00 AM, showing 0h 00m duration, redundant footer bar, and Western weekend defaults.

#### Actual Result (Live Portal)
- 1. Section header includes unimplemented Preview button.
- 2. Recurrence dropdowns lack calendar lead icon.
- 3. Inactive days show 12:00 AM instead of placeholder --:-- --.
- 4. Inactive days show 0h 00m duration instead of dash -.
- 5. Duplicate footer bar rendered inside card.
- 6. Days default to Western weekend (Mon-Fri working, Sat-Sun off).

**Actual Evidence Screenshot:**
![Actual Work Schedule Fixed (6 Mismatches)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_fixed.png)

#### Expected Result (Figma V2 Specification)
- 1. Only 'Copy first day' CTA in header.
- 2. Recurrence dropdowns contain calendar icon.
- 3. Inactive rows show placeholder --:-- -- for timings.
- 4. Inactive rows show dash '-' for duration.
- 5. Zero footer inside card.
- 6. GCC standard work week (Sun-Thu working, Fri-Sat off).

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Work Schedule Fixed Specification](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_work_schedule_fixed.png)

---

### UI-DEFECT-18: Broken Shift Duration Calculation on Manual Input (10:00 AM - 05:00 PM Calculated as 1h 00m)

- **Module:** Work Schedule · Fixed
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** Changing start time manually from 09:00 AM to 10:00 AM with end time 05:00 PM fails to recalculate correctly, erroneously displaying '1h 00m' instead of 7h 00m.

#### Actual Result (Live Portal)
- With start 10:00 AM and end 05:00 PM, row duration displays '1h 00m' and total duration calculates to 8h 00m instead of 42h 00m.

**Actual Evidence Screenshot:**
![Actual Broken Duration Calculation (1h 00m)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_time_calculation_bug.png)

#### Expected Result (Figma V2 Specification)
- 10:00 AM to 05:00 PM must evaluate to exactly 7 hours 0 minutes ('7h 00m'). Total duration must reflect 35h 00m across 5 working days.

**Expected Specification Screenshot (Figma V2):**
![Expected Accurate Duration Calculation (7h 00m)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_time_calculation.png)

---

### UI-DEFECT-19: Missing Hyphen ('-') Fallback Placeholder for 'Day off:' in Footer When 0 Days Off

- **Module:** Work Schedule · Fixed
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** When all 7 days are toggled as working days (0 days off), the footer displays 'Day off: ' followed by empty blank space rather than a clear '-' placeholder.

#### Actual Result (Live Portal)
- Footer renders 'Day off: ' followed by empty whitespace, conflicting with Summary Card which shows 'Days Off: -'.

**Actual Evidence Screenshot:**
![Actual Footer Missing Hyphen Placeholder](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_day_off_missing_hyphen.png)

#### Expected Result (Figma V2 Specification)
- Footer must render 'Day off: -' when 0 days off are configured, matching the Summary Card placeholder convention.

**Expected Specification Screenshot (Figma V2):**
![Expected Hyphen Fallback ('Day off: -')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_day_off_hyphen.png)

---

### UI-DEFECT-20: Toggle Switch Flickering Glitch & Incomplete End-Time Propagation in 'Copy First Day'

- **Module:** Work Schedule · Fixed
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** Clicking 'Copy first day to all working days' causes day toggles to rapidly flicker on and off due to missing trackBy re-renders, and fails to copy the end time from the source row.

#### Actual Result (Live Portal)
- 1. Toggle switches rapidly flicker off and on when clicking 'Copy first day'.
- 2. First day (Mon) time is 09:00 AM - 06:00 PM (8h), but copying to Tue..Sun sets start time to 09:00 AM while end time remains stuck at 05:00 PM, causing row durations to calculate as 8h 00m incorrectly.

**Actual Evidence Screenshot:**
![Actual Toggle Flickering & Partial Time Propagation](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_copy_first_day_and_toggle_flicker.png)

#### Expected Result (Figma V2 Specification)
- 1. Toggle switches remain completely static with zero visual flicker (using trackBy: day.id).
- 2. Both start time (09:00 AM) and end time (06:00 PM) propagate accurately to all working days.

**Expected Specification Screenshot (Figma V2):**
![Expected Static Toggle & Accurate Full Timing Copy](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_copy_first_day_and_static_toggle.png)

---

### UI-DEFECT-21: Work Schedule Footer Severe Layout Collapse, Text Clipping & Trailing Comma Punctuation Bug

- **Module:** Work Schedule · Fixed
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** When alternating recurrence rules are applied across multiple days, the internal footer metrics container collapses, wrapping lines vertically, clipping duration numbers, and terminating with a dangling comma.

#### Actual Result (Live Portal)
- 1. 'Total Duration:' wraps into 4 disjointed vertical lines; the number '56' is vertically clipped by the container overflow.
- 2. 'Day off:' label wraps and text overflows.
- 3. The enumerated day-off list ends with an ungrammatical trailing comma ',' instead of a period '.'.

**Actual Evidence Screenshot:**
![Actual Collapsed Footer & Trailing Comma Bug](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_footer_alignment_and_comma_bug.png)

#### Expected Result (Figma V2 Specification)
- Clean single-line flex layout without wrapping or clipping; all numbers fully visible; day off list formatted with trailing period ('.'). (Or removed entirely per UI-DEFECT-23).

**Expected Specification Screenshot (Figma V2):**
![Expected Clean Single-Line Footer Layout](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_footer_clean_layout.png)

---

### UI-DEFECT-22: Extraneous & Unimplemented 'Preview' Button in Work Schedule Header (Must Be Hidden)

- **Module:** Work Schedule · Fixed
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** A 'Preview' button is rendered in the Work Schedule section header next to 'Copy first day to all working days'. The preview feature was discontinued in the new V2 design and has no backend functionality.

#### Actual Result (Live Portal)
- Header displays an active outline button labeled 'Preview' that does nothing when clicked.

**Actual Evidence Screenshot:**
![Actual Extraneous 'Preview' Button](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_unimplemented_preview_button.png)

#### Expected Result (Figma V2 Specification)
- The 'Preview' button must be completely removed from the DOM or hidden (display: none). Only the primary action 'Copy first day to all working days' should be rendered.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Header (Only 'Copy first day' CTA)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_hidden_preview_button.png)

---

### UI-DEFECT-23: Redundant Internal Bottom Footer in Work Schedule Card (Must Be Removed)

- **Module:** Work Schedule · Fixed
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** The live UI renders a duplicate bottom footer inside the Work Schedule card showing Total Duration and Day off, which is not present in the new Figma V2 specification.

#### Actual Result (Live Portal)
- Work Schedule card contains an internal footer bar displaying 'Total Duration: 35 Hrs 0 Mins' and 'Day off: Fri (2nd, 4th & 5th Friday), Sat, Sun', creating visual duplication against the Summary Card.

**Actual Evidence Screenshot:**
![Actual Redundant Internal Card Footer](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_redundant_work_schedule_footer.png)

#### Expected Result (Figma V2 Specification)
- Work Schedule card must have zero internal footer bar. All metrics (Total Weekly, Days Off, Alternating) belong exclusively in the right-hand Summary Card, leaving the schedule card clean with rounded bottom corners.

**Expected Specification Screenshot (Figma V2):**
![Expected Clean Work Schedule Card Bottom (Figma V2)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_clean_work_schedule_card_figma.png)

---

### UI-DEFECT-24: Missing Alternating Summary Card Metadata Row & Missing Recurrence Notification Banner Card

- **Module:** Summary Card & Work Schedule
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** When alternating week recurrence is selected (e.g. '2nd & 4th only' or '1st & 3rd only'), the UI fails to render the Alternating summary metric and omits the contextual guidance notification banner.

#### Actual Result (Live Portal)
- 1. Summary Card completely omits the 'Alternating' metadata row, showing only Total Weekly, Template Type, Shift Type, Working Days, and Days Off.
- 2. Work Schedule card bottom displays no contextual explanation banner card informing the user of off weeks.

**Actual Evidence Screenshot:**
![Actual Live Screen (Missing Alternating Row & Banner)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_alternating_and_banner.png)

#### Expected Result (Figma V2 Specification)
- 1. Summary Card displays dedicated 'Alternating' row: 'Sat · 2nd & 4th' (or respective day/weeks).
- 2. Work Schedule card bottom renders an informational notification banner card: [Calendar Icon] 'Saturday: 2nd & 4th week of the month — off on the remaining weeks.' with subtle blue tint (#EFF6FF) and border (#BFDBFE).

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Alternating Row & Guidance Banner](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_alternating_summary_and_banner.png)

---

### UI-DEFECT-25: Global Responsiveness Breakpoint Failure across All Functions (< 992px Viewports)

- **Module:** Global Responsive Layout
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** The entire portal layout breaks when viewed on viewports narrower than 992px (tablets, split-screen desktop, high DPI scaling). Media query forces column direction, dropping critical controls below the fold.

#### Actual Result (Live Portal)
- At < 992px width, CSS rule @media (max-width: 991px) .ws-form { flex-direction: column; } triggers: Summary Card is pushed completely beneath the form fold; navigation sidebar disappears without a mobile hamburger menu; schedule day rows clip and overflow horizontally.

**Actual Evidence Screenshot:**
![Actual Responsive Collapse (< 992px Breakpoint)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_responsiveness_layout_collapse.png)

#### Expected Result (Figma V2 Specification)
- Fluid responsive grid layout: Summary Card transforms into a persistent sticky bottom action bar on mobile/tablet viewports; left navigation collapses into an accessible slide-out drawer menu; schedule day inputs wrap cleanly.

**Expected Specification Screenshot (Figma V2):**
*No expected screenshot required*

---

### UI-DEFECT-26: Frontend Payload Serialization Inconsistencies (tenantName in Body, dayEnum String, recurrence String Array)

- **Module:** API / UI Integration
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** Angular frontend serializes client DTO fields incorrectly when calling the shift creation API: injecting redundant tenantName, serializing enum values as strings instead of integers, and serializing recurrence as string names instead of integer arrays.

#### Actual Result (Live Portal)
- 1. Injects extraneous 'tenantName': {'en': 'Attendance', 'ar': 'Attendance'} into POST payload body.
- 2. Serializes 'dayEnum' as string abbreviation (e.g. 'Mon', 'Tue') instead of integer (1..7).
- 3. Serializes 'recurrenceOfMonth' as string array (['First', 'Second', 'Third', 'Fourth', 'Fifth']) instead of integer array ([1, 2, 3, 4, 5]).
- 4. Serializes 'templateType' as string 'Fixed' instead of integer 1.

**Actual Evidence Screenshot:**
![Actual Inconsistent Payload (tenantName & Strings)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_payload_serialization_defects.png)

#### Expected Result (Figma V2 Specification)
- Payload must strictly conform to backend .NET 9 DTO contract:
- 1. Omit tenantName (tenant is extracted from JWT claims).
- 2. Serialize 'dayEnum' as integer (1=Mon, 2=Tue, ..., 7=Sun).
- 3. Serialize 'recurrenceOfMonth' as integer array [1, 2, 3, 4, 5].
- 4. Serialize 'templateType' as integer enum (1=Fixed, 2=Flexible, 3=Split).

**Expected Specification Screenshot (Figma V2):**
![Zoomed Proof of String Enums vs Integer Contracts](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_payload_enums_zoomed.png)

---

### UI-DEFECT-27: Toast Notification Title & Copy Inconsistency against Figma V2 (Common across Fixed, Flexible, and Split Shifts in Creation & Edit Flows)

- **Module:** Shift Templates & Work Schedule (Fixed, Flexible, Split · Create & Edit)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** Upon successfully saving (creating or updating) a Shift Template across any shift type—Fixed, Flexible, or Split—the toast notification uses informal, generic copy rather than the descriptive, professional text specified in Figma V2. In Creation flow, it displays 'Success / Schedule created!'; in Edit flow, it displays 'Success / Schedule updated!' (or 'Schedule created!'). Furthermore, the notification card styling lacks the Figma V2 green status card treatment (#F0FDF4 background with #22C55E icon and dual title/body hierarchy).

#### Actual Result (Live Portal)
- 1. Common across All 3 Shift Types (Fixed, Flexible, Split): The identical generic toast appears regardless of which shift type is configured.
- 2. Common across Both Flows (Creation & Edit): Saving a new shift or modifying an existing shift triggers the same unaligned toast message format ('Success' header with terse body 'Schedule created!' or 'Schedule updated!').
- 3. Copy Mismatch: Live UI uses informal 'Schedule created!' / 'Schedule updated!' instead of Figma V2 'Shift created successfully' / 'Shift updated successfully'.
- 4. Missing Status Card Design: Notification renders as a generic floating banner lacking the Figma V2 green status container (#F0FDF4, border #BBF7D0, #22C55E check-circle icon).

**Actual Evidence Screenshot:**
![Actual Toast ('Success / Schedule created!')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_toast_message_inconsistency.png)

#### Expected Result (Figma V2 Specification)
- 1. Creation Flow (Fixed, Flexible, Split): Toast must render with title 'Shift created successfully' (or 'Work schedule created successfully') and descriptive body 'Shift template has been created successfully'.
- 2. Edit Flow (Fixed, Flexible, Split): Toast must render with title 'Shift updated successfully' (or 'Work schedule updated successfully') and descriptive body 'Shift template has been updated successfully'.
- 3. Status Card Styling: Enclosed in a green status card container (#F0FDF4 background, #BBF7D0 border, #22C55E icon, structured title and body text, with close/dismiss button).

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Toast ('Shift created successfully')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_toast_message_figma.png)

---

### UI-DEFECT-28: Calendar Landing View Table Header & Component Styling Inconsistencies against Figma V2

- **Module:** Company Calendar / Work Schedule
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** On the Calendar landing page 5-week schedule matrix, the table header row and cell components deviate heavily in color, container boundaries, and styling from the Figma V2 specification.

#### Actual Result (Live Portal)
- 1. Table header row (SUN..SAT) is unstyled pure white (#FFFFFF) with 0px borders and no background fill.
- 2. Off-day cells are flat, borderless, plain text floating in white space without pill containers.
- 3. Shift cards are outlined with bright blue borders (#3B82F6), creating high visual clutter across 25 cells.
- 4. Western weekend defaults (SUN & SAT off) are displayed instead of GCC standard (FRI & SAT off).
- 5. Redundant explanatory subtitle paragraph pushes the calendar matrix downwards.

**Actual Evidence Screenshot:**
![Actual Landing Colors (White Header & Flat Off Pills)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_landing_calendar_color_inconsistency.png)

#### Expected Result (Figma V2 Specification)
- 1. Table header row is enclosed in a structured band with subtle neutral fill (#F8FAFC) and 1px solid #E2E8F0 top and bottom dividers.
- 2. Off-day cells are rendered as shaded rounded pill containers (#F8FAFC, border #E2E8F0, text #94A3B8).
- 3. Shift cards have clean white background with subtle neutral grey border (#E2E8F0).
- 4. Saudi/GCC standard weekend (FRI & SAT off) is configured.
- 5. Minimalist header showing title 'Calendar' and tabs without redundant subtitle.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Calendar (Structured Band & Shaded Pills)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_landing_calendar_figma.png)

---

### UI-DEFECT-29: Frontend Injects Hardcoded Default Arabic Name ('ar': 'قالب عمل ثابت') into Payload When Arabic Name is Left Empty

- **Module:** Shift Template Form / Frontend Serialization
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** When a user fills the required English name (e.g. 'UI template') and leaves the optional Arabic name input completely empty, the Angular frontend automatically injects a hardcoded dummy Arabic string 'قالب عمل ثابت' into the request payload. Live backend testing proves the .NET 9 API fully supports omitted or empty Arabic names (HTTP 200 'Fixed work template created'). The frontend must never send a synthetic hardcoded Arabic translation; if the user does not provide an Arabic name, 'ar' must either be omitted or sent as null/empty.

#### Actual Result (Live Portal)
- 1. User leaves Arabic name input empty (placeholder 'الإسكان' visible).
- 2. Frontend injects hardcoded dummy value 'templateName': {'en': 'UI template', 'ar': 'قالب عمل ثابت'} into HTTP POST body.
- 3. The company database now permanently stores a synthetic Arabic name that the user never authorized or typed.

**Actual Evidence Screenshot:**
![Actual Injected Payload ('ar': 'قالب عمل ثابت')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_hardcoded_arabic_payload.png)

#### Expected Result (Figma V2 Specification)
- 1. If the user does not enter an Arabic name, the frontend must NOT inject a dummy or hardcoded value.
- 2. Payload should either omit 'ar' ('templateName': {'en': 'UI template'}) or pass 'ar': null / 'ar': ''.
- 3. Backend accepts omitted/null/empty 'ar' with HTTP 200, preserving true user intent.

**Expected Specification Screenshot (Figma V2):**
![Actual Form Input (Empty Arabic Field in Live UI)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_empty_arabic_form.png)

---

### UI-DEFECT-30: Toast Notification Title 'Error' Not Localized in Arabic Mode (Common across Fixed, Flexible, and Split in Creation & Edit Flows)

- **Module:** Global Localization & Toast Notifications (Fixed, Flexible, Split · Create & Edit)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** When running the application in Arabic language mode (dir='rtl'), submitting a form with missing mandatory fields or validation errors triggers a validation toast notification where the title is rendered in English as 'Error' instead of localized Arabic 'خطأ', while the body message is in Arabic ('الرجاء إدخال اسم قالب العمل'). This defect is common across all three shift types (Fixed, Flexible, and Split) and occurs identically in both Creation and Edit flows. Additionally, several UI elements remain untranslated in English ('AttendanceLog', 'Scheduler', '48h', and time picker meridiem indicators 'AM'/'PM').

#### Actual Result (Live Portal)
- 1. Common across All 3 Shift Types (Fixed, Flexible, Split): Validation failure in Fixed, Flexible, or Split forms triggers the unlocalized English 'Error' title.
- 2. Common across Both Flows (Creation & Edit): Triggering validation during either new template creation or existing template editing produces the identical unlocalized toast.
- 3. Bilingual Discrepancy: Toast notification title displays English 'Error' instead of Arabic 'خطأ', while body message is in Arabic ('الرجاء إدخال اسم قالب العمل').
- 4. Secondary Untranslated Elements: Sidebar navigation links display untranslated English labels 'AttendanceLog' and 'Scheduler'; Summary Card duration metric unit uses English 'h' ('48h') instead of Arabic 'س' / 'ساعة'; time pickers display English 'AM' and 'PM' instead of localized Arabic 'ص' and 'م'.

**Actual Evidence Screenshot:**
![Actual Screen (English 'Error' Title & Untranslated Items in Arabic UI)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_unlocalized_toast_error.png)

#### Expected Result (Figma V2 Specification)
- 1. Toast title must dynamically localize to Arabic 'خطأ' for errors and 'نجاح' for success across all shift types (Fixed, Flexible, Split) in both Creation and Edit flows.
- 2. All navigation sidebar links must be fully translated ('AttendanceLog' -> 'سجل الحضور', 'Scheduler' -> 'المجدول').
- 3. Metric units must adapt to active language ('48 ساعة' or '48 س').
- 4. Time pickers must localize meridiem tokens to 'ص' and 'م' or use 24-hour time format.

**Expected Specification Screenshot (Figma V2):**
![Expected Fully Localized Arabic Interface (Figma V2)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_localized_toast_arabic.png)

---

### UI-DEFECT-31: Work Schedule (Flexible Hours) Card Controls, Layout & Styling Inconsistencies against Figma V2

- **Module:** Work Schedule · Flexible Hours
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** When selecting the 'Flexible' shift type on the Add Shift creation flow, the 'Work Schedule · Flexible hours' configuration card deviates substantially in default state, day order, interactive controls, and visual styling from the approved Figma V2 specification.

#### Actual Result (Live Portal)
- 1. Extraneous & Non-Functional 'Preview' Button: An active 'Preview' button is rendered in the top-right card header (absent in Figma V2).
- 2. Erroneous Default Initialization: Default duration initializes to 0 hours ('Hours per day: 0'), and all 7 days (Mon..Sun) are toggled OFF as 'Weekly Off', resulting in 'Total Weekly: 0h' and 'Working Days: 0' in the Summary Card (Figma V2 initializes with 8h/day and 5 active working days = 40h).
- 3. Western Day Ordering: Days are listed in Western order starting with Monday (Mon..Sun) instead of Saudi/GCC standard Sunday (Sun..Sat).
- 4. Active Day Row Controls Missing: Lacks recurrence calendar icon, lacks inline 'hours per day' label next to the input box, and lacks individual day duration badge ('8h 00m') on the right edge.
- 5. Redundant Internal Footer Bar: Card displays an internal footer bar ('Total Duration: 0 Hrs 0 Mins | Day off: Mon, Tue...') which does not exist in Figma V2.
- 6. Card & Toggle Styling Mismatches: Container boxes lack Figma V2 neutral shaded fill (#F8FAFC) and subtle borders; segmented pill toggle ('Per day' / 'Per week') lacks modern container styling.
- 7. Shift Type Icon & Copy: Uses sync/refresh icon with legacy copy instead of sunburst icon and modern copy ('Set required hours per day or per week').

**Actual Evidence Screenshot:**
![Actual Flexible Hours Live UI (0h Defaults, Mon First, Preview Button & Internal Footer)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_flexible_card_controls.png)

![Additional Actual Evidence](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_work_schedule_flexible.png)

#### Expected Result (Figma V2 Specification)
- 1. Clean Card Header: Remove 'Preview' button from the card header.
- 2. Standard Saudi Default Initialization: Default 'Hours per day' to 8; initialize Sunday through Thursday as active working days (8h/day = 40h total weekly); default Friday and Saturday to 'Weekly Off'.
- 3. GCC Day Sequence: Order days strictly Sunday to Saturday (Sun, Mon, Tue, Wed, Thu, Fri, Sat).
- 4. Structured Active Day Rows: Include recurrence dropdown with calendar lead icon, inline 'hours per day' label, and right-aligned duration calculation badge ('8h 00m').
- 5. Clean Minimalist Container: Remove redundant card internal footer bar; enclose config controls in subtle shaded containers (#F8FAFC, border #E2E8F0).
- 6. Aligned Shift Selector: Display sunburst icon with modern copy 'Set required hours per day or per week'.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Flexible Hours (8h GCC Defaults, Sun First, Structured Controls)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_flexible_card_controls.png)

![Additional Expected Specification](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/Expected Full-Page Flexible Shift Form View (Figma V2))

---

### UI-DEFECT-32: Flexible Hours Input Coerces Empty Value to '0' on Backspace, Suppressing Placeholder Text & Breaking Number Editing

- **Module:** Work Schedule · Flexible Hours
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** When editing the daily duration input in the 'Work Schedule · Flexible hours' section, typing a number (e.g. '6') and subsequently pressing Backspace to clear the field causes the Angular frontend to prematurely coerce the empty string to numeric 0. As a result, the input immediately resets to literal '0' (with cursor positioned as '0|') instead of remaining empty to reveal the intended HTML placeholder text ('hours'). This input coercing bug prevents users from cleanly clearing or replacing duration values without encountering awkward leading zeroes (e.g. typing '8' after backspacing produces '08' or fails to clear), violating standard web form input behavior and obscuring the input placeholder.

#### Actual Result (Live Portal)
- 1. When a day toggle (e.g. Monday) is switched ON, the hours input field defaults to literal numeric '0' instead of standard GCC default hours (8) or clean placeholder.
- 2. When user inputs a value (e.g. '6'), row duration updates to '6h 00m' and total duration updates to '6 Hrs 0 Mins'.
- 3. When user presses Backspace to clear the entered digit '6', the Angular input/model binding automatically coerces empty string ("") to 0 via Number("") || 0 or parseInt() fallback.
- 4. Literal '0' is immediately injected back into the input with the cursor placed after it ('0|'), preventing the field from ever being blank.
- 5. The HTML input placeholder text ('hours') is permanently suppressed and never visible during active editing.
- 6. Attempting to type a new number often results in concatenated values (e.g. '08') or requires manual text selection/highlighting.

**Actual Evidence Screenshot:**
![Actual Bug: Backspace on '6' Snaps Back to '0' (Cursor '0|') Suppressing Placeholder](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_flexible_backspace_coerces_zero.png)

![Additional Actual Evidence](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_flexible_backspace_4step_reproduction.png)

#### Expected Result (Figma V2 Specification)
- 1. Pressing Backspace on an input value must allow the field to become completely empty ('').
- 2. When the field is empty, the input must gracefully display the grey placeholder text 'hours' (as shown in design/prototype state).
- 3. Input binding should maintain null or empty string in reactive form state while user is actively typing, without prematurely coercing empty string to 0 on the 'input' event.
- 4. Recalculation or fallback to 0 should only occur on 'blur' (focus loss) or form submission if left blank, allowing frictionless deletion and re-typing.
- 5. Initial toggle state should default to the master 'Hours per day' value (8 hours per Figma V2) rather than 0.

**Expected Specification Screenshot (Figma V2):**
![Expected Behavior: Input Allows Blank State and Displays Placeholder 'hours'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_flexible_placeholder_hours.png)

---

### UI-DEFECT-33: Missing Range & Format Validation on Flexible Daily Hours Input (Permits 106h/day & 742h/week; Fails 2-Digit Decimal Rule '23.99')

- **Module:** Work Schedule · Flexible Hours
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** The daily hours input fields in 'Work Schedule · Flexible hours' (both master 'Hours per day' and individual day rows) lack any maximum boundary constraints, digit length limits, or decimal format validation. The UI permits users to enter arbitrary numbers exceeding a 24-hour day (e.g. typing '106' hours per day), which cascades across all 7 days to calculate a total weekly duration of '742 Hrs 0 Mins' (exceeding the 168 physical hours in an entire week by over 4.4x). Per business rules and UI requirements, daily hours must be strictly validated to at most 2 digits before the decimal and up to 2 decimal places (e.g. max 23.99 hours), rejecting values >= 24 or > 2 integer digits.

#### Actual Result (Live Portal)
- 1. Master 'Hours per day' and daily row inputs accept arbitrary 3-digit or unlimited numeric inputs without bounds checking.
- 2. User typed '106' into 'Hours per day', and the UI accepted it without displaying any validation error or restricting input.
- 3. The value '106' cascaded across all 7 days (Mon-Sun), each displaying '106' hours per day and row duration '106h 00m'.
- 4. Footer calculation computed 'Total Duration: 742 Hrs 0 Mins', which exceeds the total hours in a week (168 hours) by 574 hours.
- 5. The input fails to enforce the required specification: max 2 digits before decimal, max 2 decimal digits, and max upper limit of 23.99 (e.g. '23.99').

**Actual Evidence Screenshot:**
![Actual Bug: Input Accepts '106' Hours/Day Cascading to '742 Hrs' Weekly](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_flexible_106h_unbounded_validation.png)

#### Expected Result (Figma V2 Specification)
- 1. Daily hours input must enforce strict numeric bounds: Minimum 0.01 (or 0.25) and Maximum 23.99 (or 24.00) hours per day.
- 2. Input format must restrict values to at most 2 integer digits and up to 2 decimal places (Regex: /^(?:[0-9]|[1-9][0-9])(?:\.[0-9]{1,2})?$/ with max 23.99).
- 3. Any attempt to enter values >= 24 or > 2 integer digits (such as '106') must be blocked on input, or flag an inline validation error: 'Daily hours cannot exceed 23.99'.
- 4. Cascaded and calculated weekly duration must never exceed 168 hours (7 days x 24 hours).
- 5. Stepper controls (^ v) and direct input must clamp at 23.99.

**Expected Specification Screenshot (Figma V2):**
![Expected Specification: Bounded 2-Digit Decimal Format (Max 23.99h/day, Max 168h/week)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_flexible_23_99_validation.png)

---

### UI-DEFECT-34: Flexible Hours Duration Conversion & Rounding Flaws (Off-by-One Truncation '0.99'->'0.98', '1h 60m' Overflow, and Negative Hours Accepted '-1h 00m')

- **Module:** Work Schedule · Flexible Hours
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** Live automated UI testing across 36 scenarios (Positive, Boundary Value Analysis, and Negative) on the Flexible Hours duration input revealed three severe calculation and conversion defects in the Angular frontend: 1) Round-Trip Truncation Loop: Entering decimal hours (e.g. '0.99', '1.99', '23.99', '24.00') triggers an internal conversion to minutes via Math.floor(hours * 60) and then back to hours via (minutes / 60), which mutates user input downwards (typing '0.99' becomes '0.98', '24.00' becomes '23.98' with '23h 59m'). 2) Minute Rollover Failure ('1h 60m' bug): Entering '1.999' results in a display of '1h 60m' instead of rolling over 60 minutes into the next hour ('2h 00m'). 3) Negative Hours Permitted: Entering negative values ('-1.00', '-0.99') is accepted without validation, calculating negative duration '-1h 00m' and '-1h 01m'.

#### Actual Result (Live Portal)
- 1. User types '0.99' in master input, but row input mutates to '0.98' (0h 59m) due to round-trip Math.floor(0.99 * 60) / 60 truncation.
- 2. Typing '24.00' is forcibly altered to '23.98' (23h 59m), refusing full 24-hour days.
- 3. Typing '1.999' displays broken duration '1h 60m' (fails to roll over 60 minutes to 2h 00m).
- 4. Entering '-1.00' or '-0.99' calculates negative working durations '-1h 00m' and '-1h 01m'.
- 5. Clearing input or entering leading decimals (.50, .75) snaps value to 0 (UI-DEFECT-32).

**Actual Evidence Screenshot:**
![Actual Bug: Input Mutates '0.99' to '0.98' & Calculates '1h 60m' and Negative Hours](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_flexible_decimal_truncation_loop.png)

#### Expected Result (Figma V2 Specification)
- 1. Two-way binding must preserve user input without downward mutation ('0.99' must stay '0.99').
- 2. Minute conversion must properly roll over: 60 minutes must increment the hour and display '2h 00m', NEVER '1h 60m'.
- 3. Minimum bound min=0.00 must strictly reject negative inputs (-1.00, -0.99).
- 4. Full 24.00 hours must be accepted and calculate '24h 00m'.

**Expected Specification Screenshot (Figma V2):**
![Expected Specification: Preserved Input, Proper Rollover (2h 00m) & Min Bounds](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_flexible_decimal_precision.png)

---

### UI-DEFECT-35: 'Copy first day to all working days' Action Missing in Flexible 'Per week' Mode (Suppresses Recurrence Copying)

- **Module:** Work Schedule · Flexible Hours
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** In the 'Work Schedule · Flexible hours' configuration card, switching the 'Hours are set' segmented toggle from 'Per day' to 'Per week' causes the header action 'Copy first day to all working days' to completely disappear from the DOM. While daily hours inputs are hidden in 'Per week' mode, daily recurrence rules (e.g. 'Every Week', '1st & 3rd only', '2nd & 4th only') are still configured per day across all active rows. By suppressing the 'Copy first day' CTA in 'Per week' mode, users are forced to manually adjust each day's recurrence dropdown individually instead of replicating the pattern in one click. Additionally, this conditional removal causes layout flickering and action button inconsistency in the card header.

#### Actual Result (Live Portal)
- 1. When 'Hours are set' is toggled to 'Per day', the card header displays 'Copy first day to all working days' alongside 'Preview'.
- 2. When 'Hours are set' is toggled to 'Per week', the 'Copy first day to all working days' CTA is completely removed from the card header.
- 3. Days still have individual recurrence dropdowns (e.g. Monday set to '1st & 3rd only', Tuesday set to 'Every Week').
- 4. Users cannot bulk-copy the recurrence pattern from Day 1 to remaining working days, forcing tedious manual configuration of all 6 remaining days.
- 5. Switching between 'Per day' and 'Per week' causes layout shift and inconsistent header actions.

**Actual Evidence Screenshot:**
![Actual Defect: 'Copy first day' CTA Disappears When 'Per week' is Selected](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_flexible_per_week_missing_copy.png)

#### Expected Result (Figma V2 Specification)
- 1. 'Copy first day to all working days' CTA must remain persistently available in both 'Per day' and 'Per week' modes.
- 2. In 'Per week' mode, clicking 'Copy first day' must replicate the active recurrence selection (e.g. '1st & 3rd only') across all active working days.
- 3. The card header layout remains stable without jarring disappearing elements when switching between 'Per day' and 'Per week'.

**Expected Specification Screenshot (Figma V2):**
![Expected Specification: 'Copy first day' Persists in Both 'Per day' & 'Per week'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_flexible_copy_first_day_present.png)

---

### UI-DEFECT-36: CRITICAL BLOCKER IN UI: Flexible 'Per week' Mode Fails to Serialize 'totalWorkDurationInMinutes' & 'workDurationInMinutes', Crashing with 'SomethingWentWrong' (Unable to Test in UI)

- **Module:** Work Schedule · Flexible Hours (Per week)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 19-Nov-2026
- **Description:** CRITICAL QA BLOCKER (UNABLE TO TEST IN UI): When creating a Flexible Work Schedule/Shift Template in 'Per week' mode (flexibleType: 'Weekly'), entering weekly hours (e.g. 168 or 167.98 hours) and clicking 'Add Shift' triggers an unhandled error toast 'Error: SomethingWentWrong'. Code analysis of the Angular bundle (chunk 6992 -> buildFlexibleTemplatePayload) reveals that the frontend calculates totalWorkDurationInMinutes by summing individual daily slot durations (sumTotals). In 'Per week' mode, daily row inputs are hidden from the DOM, leaving all daily durations at 0. The frontend completely fails to bind or convert the master 'Hours per week' input into total minutes (Math.round(weeklyHours * 60)). Consequently, the HTTP POST payload transmits totalWorkDurationInMinutes: 0 and workDurationInMinutes: 0 for all days. The backend .NET 9 API validator (CreateFlexiWorkTemplateCommandValidator) rejects the payload because Weekly flexible templates strictly require totalWorkDurationInMinutes > 0, returning HTTP 400 and triggering the generic unhandled toast error. Because submission always fails, QA is completely blocked from testing Flexible 'Per week' mode end-to-end (creation, calendar projection, employee assignment, and edit mode).

#### Actual Result (Live Portal)
- 1. CRITICAL BLOCKER IN UI: QA is completely unable to test Flexible 'Per week' shift templates end-to-end.
- 2. User sets 'Hours are set' to 'Per week' and enters valid weekly hours (e.g. 167.98h or 168h).
- 3. Summary Card calculates 'Total Weekly: 167h 59m' (or '168h 00m') with 7 working days.
- 4. Clicking 'Add Shift' fails immediately with red error toast: 'Error / SomethingWentWrong'.
- 5. Network inspection reveals the frontend payload transmits totalWorkDurationInMinutes: 0 (or omits it) and workDurationInMinutes: 0 for all 7 days in flexiTimeSlots.
- 6. The master 'Hours per week' value entered by the user is completely dropped and never passed in the request payload.
- 7. Backend rejects totalWorkDurationInMinutes: 0 with HTTP 400 Bad Request, blocking creation and testing of any Flexible Weekly schedule.

**Actual Evidence Screenshot:**
![Actual Bug: 'SomethingWentWrong' on Submit (Payload Drops Weekly Duration & Sends 0)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_flexible_weekly_payload_missing_duration.png)

#### Expected Result (Figma V2 Specification)
- 1. In 'Per week' mode, buildFlexibleTemplatePayload must read the master 'Hours per week' input and convert it to total minutes: Math.round(Number(weeklyHours) * 60).
- 2. For 167.98h, payload must transmit totalWorkDurationInMinutes: 10079; for 168h, transmit totalWorkDurationInMinutes: 10080.
- 3. In flexiTimeSlots, active working days must have isWorkingDay: true with valid recurrence rules and appropriate duration representation.
- 4. Backend accepts the payload with HTTP 200/201 Success: 'Flexible work template created successfully'.
- 5. UI displays success toast and navigates cleanly without throwing 'SomethingWentWrong'.

**Expected Specification Screenshot (Figma V2):**
![Expected Specification: Correct Weekly Minute Serialization (10079m / 10080m) & Successful Save](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_flexible_weekly_payload_contract.png)

---

### UI-DEFECT-37: Flexible Hours Stepper Down Arrow Decrements into Negative Values (-1, -2, -3) Due to Missing 'min=0' Constraint (Applies to Both 'Per day' & 'Per week')

- **Module:** Work Schedule · Flexible Hours (Per day & Per week Controls)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** In the 'Work Schedule · Flexible hours' section, the number inputs for both master 'Hours per day' (in 'Per day' mode) and 'Hours per week' (in 'Per week' mode) fail to configure a minimum boundary (min='0' or [min]='0'). When the input is at 0 (or empty) and the user clicks the stepper Down arrow (v), the input continuously decrements into negative numbers (-1, -2, -3, etc.). Because negative working hours are physically impossible, the input stepper must be strictly constrained to only allowed positive values. The down arrow must clamp and disable at 0 (or 0.00 / 0.01), preventing decrement into negative numbers. Furthermore, the up arrow (^) should clamp at the maximum allowable positive value (23.99 / 24.00 hours for daily, and 168.00 hours for weekly).

#### Actual Result (Live Portal)
- 1. In 'Per day' mode, clicking the Down arrow (v) on the master 'Hours per day' input decrements below 0 into negative integers (e.g. -1, -2, -3).
- 2. In 'Per week' mode, clicking the Down arrow (v) on the master 'Hours per week' input similarly decrements below 0 into negative integers (e.g. -1, -2).
- 3. The number input element lacks HTML/component attributes min='0' and max='24' / max='168'.
- 4. The stepper spinner controls never disable or clamp, allowing users to decrement unbounded into negative numbers and produce invalid negative schedule calculations.

**Actual Evidence Screenshot:**
![Actual Bug: Stepper Down Arrow Decrements to Negative Values (-3h Daily / -1h Weekly)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_flexible_stepper_negative_values.png)

#### Expected Result (Figma V2 Specification)
- 1. Stepper controls on both 'Hours per day' and 'Hours per week' must enforce a strict lower bound of 0 ([min]='0' or min='0.00').
- 2. Clicking the Down arrow (v) must STOP at 0 (or 0.00 / 0.01) and become disabled/inactive, preventing any decrement into negative values.
- 3. Clicking the Up arrow (^) must clamp at the maximum allowable positive threshold (23.99 or 24.00 for daily, 168.00 for weekly).
- 4. Only positive numbers must be permitted through stepper controls or direct typing.

**Expected Specification Screenshot (Figma V2):**
![Expected Specification: Bounded Stepper Controls (min=0.00 Clamped, Down Arrow Disabled at 0)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_flexible_stepper_clamped_positive.png)

---

### UI-DEFECT-38: Backend API Error Toast 'Error / SomethingWentWrong' Completely Unlocalized in Arabic Mode & Leaks Technical Exception Code

- **Module:** Global Localization & Toast Notifications (Arabic Mode · Error Handling)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** In Arabic language mode (dir='rtl'), submitting a shift form that triggers a backend API failure (such as HTTP 400 Bad Request due to missing or invalid payloads like UI-DEFECT-36) pops up an error toast notification at the top-right that is completely unlocalized in English. The toast header displays English 'Error' instead of Arabic 'خطأ', and the toast body displays the raw internal PascalCase technical exception string 'SomethingWentWrong' instead of a human-friendly Arabic message (e.g. 'حدث خطأ غير متوقع، يرجى المحاولة مرة أخرى'). This violates internationalization standards and exposes raw technical code strings directly to end users.

#### Actual Result (Live Portal)
- 1. Complete Absence of Arabic Localization: Despite the entire screen being in Arabic RTL (header 'رواتب سحاب | إنشاء جدول العمل', button 'إضافة وردية'), the error toast contains zero Arabic text.
- 2. Unlocalized Title: Toast title displays English 'Error' instead of Arabic 'خطأ'.
- 3. Leaked Developer Exception Code: Toast body displays raw PascalCase code string 'SomethingWentWrong' without translation or friendly context.
- 4. Triggered across all shift creation/edit forms upon backend API validation rejection.

**Actual Evidence Screenshot:**
![Actual Arabic Screen (English 'Error' Title & Raw PascalCase 'SomethingWentWrong' Leaked)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_somethingwentwrong_unlocalized.png)

#### Expected Result (Figma V2 Specification)
- 1. Localized Toast Title: In Arabic mode, the toast header must dynamically translate to Arabic 'خطأ'.
- 2. User-Friendly Localized Body: The toast body must display a polite, localized Arabic message (e.g. 'حدث خطأ غير متوقع، يرجى المحاولة مرة أخرى' or localized backend validation errors).
- 3. Zero Developer Code Leakage: Technical PascalCase strings (e.g. 'SomethingWentWrong') must never be exposed to users in the UI.
- 4. Toast layout must conform to RTL standards with the icon on the right and dismiss button on the left.

**Expected Specification Screenshot (Figma V2):**
![Expected Specification: Fully Localized Arabic Error Toast (Title 'خطأ' & Friendly Arabic Body)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_arabic_localized_error_toast.png)

---

### UI-DEFECT-39: Calendar Card Working Days Count Miscalculation ('6 working days a week' for 5 Configured Days) & Missing 'Split Shift' Badge and Action Kebab Menu

- **Module:** Company Calendar / Work Schedule (Split Shift Card & Working Days Counter)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** On the Company Calendar / Work Schedule landing view (sp.dev.zoolwork.com/organization/company-schedule/work-schedule), newly created Split Shift template cards exhibit multiple severe display and calculation defects: (1) For a template configured with 5 working days (Sun, Mon, Tue, Wed, Thu @ 8h/day = 40h/wk) and 2 weekly off days (Fri, Sat = 'Off'), the header pill badge miscalculates and displays '6 working days a week' instead of '5 working days a week'; (2) The green shift type badge '[icon] Split Shift' is completely absent from the card header; and (3) The three-dots action kebab menu ('⋮') on the top-right corner of the card header is completely missing, preventing users from editing, duplicating, or deleting the template directly from the card.

#### Actual Result (Live Portal)
- 1. Working Days Count Miscalculation: The header pill badge displays '6 working days a week' despite only 5 days being active working days (Sun-Thu 8h/day = 40h/wk) and Fri & Sat explicitly marked as 'Off'.
- 2. Shift Type Badge Missing: The green pill badge '[icon] Split Shift' is completely absent next to the template title 'Split Schedule'.
- 3. Action Menu Missing: The 3-dots kebab menu ('⋮') is completely omitted from the card header, preventing template management/editing from the card header.

**Actual Evidence Screenshot:**
![Actual Bug: '6 working days a week' for 5 Days, Missing 'Split Shift' Badge & Missing Kebab Menu](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_split_card_wrong_days_and_missing_badge.png)

#### Expected Result (Figma V2 Specification)
- 1. Working Days Count Accurate: The header badge must accurately calculate active working days and display '5 working days a week' (matching 5 active days and 40h/wk total).
- 2. Shift Type Badge Rendered: The green shift type pill '[icon] Split Shift' must render prominently next to the template title as specified in Figma V2 (and consistent with other templates like 'Work Template Name').
- 3. Action Kebab Menu Rendered: The three-dots action menu ('⋮') must be present on the top-right of the card header for template actions (Edit, Duplicate, Delete).

**Expected Specification Screenshot (Figma V2):**
![Expected Specification: Accurate '5 working days a week' Badge, Green 'Split Shift' Pill & '⋮' Kebab Menu](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_split_card_correct_badge_and_menu.png)

---

### UI-DEFECT-40: Calendar & Work Schedule View Page Comprehensive Layout, Header & Shift Card Design Inconsistencies against Figma V2

- **Module:** Company Calendar / Work Schedule (View Page Architecture & Layout)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** A detailed design and layout audit of the Calendar / Work Schedule landing view (sp.dev.zoolwork.com/organization/company-schedule/work-schedule) against the approved Figma V2 design ('Calendar' view) reveals widespread visual and structural inconsistencies: (1) Missing Page Header shell: lacks the '← Back' breadcrumb link, the prominent H1 'Calendar' title, and the explanatory subtitle ('Calendar information provides details about the company's working schedule, holiday list, and yearly calendar.'); (2) Missing Shift Type Badge: the green rounded badge '[icon] Split Shift' is completely absent beside template titles; (3) Miscalculated Working Days: header pill displays '6 working days a week' for a 5-day schedule; (4) Missing Action Menu: the three-dots kebab menu ('⋮') on the card header is missing; (5) Shift Timing Typography Breakdown: split shift intervals are broken into 3 cramped, stacked lines ('09:00-13:00 ·' / '17:00-21:00' / '8h') instead of Figma's clean single-line format ('08:00–12:00 · 12:01–16:00' with en-dash and middle dot) + duration on line 2; (6) Cell Border Clutter: active cells use heavy, high-contrast blue borders (#2563EB) rather than Figma's neutral border (#CBD5E1); and (7) Off-Day Symmetry Failure: 'Off' days are rendered as flat, borderless text instead of uniform rounded rectangular container cards matching the dimensions of shift cells.

#### Actual Result (Live Portal)
- 1. Page Header Missing: The page directly starts with tab headers ('Work Schedule | Holiday List | Yearly Calendar'), omitting the '← Back' link, 'Calendar' title, and explanatory subtitle.
- 2. Shift Type Badge Omitted: Shift cards omit the green rounded pill badge '[icon] Split Shift' specified in Figma.
- 3. Working Days Count Miscalculated: The badge displays '6 working days a week' even though only 5 days (Sun-Thu 8h/day = 40h/wk) are working days and Fri/Sat are Off.
- 4. Card Action Kebab Menu Missing: The three-dots menu ('⋮') is completely absent from the top-right of the card header.
- 5. Timing Typography Cramping: Split shift timings are stacked across 3 lines per cell, causing vertical bloating and clutter across the 5-week schedule matrix.
- 6. Cell Border Visual Weight: Active shift cells are outlined with dark blue borders (#2563EB), violating the neutral grey border (#CBD5E1) design.
- 7. Off Cells Lack Containers: 'Off' day cells are unbordered, flat text, breaking grid symmetry with active shift cells.

**Actual Evidence Screenshot:**
![Actual View Page (Missing Header, 3-Line Timings, Wrong Days Count, Missing Badges & Menu)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_view_page_design_mismatch.png)

#### Expected Result (Figma V2 Specification)
- 1. Complete Page Header: Render '← Back' navigation link, large title 'Calendar', and description 'Calendar information provides details about the company's working schedule, holiday list, and yearly calendar.' above tab headers.
- 2. Shift Type Badge: Prominently render the green rounded pill badge '[icon] Split Shift' next to template title.
- 3. Accurate Working Days Badge: Dynamically calculate and display '5 working days a week' for 5 active days.
- 4. Action Kebab Menu: Render '⋮' menu button on the top-right of the card header for Edit, Duplicate, and Delete actions.
- 5. Clean Timing Typography: Render split shift intervals horizontally on a single line ('08:00–12:00 · 12:01–16:00') using en-dash and middle dot, followed by duration on line 2 ('7h 59m').
- 6. Neutral Borders & Subtle Styling: Shift cells styled with subtle 1px #CBD5E1 borders.
- 7. Containerized Off Cells: Render 'Off' days in full-size rounded container cards matching the shape and dimensions of shift cells.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 View Page (Header Shell, Single-Line Timings, '5 working days', Badges & Menu)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_view_page_figma_v2.png)

---

### UI-DEFECT-41: Edit Shift UI & Form Field Labels Inconsistencies against Figma V2 ('EditShift' Title, 'Name/Code' Labels, Missing Code Immutability Notice & Missing Copy/Preview Actions)

- **Module:** Work Schedule Templates · Edit Shift Mode (/attendance/ShiftsRotation/templates/edit/...)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** Exploratory testing and design verification of the Edit Shift page against the approved Figma V2 design reveals multiple severe label, typography, and functional component omissions: (1) Page Header Typo: Header renders 'EditShift' with missing whitespace between words instead of 'Edit Shift'; (2) Incorrect Form Field Labels: Field headers display generic 'Name' and 'Code' instead of Figma's enterprise labels 'Work Template Name' and 'Work Template Code'; (3) Missing Immutability Helper Notice: Under the disabled/immutable code input, Figma specifies the helper notice 'The code cannot be changed after the work template is created.', which is completely missing in the live UI; (4) Missing Header Actions: 'Work Schedule · Fixed' card omits the 'Copy first day to all working days' link and 'Preview' button; (5) Shift Type Card Icons & Subtitles: Flexible displays sun icon + 'Set required hours per day or per week' (Figma: refresh loop icon + 'Employee start at any time, ensuring that required hours are met'), and Split Shift displays '<>' code icon + 'Two or more work intervals separated by breaks' (Figma: split arrows + 'Two shifts in a day with long break in between'); (6) Dropdown Clutter: Live day rows clutter recurrence dropdowns with redundant calendar icons inside 'Every Week'.

#### Actual Result (Live Portal)
- 1. Page Title Concatenation: Page title renders 'EditShift' without a space between 'Edit' and 'Shift'.
- 2. Field Labels Incorrect: Displays abbreviated 'Name' and 'Code' instead of Figma's 'Work Template Name' and 'Work Template Code'.
- 3. Missing Code Immutability Warning: No explanatory helper text under the disabled code input ('The code cannot be changed after the work template is created.').
- 4. Missing Schedule Actions: 'Copy first day to all working days' link and 'Preview' button are absent from the Work Schedule card header.
- 5. Shift Type Icons & Copy Mismatch: Flexible displays sun icon [sun] with outdated copy, and Split Shift displays code icon [<>] with outdated copy.
- 6. Dropdown Visual Clutter: Every Week recurrence selector displays redundant internal calendar icon.

**Actual Evidence Screenshot:**
![Actual Edit Shift UI ('EditShift' Title, 'Name/Code' Labels, Missing Helper Text & Actions)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_edit_shift_ui_and_labels_mismatch.png)

#### Expected Result (Figma V2 Specification)
- 1. Proper Page Title: Render 'Edit Shift' with standard whitespace separation and 'V1.73' version badge.
- 2. Standard Field Labels: Render 'Work Template Name' and 'Work Template Code' as specified in Figma V2.
- 3. Immutability Helper Text: Render 'The code cannot be changed after the work template is created.' under Work Template Code.
- 4. Work Schedule Header Actions: Include 'Copy first day to all working days' blue action link and 'Preview' button.
- 5. Accurate Shift Type Cards: Flexible displays refresh loop icon with 'Employee start at any time...', Split Shift displays split arrows with 'Two shifts in a day...'.
- 6. Clean Day Rows: Recurrence dropdown renders clean text 'Every Week' with chevron, without redundant calendar icons.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Edit Shift Specification (Proper Labels, Helper Text, Actions & Icons)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_edit_shift_figma_v2.png)

---

### UI-DEFECT-42: Version History ('سجل الإصدارات') Audit Trail Entries, Metadata Keys & Timestamps Completely Unlocalized in Arabic Mode

- **Module:** Company Calendar / Work Schedule (Version History · 'سجل الإصدارات' Localization)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** On the Version History landing page (/organization/company-schedule/work-schedule/version-history), when operating in Arabic RTL mode ('سجل الإصدارات'), the entire audit trail log is rendered in hardcoded English: (1) Initial creation description renders hardcoded English 'Work template created' instead of Arabic 'تم إنشاء جدول العمل'; (2) Change event metadata keys ('Work Type:', 'Day off:', 'Timings Changed', 'Weekly hours:') bypass Arabic localization; (3) Entity names inside diff strings (e.g. shift types 'Fixed', 'Flexible' and day abbreviations 'Thu', 'Fri', 'Sat', 'Sun') remain in English; (4) Timestamp column displays English Gregorian month abbreviations ('Nov') and English period ('pm') with scrambled RTL syntax ('Nov 2026, 5:26pm 19').

#### Actual Result (Live Portal)
- 1. Audit Log Unlocalized in Arabic UI: Even though the page title ('سجل الإصدارات') and action button ('عرض') are in Arabic, all audit log descriptions are 100% in English.
- 2. Hardcoded English Creation Event: Version 1.0 displays 'Work template created' instead of Arabic 'تم إنشاء جدول العمل'.
- 3. Unlocalized Metadata Keys & Diffs: Versions 2.0 & 3.0 display English change logs: 'Work Type: Fixed → Flexible · Day off: Thu–Sat → Sat–Sun · Timings Changed · Weekly hours: 34h → 50h'.
- 4. English Day & Shift Names: Days ('Thu', 'Fri', 'Sat', 'Sun') and shift archetypes ('Fixed', 'Flexible') are not translated in change summaries.
- 5. Date Formatting Flaw: Timestamps use English month 'Nov' and 'pm' with scrambled RTL syntax ('Nov 2026, 5:26pm 19') instead of Arabic DatePipe.

**Actual Evidence Screenshot:**
![Actual Version History (100% English Audit Strings, Unlocalized Keys & Scrambled Date)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_version_history_arabic_unlocalized.png)

#### Expected Result (Figma V2 Specification)
- 1. Fully Localized Audit Logs: All change events must pass through Arabic translation dictionaries (e.g. 'نوع الوردية: ثابتة ← مرنة · أيام العطلة: الخميس–السبت ← السبت–الأحد · تم تعديل الأوقات · الساعات الأسبوعية: 34 س ← 50 س').
- 2. Localized Creation Event: Version 1.0 must display 'تم إنشاء جدول العمل'.
- 3. Localized Days & Shift Archetypes: Shift types ('ثابتة' / 'مرنة') and days ('الخميس', 'الجمعة', 'السبت', 'الأحد') must be translated in change logs.
- 4. Arabic DatePipe Formatting: Timestamps must use Arabic locale formatting ('19 نوفمبر 2026، 5:26 م') with proper RTL syntax.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Specification (Fully Localized Arabic Audit Trail & Proper Dates)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_version_history_arabic_localized.png)

---

### UI-DEFECT-43: Angular SPA Routing Flaw: Stacking Duplicate Page Headers & Duplicate System Version Topbars ('V1.73') on Version History Navigation (Disappears upon F5 Refresh)

- **Module:** Company Calendar / Work Schedule (Routing, Navigation Shell & Version History)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** When navigating to the Version History screen (/organization/company-schedule/work-schedule/version-history) from the template card's three-dots action menu ('⋮' -> 'Version History'), an Angular router outlet lifecycle flaw prevents the parent Calendar view shell from unmounting. As a result, the parent 'Calendar' header (with '← Back', 'Calendar' title, subtitle, and tabs) remains permanently stuck in the DOM, while the child 'Version History' page (with breadcrumb 'Calendar / Version History', title 'Version History', and table) is rendered directly underneath. This produces double vertically stacked page titles and duplicate system topbars ('V1.73', bell icon, globe icon, avatar) on the same screen. Crucially, this defect occurs strictly during client-side SPA router navigation; performing a hard browser refresh (F5) directly on the URL correctly loads a single clean header, proving an underlying router hierarchy and component teardown failure.

#### Actual Result (Live Portal)
- 1. Stuck Parent Header: Navigating from the Calendar view card menu leaves the parent 'Calendar' header and tabs stuck at the top of the viewport.
- 2. Double Stacked Page Titles: Both 'Calendar' (Parent) and 'Version History' (Child) titles render concurrently in the same view.
- 3. Duplicate System Topbars: System version indicator 'V1.73', notification bell, language switcher globe, and user profile avatar render twice in vertical succession.
- 4. SPA Routing Inconsistency: Defect occurs on first-time client-side router navigation, but disappears after hard page reload (F5), confirming a router outlet teardown failure in Angular.

**Actual Evidence Screenshot:**
![Actual Routing Defect (Duplicate Stacked Headers & Duplicate 'V1.73' Topbars on Navigation)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_version_history_duplicate_stacked_headers.png)

#### Expected Result (Figma V2 Specification)
- 1. Clean Component Teardown: Navigating to '/version-history' must cleanly unmount and destroy the parent Calendar header and tab container.
- 2. Single Header Shell: Version History must render as a standalone view with only its own breadcrumb and H1 title ('Version History').
- 3. Single Root Topbar: Only one system version indicator ('V1.73') and utility header bar must render at the root application layout.
- 4. Consistent Viewport State: Viewport state must be identical whether arrived at via in-app router navigation or direct URL hard refresh.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Specification (Clean Single Header Shell & Seamless Route Transition)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_version_history_clean_single_header.png)

---

### UI-DEFECT-44: Company Holiday List Table Layout & Architecture Gaps against Figma V2 (Missing 'Duration' Column, Missing Per-Row 'Status' Badges, Missing 'Copy Previous Year' Action, and Plural Label Mismatch)

- **Module:** Company Calendar / Company Holiday List (sp.dev.zoolwork.com/organization/company-schedule/holiday-list)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** Comprehensive functional and visual evaluation of the Company Holiday List against Figma specification '1 Holidays Creation (Company)' (Node 9135-104238) reveals critical structural layout omissions in the main holiday table and action bar:
1. Missing 'Duration' Column: In Figma V2, every holiday row prominently displays a calculated 'Duration' column (e.g. '1 Day', '2 Days', '3 Days'). In the live table, this column is completely omitted (only 'Name', 'Type', 'Date' exist).
2. Missing Per-Row 'Status' Column: In Figma V2, each holiday row carries an independent status badge ('Draft' or 'Published'). In the live UI, the table lacks a 'Status' column; publication status is only tracked globally as a top banner warning ('Unpublished Changes' / 'You have pending changes').
3. Missing 'Copy Previous Year' Action: In Figma V2 (Row 1 & Row 5), both the empty state landing and the populated holiday table action bar feature a primary 'Copy Previous Year' action allowing administrators to import the previous calendar year. In the live UI, this action is completely missing from both views, forcing manual re-entry.
4. Button Label Pluralization Mismatch: The empty state button is labeled 'Add Holidays' (plural), whereas Figma V2 specifies '+ Add Holiday' (singular).

#### Actual Result (Live Portal)
- 1. Live table headers are restricted to ['Name', 'Type', 'Date']; 'Duration' column is completely missing.
- 2. Table omits per-row publication 'Status' badges ('Draft' / 'Published').
- 3. 'Copy Previous Year' action button is completely absent from both empty state landing and top action bar.
- 4. Primary CTA button displays plural 'Add Holidays' instead of Figma singular '+ Add Holiday'.

**Actual Evidence Screenshot:**
![Actual Holiday Table Gaps (Missing 'Duration' & 'Status' Columns; Missing 'Copy Previous Year')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_holiday_table_layout_gaps.png)

#### Expected Result (Figma V2 Specification)
- 1. Table headers must conform to Figma V2: ['Holiday Name', 'Holiday Type', 'Duration', 'Dates', 'Status', Actions].
- 2. 'Duration' column must compute and display total holiday length (e.g. '1 Day', '2 Days').
- 3. 'Status' column must render individual status chips ('Draft' in neutral; 'Published' in green).
- 4. 'Copy Previous Year' action button must be rendered on empty state and top action bar.
- 5. Action button label must be singular '+ Add Holiday'.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Specification (Complete Columns, Duration, Status Badges & 'Copy Previous Year')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_holiday_table_figma_v2.png)

---

### UI-DEFECT-45: Row Action Kebab Menu '⋮' Permanently Disabled for Past Holidays in Current Year, Completely Blocking Edit and Delete Operations without Tooltip or User Guidance

- **Module:** Company Calendar / Company Holiday List (Row Actions & Lifecycle Permissions)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** In the Company Holiday List table, the action kebab menu ('⋮') is hardcoded to be disabled (disabled='', class='p-disabled') for any holiday whose start date has passed (startDate < today), via the Angular component method 'isPastHolidayInCurrentYear(a)'. As demonstrated on company Attendance 12, a holiday created for 15 Nov 2026 - 16 Nov 2026 renders with a completely disabled, unclickable kebab button, whereas a future holiday (30 Nov 2026) enables the menu. This creates a severe administrative blocker: company administrators cannot edit, view details, rectify typos, or delete past holidays created in error. Furthermore, no disabled tooltip, helper text, or visual affordance is provided to explain to the user why the action is disabled. In Figma V2 (Row 3 & Row 4), the kebab menu '⋮' remains accessible across the list for administrative maintenance with proper audit trail controls.

#### Actual Result (Live Portal)
- 1. Past holidays in the current year have their row action button permanently disabled (disabled='', class='p-disabled').
- 2. Clicking the kebab button produces no response; administrators cannot access 'Edit' or 'Delete'.
- 3. Zero tooltip, hover state, or informational banner explains why the row is locked.
- 4. Any clerical error in a past date cannot be corrected or deleted by company administrators.

**Actual Evidence Screenshot:**
![Actual Kebab Action Lock (Kebab Disabled for Past Holidays in Current Year; Edit/Delete Blocked)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_past_holiday_kebab_disabled.png)

#### Expected Result (Figma V2 Specification)
- 1. Kebab menu '⋮' must remain active across all holidays in accordance with Figma V2.
- 2. Clear tooltip and confirmation flow must protect historical audit trails without disabling row actions entirely.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Specification (Accessible Kebab Menu with Edit & Delete Workflows)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_kebab_actions_available.png)

---

### UI-DEFECT-46: Holiday Creation Modal Silent Validation Failure on Incomplete/Empty Submission (Submit Button Triggers No API Call, Zero Inline Errors, and No Toast Feedback)

- **Module:** Company Calendar / Company Holiday List ('Add Holidays' Creation Modal)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** In the 'Add Holidays - 2026' creation modal, clicking the 'Submit' button when required fields are empty (e.g. 'Holiday Name', 'Holiday Type', 'Start Date', 'End Date') or when an extra row has been added via '+ Add Holiday' but left unfilled triggers a completely silent failure. The 'Submit' button remains visually enabled, no HTTP API request is dispatched to the backend, no red border highlights or inline error labels appear beneath invalid inputs, and no toast notification is displayed. The modal remains indefinitely open without communicating to the user what went wrong or which specific inputs need attention.

#### Actual Result (Live Portal)
- 1. Clicking 'Submit' on empty/incomplete modal produces zero visual feedback or reaction.
- 2. No red input validation borders or helper error texts appear beneath empty fields.
- 3. No toast notification or error banner is triggered.
- 4. Submit button does not disable or display a loading/invalid state.

**Actual Evidence Screenshot:**
![Actual Modal Silent Validation Failure (Submit Clicked on Empty Form; No Red Borders or Toast)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_holiday_modal_silent_validation.png)

#### Expected Result (Figma V2 Specification)
- 1. Form must validate all mandatory inputs upon submission and highlight errors with red borders and helper copy.
- 2. Multi-row empty rows must be highlighted or ignored gracefully.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Validation Specification (Clear Visual Feedback on Mandatory Fields)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_modal_validation_feedback.png)

---

### UI-DEFECT-47: Holiday Modal & Confirmation Dialog Copy Inconsistencies against Figma V2 (Grammatical Typo: Missing Question Mark in Delete Prompt, Abbreviated Modal Titles, and Subtext Gaps)

- **Module:** Company Calendar / Company Holiday List (Confirmation Dialogs & Modal Copy)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 19-Nov-2026
- **Description:** Dialog and modal copy across the holiday management lifecycle deviates from the Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238) with notable grammatical and typographical defects:
1. Delete Confirmation Prompt Missing Question Mark: In the Delete confirmation modal, the confirmation sentence reads: 'Are you sure you want to delete this holiday' with a missing question mark ('?') at the end.
2. Abbreviated Modal Title: The Delete modal title is abbreviated to 'Delete' instead of the Figma V2 title 'Delete Holiday'.
3. Publish Confirmation Title & Button Copy: In the live UI, the publish dialog is titled 'Publish Holidays' with buttons 'Cancel' and 'Confirm', whereas Figma V2 specifies title 'Publish Holiday List?' with buttons 'Cancel' and 'Publish'.
4. Add Modal Title Concatenation: Modal title is rendered as 'Add Holidays - 2026' rather than the clean Figma V2 title 'Add Holiday'.

#### Actual Result (Live Portal)
- 1. Delete confirmation prompt text lacks a question mark: 'Are you sure you want to delete this holiday'.
- 2. Delete modal header displays abbreviated 'Delete' instead of 'Delete Holiday'.
- 3. Publish modal uses title 'Publish Holidays' and action button 'Confirm'.
- 4. Creation modal title concatenates year: 'Add Holidays - 2026'.

**Actual Evidence Screenshot:**
![Actual Delete Dialog Typo (Missing '?' in Prompt; Abbreviated Title 'Delete')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_delete_holiday_modal_typo.png)

#### Expected Result (Figma V2 Specification)
- 1. Confirmation prompt must include question mark: 'Are you sure you want to delete this holiday?'.
- 2. Modal title must be 'Delete Holiday'.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Dialog Specification (Proper Punctuation '?' and Consistent Titles)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_delete_holiday_figma_v2.png)

---

### UI-DEFECT-48: Missing Arabic Holiday Name ('holidayName.ar') Input Field in Add Holiday Creation Modal

- **Module:** Company Calendar / Holiday List - Add Holidays Modal (i18n & Data Contract)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 20-Nov-2026
- **Description:** When adding new company holidays via the Add Holidays modal in the web portal, the modal form provides only a single text field labeled 'Name' (which only serializes the English name). There is no dedicated input field, tab, or bilingual toggle for entering the Arabic holiday name ('holidayName.ar'). Consequently, holiday entries created via UI lack an Arabic name, displaying empty or falling back to raw English text when the portal is switched to Arabic RTL mode. Enterprise multi-locale compliance mandates bilingual support for Saudi/GCC labor portal requirements.

#### Actual Result (Live Portal)
- 1. Add Holidays modal provides only a single 'Name' field (mapped to English name).
- 2. Form lacks any input field or bilingual toggle for Arabic holiday name ('holidayName.ar').
- 3. Created holidays appear blank or unlocalized in Arabic portal view.

**Actual Evidence Screenshot:**
![Live Add Holidays Modal Lacking Arabic Name ('holidayName.ar') Input Field](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_add_holiday_missing_arabic_name.png)

#### Expected Result (Figma V2 Specification)
- 1. Form must support bilingual entry for both English and Arabic holiday names per enterprise requirements.
- 2. In Arabic locale, an Arabic name field ('اسم العطلة') must be provided, serializing 'holidayName.ar' in the POST payload.
- 3. In English locale, either parallel dual inputs ('Name (EN)' & 'Name (AR)') or dynamic locale-aware inputs must be available.

**Expected Specification Screenshot (Figma V2):**
![Expected Bilingual Holiday Name Support in Add Holiday Modal](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_add_holiday_missing_arabic_name.png)

---

### UI-DEFECT-49: Primary 'Submit' Button Remains Enabled on Unfilled / Blank Add Holiday Form

- **Module:** Company Calendar / Holiday List - Add Holidays Modal (Form Reactivity & Validation)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 20-Nov-2026
- **Description:** In the Add Holidays modal, the primary 'Submit' action button remains active, highlighted, and clickable immediately upon opening, even when all row fields (Name, Type, Start Date, End Date) are completely blank. Clicking 'Submit' performs no field-level error highlighting and sends empty/invalid requests. In reactive Angular forms, the submission button must strictly observe '[disabled]="form.invalid"' until all required fields pass validation.

#### Actual Result (Live Portal)
- 1. 'Submit' button is enabled by default on initial open with completely empty fields.
- 2. No reactive form validation prevents the user from clicking Submit on a blank form.
- 3. Premature clicks produce silent failures or unhandled server 400 Bad Request responses.

**Actual Evidence Screenshot:**
![Live Modal: 'Submit' Button Active & Enabled on Unfilled / Blank Form](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_add_holiday_submit_enabled_unfilled.png)

#### Expected Result (Figma V2 Specification)
- 1. 'Submit' button must remain disabled ('[disabled]="form.invalid"') until all required fields (Holiday Name, Holiday Type, Start Date, End Date) in all rows are validly filled.
- 2. Visual styling must display a muted disabled state (opacity 0.5, cursor: not-allowed).
- 3. Re-enable dynamically only when form validation passes.

**Expected Specification Screenshot (Figma V2):**
![Expected Disabled Submit Button State Until All Fields Validated](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_add_holiday_submit_enabled_unfilled.png)

---

### UI-DEFECT-50: Misleading Empty State Subtext on Historical / Past Years ("Add holidays for the selected year.")

- **Module:** Company Calendar / Holiday List - Past Years View (Empty State UX)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 20-Nov-2026
- **Description:** When filtering or viewing historical/past years (e.g. 2025) where no holidays are registered, the empty state displays: "No holidays added / Add holidays for the selected year." However, the system intentionally restricts and hides the "+ Add Holiday" button for past years to preserve historical attendance integrity. Directing users to "Add holidays for the selected year" when no add action is available creates confusion and user frustration.

#### Actual Result (Live Portal)
- 1. Past year empty state displays actionable directive: "Add holidays for the selected year."
- 2. The '+ Add Holiday' button is not available or disabled for past years, making the prompt contradictory and impossible to fulfill.

**Actual Evidence Screenshot:**
![Live Past Year Empty State with Contradictory Actionable Subtext](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_past_year_misleading_empty_state_copy.png)

#### Expected Result (Figma V2 Specification)
- 1. Empty state copy for historical / past years must be purely descriptive and non-actionable.
- 2. Recommended copy: "No holidays were recorded for this year." (or "No holidays added for the selected year.") without any directive instructing the user to add holidays.

**Expected Specification Screenshot (Figma V2):**
![Expected Descriptive, Non-Actionable Empty State Copy for Past Years](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_past_year_misleading_empty_state_copy.png)

---

### UI-DEFECT-51: Premature Remove Row Icon ('⊖') Rendered on Initial / Single Row in Add Modal

- **Module:** Company Calendar / Holiday List - Add Holidays Modal (Row Controls & Layout)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 20-Nov-2026
- **Description:** In the Add Holidays modal, the initial row (Row 1) immediately displays a disabled remove row icon ('⊖') on the right. According to Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), Row 1 should not display any remove icon; the remove button should only appear when two or more rows exist (on newly added rows 'index > 0'), ensuring a clean layout and preventing confusion over whether the initial row can be deleted.

#### Actual Result (Live Portal)
- 1. Initial single row (Row 1) renders a disabled remove icon ('⊖') taking up unnecessary visual clutter.
- 2. Discrepancy against Figma V2 where Row 1 has no trailing remove button.

**Actual Evidence Screenshot:**
![Live Modal Row 1 with Premature Remove Icon vs Figma V2 Clean Row 1](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_holiday_remove_icon.png)

#### Expected Result (Figma V2 Specification)
- 1. Per Figma V2 design, the initial row (Row 1) must render cleanly without any remove button.
- 2. Remove icons ('⊖') should only appear once additional rows are appended via '+ Add Holiday' ('rows.length > 1').

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Design: Clean Single Row with Remove Button Only on Subsequent Rows](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_holiday_remove_icon.png)

---

### UI-DEFECT-52: Column Header Mislabeled as Generic 'Name' Instead of Figma V2 'Holiday Name'

- **Module:** Company Calendar / Holiday List - Add Holidays Modal (Table Headers)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 20-Nov-2026
- **Description:** In the Add Holidays modal table, the first column header is labeled with the generic title 'Name' instead of 'Holiday Name' as specified in Figma V2 design ('1 Holidays Creation (Company)', Node 9135-104238). Furthermore, the input placeholder inside the field is 'Holiday Name', creating an inconsistent label-to-placeholder hierarchy where the placeholder is more descriptive than the column header.

#### Actual Result (Live Portal)
- 1. Column 1 header is labeled as generic 'Name'.
- 2. Inconsistent with the main Holiday List table and Figma V2 specification.

**Actual Evidence Screenshot:**
![Live Header 'Name' vs Figma V2 Specification 'Holiday Name'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_holiday_name_label.png)

#### Expected Result (Figma V2 Specification)
- 1. Column 1 header must read 'Holiday Name' matching Figma V2 design.
- 2. Input placeholder should guide user input (e.g. 'e.g. National Day') or maintain consistent hierarchy.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Design: Column 1 Header Labeled 'Holiday Name'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_holiday_name_label.png)

---

### UI-DEFECT-53: Holiday Type Dropdown Placeholder Displays 'Holiday Type' Instead of Figma V2 'Select Type'

- **Module:** Company Calendar / Holiday List - Add Holidays Modal (Dropdown Selectors)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 20-Nov-2026
- **Description:** In the Add Holidays modal, the unselected dropdown selector in Column 2 displays placeholder text 'Holiday Type' with a dropdown arrow. Per Figma V2 design ('1 Holidays Creation (Company)', Node 9135-104238), the dropdown placeholder must be action-oriented: 'Select Type', while the column header is 'Type' (or 'Holiday Type'). Displaying 'Holiday Type' inside the dropdown box duplicates the header and deviates from the Figma component standard.

#### Actual Result (Live Portal)
- 1. Dropdown placeholder displays 'Holiday Type'.
- 2. Deviates from Figma V2 action-oriented placeholder 'Select Type'.

**Actual Evidence Screenshot:**
![Live Dropdown Placeholder 'Holiday Type' vs Figma V2 'Select Type'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_type_dropdown_placeholder.png)

#### Expected Result (Figma V2 Specification)
- 1. Dropdown placeholder text must read 'Select Type' in its unselected state per Figma V2 specification.
- 2. Column header remains 'Type' or 'Holiday Type'.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Component Standard: Action-Oriented Placeholder 'Select Type'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_type_dropdown_placeholder.png)

---

### UI-DEFECT-54: Modal Column Headers 'Start Date' & 'End Date' Hardcoded in English in Arabic Mode

- **Module:** Company Calendar / Holiday List - Add Holidays Modal (Arabic RTL Localization)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 20-Nov-2026
- **Description:** When navigating the application in Arabic RTL mode, the Add Holidays modal ('إضافة عطلات - 2026') displays Column 3 and Column 4 headers hardcoded in English as 'Start Date' and 'End Date'. While the modal title, submit buttons, and first two column headers ('الاسم', 'النوع') are localized, the date headers remain in English due to hardcoded template strings rather than i18n translation tokens.

#### Actual Result (Live Portal)
- 1. Column 3 header displays English 'Start Date' in Arabic RTL mode.
- 2. Column 4 header displays English 'End Date' in Arabic RTL mode.

**Actual Evidence Screenshot:**
![Live Arabic Modal with Hardcoded English 'Start Date' & 'End Date' Headers](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_holiday_modal_arabic_unlocalized_dates.png)

#### Expected Result (Figma V2 Specification)
- 1. Column 3 header must be localized to: 'تاريخ البدء' (or 'تاريخ البداية').
- 2. Column 4 header must be localized to: 'تاريخ الانتهاء' (or 'تاريخ النهاية').
- 3. Angular template must bind i18n translation keys with translate pipe.

**Expected Specification Screenshot (Figma V2):**
![Expected Fully Localized Arabic Modal Date Headers ('تاريخ البدء' / 'تاريخ الانتهاء')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_holiday_modal_arabic_unlocalized_dates.png)

---

### UI-DEFECT-55: End Date Fails to Auto-Populate When Start Date is Selected or Changed

- **Module:** Company Calendar / Holiday List - Add Holidays Modal (Datepicker Reactivity)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 20-Nov-2026
- **Description:** In the Add Holidays modal, when a user selects a Start Date (e.g. '16 Nov 2026'), the End Date field does not automatically pre-populate with the selected Start Date. Since the overwhelming majority of statutory and company holidays are single-day observances, enterprise UX patterns and Figma specifications require End Date to automatically synchronize with Start Date upon initial selection, while allowing the user to subsequently extend End Date for multi-day spans. Requiring users to open the datepicker twice for single-day holidays increases input fatigue and error rates.

#### Actual Result (Live Portal)
- 1. Selecting a Start Date leaves the End Date field completely unpopulated ('DD / MM / ...').
- 2. Changing an already selected Start Date does not update End Date, forcing redundant manual datepicker interactions.

**Actual Evidence Screenshot:**
![Live Modal: Start Date Selected ('16 Nov 20...'), End Date Remains Empty Placeholder](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_holiday_modal_end_date_not_prepopulated.png)

#### Expected Result (Figma V2 Specification)
- 1. Selecting Start Date should automatically populate End Date with the same date if End Date is blank or equal to previous Start Date.
- 2. Datepicker minDate for End Date must dynamically clamp to Start Date to prevent inverted ranges.

**Expected Specification Screenshot (Figma V2):**
![Expected Auto-Population of End Date Matching Selected Start Date](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_holiday_modal_end_date_not_prepopulated.png)

---

### UI-DEFECT-56: Holiday Creation Toast Notification Title & Copy Mismatch against Figma V2

- **Module:** Company Calendar / Holiday List - Toast Feedback & Copy
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 20-Nov-2026
- **Description:** Upon submitting valid holidays in the Add Holidays modal, the toast alert displays generic text: Title: 'Success', Body: 'Holiday List has been added successfully'. Per the approved Figma V2 design ('1 Holidays Creation (Company)', Node 9135-104238), the toast notification specification requires: Title: 'Added Successfully', Body: 'Holidays added successfully'. The current copy uses generic system defaults and grammatically incorrect singular 'Holiday List' when adding individual holidays.

#### Actual Result (Live Portal)
- 1. Toast notification title displays 'Success'.
- 2. Toast notification body displays 'Holiday List has been added successfully'.

**Actual Evidence Screenshot:**
![Live Toast 'Success / Holiday List...' vs Figma V2 'Added Successfully / Holidays added successfully'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_holiday_toast.png)

#### Expected Result (Figma V2 Specification)
- 1. Toast title must be 'Added Successfully' per Figma V2.
- 2. Toast body must be 'Holidays added successfully' per Figma V2.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Toast Specification: 'Added Successfully / Holidays added successfully'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_holiday_toast.png)

---

### UI-DEFECT-57: Holiday List Table 'Date' Column Header & Cell Formats Unlocalized in Arabic Mode

- **Module:** Company Calendar / Holiday List - Landing Table (Arabic RTL Localization)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 20-Nov-2026
- **Description:** On the main Holiday List landing table in Arabic RTL mode ('قائمة العطلات'), the first column header displays hardcoded English 'Date' instead of Arabic 'التاريخ'. In addition, date values inside the table cells render English Latin month abbreviations (e.g. 'Nov 2026 05') instead of properly localized Arabic month names and numerals ('05 نوفمبر 2026'). This breaks Arabic UI consistency and violates Saudi portal localization requirements.

#### Actual Result (Live Portal)
- 1. Column 1 header displays English 'Date' in Arabic RTL mode.
- 2. Date values inside table cells use English Latin month abbreviation ('Nov 2026 05') instead of Arabic localization.

**Actual Evidence Screenshot:**
![Live Arabic Table with English 'Date' Header and Latin Month Abbreviation](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_holiday_table_arabic_unlocalized_date_header.png)

#### Expected Result (Figma V2 Specification)
- 1. Table column header must display 'التاريخ' in Arabic RTL mode.
- 2. Date formatting must respect Arabic locale (e.g. '05 نوفمبر 2026' or '05/11/2026') using Angular DatePipe with Arabic locale provider.

**Expected Specification Screenshot (Figma V2):**
![Expected Localized Arabic Table Header ('التاريخ') and Localized Date Formatting](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_holiday_table_arabic_unlocalized_date_header.png)

---

### UI-DEFECT-58: Extraneous 'X' (Close Icon) Implemented in 'Publish Holidays' Dialog Header Deviating from Figma V2

- **Module:** Company Calendar / Holiday List - Publish Confirmation Dialog (Component Design)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 20-Nov-2026
- **Description:** When triggering holiday publication via the 'Publish' button on the Holiday List page, the 'Publish Holidays' confirmation dialog renders an extraneous 'X' close button in the top-right corner of the modal card. According to Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), confirmation prompts must not include an 'X' close button in the header; dismissal and action are strictly governed by the explicit 'Cancel' and 'Confirm' buttons. Adding a close button breaks design system parity and permits ambiguous dismissals without explicit confirmation.

#### Actual Result (Live Portal)
- 1. 'Publish Holidays' confirmation modal renders a redundant 'X' close icon in the top-right corner.
- 2. Inconsistent with Figma V2 specification which explicitly excludes the close icon.

**Actual Evidence Screenshot:**
![Live Publish Modal with 'X' Close Button vs Figma V2 Specification Without 'X'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_publish_holiday_close_x.png)

#### Expected Result (Figma V2 Specification)
- 1. Remove the 'X' close button from the 'Publish Holidays' modal dialog header.
- 2. Dialog dismissal must be handled solely via 'Cancel' button or backdrop click, matching Figma V2 design system standard.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Design: Clean Confirmation Dialog Header Without Close 'X' Button](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_publish_holiday_close_x.png)

---

### UI-DEFECT-59: Table Card '+ Add Holiday' Button Incorrectly Styled as Primary Solid Filled Button Instead of Figma V2 Ghost Link

- **Module:** Company Calendar / Holiday List - Table Card Action Bar (Component Styling)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 20-Nov-2026
- **Description:** On the Company Holiday List landing page, the '+ Add Holiday' action button inside the table card header is rendered as a prominent solid blue button (class 'btn-primary' with solid background '#0066CC' and white text). Per the approved Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), table card header actions must be styled as clean text/ghost link buttons (transparent background with brand blue text '#0747A6' and plus icon). Rendering it as a solid filled button introduces visual clutter and directly competes with the primary page-level 'Publish' CTA button above it, violating design system visual hierarchy.

#### Actual Result (Live Portal)
- 1. '+ Add Holiday' button is styled as a solid blue primary button ('btn-primary') with white text.
- 2. Card-level action visually clashes with the top-level 'Publish' primary button, disrupting page hierarchy.

**Actual Evidence Screenshot:**
![Live Holiday List with Solid Blue Button vs Figma V2 Ghost Link Action](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_add_holiday_button_style.png)

#### Expected Result (Figma V2 Specification)
- 1. '+ Add Holiday' must be styled as a ghost / text link action with transparent background and blue text ('color: #0747A6' / '#003882').
- 2. Maintain clear visual hierarchy: page actions = Solid Primary Button; inner card table actions = Text Link / Ghost Button.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Design: Clean Text Link Action '+ Add Holiday' on Card Header](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_add_holiday_button_style.png)

---

### UI-DEFECT-60: CRITICAL BLOCKER IN UI: Edit Holiday Modal Completely Omits English Name Input Field, Breaking Holiday Contract and Blocking Edit Flow Testing against Figma V2

- **Module:** Company Calendar / Holiday List - Edit Holiday Modal (Form Architecture & Testing Blocker)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 20-Nov-2026
- **Description:** CRITICAL QA BLOCKER (UNABLE TO TEST EDIT FLOW): When clicking 'Edit' from the row kebab menu on any holiday entry, the 'Edit Holiday' modal renders in a broken, incomplete state: the primary English Holiday Name text input field is completely omitted and missing from the DOM next to the sun icon. Only the secondary Arabic name input (tagged with 'Arabic' prefix) is rendered. Because English Holiday Name is a mandatory domain attribute in the API contract, attempting to save modifications either sends null/empty English name (failing validation) or corrupts the record. Furthermore, users and QA engineers are completely blocked from viewing, reviewing, or editing existing English holiday names. Additionally, the modal exhibits visual discrepancies against Figma V2 (Node 9135-104238): the Holiday Type dropdown renders verbose 'Public Holiday' instead of Figma 'Public', and Date inputs use text format with embedded calendar icons instead of clean DD / MM / YYYY inputs.

#### Actual Result (Live Portal)
- 1. CRITICAL BLOCKER IN UI: QA and end-users are completely unable to test or execute the Edit Holiday workflow.
- 2. In the 'Edit Holiday' modal, the English Holiday Name input field is completely missing next to the sun icon, leaving an awkward blank gap.
- 3. Only the Arabic name input ('الإسم') is rendered with an 'Arabic' tag.
- 4. English holiday name cannot be viewed, edited, or updated.
- 5. Dropdown displays 'Public Holiday' instead of Figma V2 'Public'.
- 6. Date pickers display text strings with redundant inner calendar icons instead of Figma V2 DD / MM / YYYY layout.

**Actual Evidence Screenshot:**
![Live Edit Modal: English Name Field Completely Omitted vs Figma V2 Dual Fields](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_edit_holiday_modal.png)

#### Expected Result (Figma V2 Specification)
- 1. Edit Holiday modal must provide dual name input fields matching Figma V2 specification (Node 9135-104238):
- - Row 1: English Holiday Name input field (e.g. 'Founding Day') bound to 'holidayName.en'.
- - Row 2: Arabic Holiday Name input with 'Arabic' tag (e.g. 'الإسكان') bound to 'holidayName.ar'.
- 2. Holiday Type dropdown must display concise values per Figma V2 ('Public', 'National', 'Religious').
- 3. Date inputs must follow Figma V2 format: DD / MM / YYYY with clean borders and external calendar icon.
- 4. Saving changes must transmit updated English and Arabic names with HTTP 200/204 success, fully unblocking the Edit flow.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Dual English & Arabic Name Inputs in Edit Holiday Modal](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_edit_holiday_modal.png)

---

### UI-DEFECT-61: Holiday Deletion Toast Notification Title & Copy Mismatch against Figma V2

- **Module:** Company Calendar / Holiday List - Toast Notifications & Feedback
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 20-Nov-2026
- **Description:** Upon confirming deletion of a holiday entry on the Company Holiday List page, the toast notification displays: Title = 'Success', Body = 'Holiday List has been deleted successfully'. Per the approved Figma V2 specification ('1 Holidays Creation (Company)', Node 9135-104238), the deletion toast notification requires: Title = 'Deleted Successfully', Body = 'Holidays deleted successfully'. The live copy uses generic system defaults and grammatically/semantically incorrect phrasing: phrasing it as 'Holiday List has been deleted successfully' misleads users into believing the entire annual holiday calendar list was deleted, rather than a single holiday item.

#### Actual Result (Live Portal)
- 1. Deletion toast notification title displays generic 'Success'.
- 2. Deletion toast notification body displays 'Holiday List has been deleted successfully'.
- 3. Misleading phrasing implies the entire annual calendar was wiped out rather than a single holiday record.

**Actual Evidence Screenshot:**
![Live Toast 'Success / Holiday List has been deleted...' vs Figma V2 'Deleted Successfully / Holidays deleted successfully'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_delete_holiday_toast.png)

#### Expected Result (Figma V2 Specification)
- 1. Toast notification title must be 'Deleted Successfully' per Figma V2 design.
- 2. Toast notification body must be 'Holidays deleted successfully' per Figma V2 design.
- 3. Update toast service call to reflect accurate item deletion status.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Toast Specification: 'Deleted Successfully / Holidays deleted successfully'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_delete_holiday_toast.png)

---

### UI-DEFECT-62: Row Action Three-Dot Menu ('⋮') Remains Enabled on Current Date Holiday (Business Rule Mandates Disabling for Past and Current Dates; Only Strictly Future Dates Permitted)

- **Module:** Company Calendar / Holiday List - Row Action Controls & Business Rule Enforcement
- **Severity:** `P2 - HIGH`
- **Date Logged:** 20-Nov-2026
- **Description:** On the Company Holiday List landing table, the row action three-dot menu ('⋮') remains fully enabled and clickable for holidays occurring on the current calendar date (today = '20 Nov 2026'). Per the established domain business rules, company holidays are operational attendance rules: the three-dot kebab action menu MUST be disabled for both past holidays (date < today) AND current day holidays (date == today) to preserve active operational shift integrity. Only strictly future day holidays (date > today) should have the three-dot action menu enabled. Frontend date comparison logic strictly checks 'holidayDate < today' rather than 'holidayDate <= today' (or 'isSameOrBefore(today, "day")'), allowing ongoing current-day holidays to be edited or deleted while active.

#### Actual Result (Live Portal)
- 1. Three-dot kebab menu ('⋮') is active and enabled for holidays falling on the current calendar date ('20 Nov 2026').
- 2. Users can open the kebab menu and trigger Edit or Delete operations on active ongoing holidays.
- 3. Violates the business rule requiring kebab actions to be disabled for both past and current dates.

**Actual Evidence Screenshot:**
![Live UI: Three-Dot Menu Active on Today's Holiday ('20 Nov 2026')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_holiday_row_current_date_kebab_enabled.png)

#### Expected Result (Figma V2 Specification)
- 1. The three-dot action menu ('⋮') must be disabled whenever holiday date is on or before the current date ('holiday.startDate <= currentDate').
- 2. Three-dot menu must ONLY be enabled for strictly future holiday dates ('holiday.startDate > currentDate').
- 3. Display a disabled visual style (opacity, cursor: not-allowed) or informative tooltip explaining that past and ongoing holidays cannot be modified.

**Expected Specification Screenshot (Figma V2):**
![Expected Business Rule: Three-Dot Disabled for Past and Current Dates](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_holiday_row_current_date_kebab_enabled.png)

---

### UI-DEFECT-63: CRITICAL BLOCKER IN UI: Unable to Add Holidays for Future Years (Calendar Months / Dates Disabled in 2027+ and '+ Add Holiday' Button Missing on Future Year Landing Page)

- **Module:** Company Calendar / Holiday List - Future Year Planning (Datepicker & Creation Controls)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 20-Nov-2026
- **Description:** CRITICAL QA & ENTERPRISE SCHEDULING BLOCKER: When attempting to configure company holidays for future years (e.g. 2027), users and HR administrators are completely blocked by dual frontend failures:
1. Datepicker Months / Dates Disabled in Future Years: In the 'Add Holidays' modal, navigating the datepicker forward to 2027 reveals that all 12 months ('Jan' through 'Dec') are disabled and greyed out. The datepicker artificially clamps 'maxDate' to the current calendar year ('31 Dec 2026'), preventing any future date selection.
2. Missing Creation Controls on Future Year Page: When switching the main Holiday List landing page dropdown to 2027, the empty state displays 'No holidays added / Add holidays for the selected year.', but the '+ Add Holiday' button is completely missing from the DOM (Count: 0).
Business Impact: Organizations must configure statutory and company holidays for the upcoming year (Y+1 = 2027) well in advance to enable future shift rosters, work templates, rotation cycles, and employee holiday planning. While the backend .NET 9 API fully supports creating next year's calendar ('yearlyCalendar.year = Y+1', Ref: DOC-B-02), the UI completely locks out future year holiday creation.

#### Actual Result (Live Portal)
- 1. CRITICAL BLOCKER: Users are unable to add or configure holidays for future years (e.g. 2027).
- 2. Datepicker in 'Add Holidays' modal disables all 12 months in 2027, preventing date selection.
- 3. Main landing page on future year 2027 completely omits the '+ Add Holiday' button.
- 4. Zero operational pathway exists in the UI to initialize or schedule next year's holidays.

**Actual Evidence Screenshot:**
![Live UI: Datepicker All Months Disabled in 2027 & Missing '+ Add Holiday' Button](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_add_holiday_future_year_disabled.png)

#### Expected Result (Figma V2 Specification)
- 1. Datepicker must allow selecting dates across the supported multi-year horizon (current year and upcoming planning year, Y+1 = 2027).
- 2. Main Holiday List landing page must display the '+ Add Holiday' button on future years (e.g. 2027) to allow creating and publishing upcoming annual holiday schedules.
- 3. Creation modal must dynamically adapt to the selected year context (e.g. 'Add Holidays - 2027').

**Expected Specification Screenshot (Figma V2):**
![Expected Future Year Planning Capability (2027+ Unlocked Datepicker & Creation CTA)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_add_holiday_future_year_disabled.png)

---

### UI-DEFECT-64: Datepicker Fails to Disable Past Dates & Past Months in Current Year Holiday Calendar, Allowing Selection of Invalid Dates Blocked by API ('Cit.Attendance:1706')

- **Module:** Company Calendar / Holiday List - Datepicker Component (Validation & minDate Constraint)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 20-Nov-2026
- **Description:** In the 'Add Holidays' modal for the current calendar year (2026), the datepicker component fails to bind a minimum selectable date ('minDate'). Consequently, all historical dates (e.g. 1 through 19 Nov 2026) and all previous months (January through October 2026) remain fully enabled, clickable, and selectable in the UI. When a user selects any past date and submits, the backend .NET 9 API strictly rejects the creation command with HTTP 400 Bad Request: 'Cit.Attendance:1706: For current year, holiday dates must be future dates.' (Ref: Suite Test Cases HC-DTO-68 & HC-BUS-19). Permitting users to pick past dates that the system prohibits creates user confusion and submission failures. The UI datepicker must default to the current date and automatically disable past dates and past months.

#### Actual Result (Live Portal)
- 1. Datepicker enables past days (1 to 19 Nov 2026) and permits backward navigation ('<') to previous months in the current year.
- 2. Users can select past dates and submit the form.
- 3. Submission triggers unhandled failure or backend HTTP 400 error 'Cit.Attendance:1706: For current year, holiday dates must be future dates.'
- 4. Frontend fails to proactively constrain user input to valid domain boundaries.

**Actual Evidence Screenshot:**
![Live UI Datepicker: Past Dates (1-19 Nov) Enabled & Selectable vs API Rule 1706](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_add_holiday_past_dates_not_disabled.png)

#### Expected Result (Figma V2 Specification)
- 1. Datepicker must bind '[minDate]="today"' (or current date + 1 day for strictly future dates) for current-year holiday creation.
- 2. In the calendar popup, all past dates (1 to 19 Nov) must be visually disabled (greyed out with 'p-disabled' class and cursor: not-allowed).
- 3. Backward month navigation arrow ('<') must be disabled when viewing the current month, preventing navigation to past months (Jan - Oct 2026).
- 4. Prevent users from selecting invalid historical dates before form submission.

**Expected Specification Screenshot (Figma V2):**
![Expected Datepicker Validation: Past Dates & Past Months Disabled by Default](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_add_holiday_past_dates_not_disabled.png)

---

### UI-DEFECT-65: Complete Omission of 'Copy Previous Year' Workflow in Holiday List: Empty State Missing Action Button, Confirmation Dialog Omitted, and Rollover Logic Unimplemented

- **Module:** Company Calendar / Holiday List — Annual Rollover & Empty State Component ('Copy Previous Year')
- **Severity:** `P2 - HIGH`
- **Date Logged:** 20-Nov-2026
- **Description:** Per the approved Figma V2 specification ('1 Holidays Creation (Company)' — Node 9135-104238: 'Copy Previous Year'), when an administrator views an empty calendar year (e.g. 2027) or resets a calendar year, the empty state must provide two primary onboarding pathways: 1) A secondary action button '[Copy from Previous Year]' (or 'Copy from last year') alongside 2) The primary '[+ Add Holidays]' button, accompanied by clear guidance text: 'Add holidays manually or copy from last year. This is a one-time setup.' When clicked, the application must display a confirmation dialog ('Copy Holidays from Previous Year: This will copy all holidays from the previous year to the selected year. You can remove and modify them before publishing.') with 'Cancel' and 'Copy Holidays' actions. Confirming loads the 'Add Holidays - [Year]' creation modal pre-populated with the previous calendar year's holidays (e.g. Founding Day, Saudi Flag Day, Eid al-Fitr, National Day), allowing effortless annual holiday rollover. In the live implementation on sp.dev.zoolwork.com, this entire workflow is completely omitted from development: the empty state renders only a single '+ Add Holidays' button with generic text 'Add holidays for the selected year.', the copy button is absent, the confirmation modal is missing, and administrators are forced to re-enter all recurring annual national and religious holidays manually.

#### Actual Result (Live Portal)
- 1. Live empty state card renders only one single button: '+ Add Holidays'.
- 2. 'Copy from Previous Year' secondary action button is completely absent from the UI.
- 3. Empty state subtitle is generic: 'Add holidays for the selected year.' instead of Figma V2 copy: 'Add holidays manually or copy from last year. This is a one-time setup.'
- 4. 'Copy Holidays from Previous Year' confirmation modal is not implemented.
- 5. No automated data-mapping exists to carry forward recurring holidays into subsequent years (e.g. 2027), forcing tedious, error-prone manual re-entry.

**Actual Evidence Screenshot:**
![Actual Live UI: Missing 'Copy from Previous Year' Action Button & Rollover Workflow](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_copy_previous_year.png)

#### Expected Result (Figma V2 Specification)
- 1. Empty state card must feature two distinct CTA buttons: secondary '[Copy from Previous Year]' and primary '[+ Add Holidays]'.
- 2. Subtitle copy must match Figma V2: 'Add holidays manually or copy from last year. This is a one-time setup.'
- 3. Clicking 'Copy from Previous Year' must launch the Figma V2 confirmation dialog: 'Copy Holidays from Previous Year / This will copy all holidays from the previous year to the selected year. You can remove and modify them before publishing.'
- 4. Confirming must open 'Add Holidays - [Year]' modal with prior year holidays pre-populated into the rows, allowing immediate verification, date adjustment, and submission.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 9135-104238 - Copy Previous Year Workflow (Empty State, Dialog, Pre-Populated Grid)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_copy_previous_year.png)

---

### UI-DEFECT-66: Missing Informative Tooltip on Disabled Three-Dot Action Menu for Past and Current Date Holidays ('Only future holidays can be edited or deleted.')

- **Module:** Company Calendar / Holiday List — Row Action Kebab Menu & Tooltip Component ('Can't Edit & Delete Past days')
- **Severity:** `P2 - HIGH`
- **Date Logged:** 20-Nov-2026
- **Description:** Per the approved Figma V2 specification ('1 Holidays Creation (Company)' — Node 9135-104238: 'Can't Edit & Delete Past days'), holiday entries whose dates have passed or are active cannot be modified or deleted to safeguard roster and payroll integrity. When an administrator hovers over the disabled row action three-dot kebab menu ('⋮') for any past holiday (e.g. Founding Day - 22 Feb 2026) or active current-day holiday, the UI must display a contextual dark tooltip popover with pointer stating: 'Only future holidays can be edited or deleted.' In the live implementation on sp.dev.zoolwork.com, although the kebab button is rendered disabled (p-disabled), the tooltip directive is completely missing from development. Hovering over or interacting with the disabled three-dot icon yields no tooltip, info menu, title attribute, or guidance, leaving administrators confused about why the action menu cannot be clicked.

#### Actual Result (Live Portal)
- 1. Hovering over the disabled three-dot menu ('⋮') on past date holidays (e.g. '02 Nov 2026 - 05 Nov 2026') renders no tooltip or popover.
- 2. No HTML title attribute or accessibility aria-description explains the disabled state.
- 3. The UI provides zero feedback to users regarding business rules preventing past/current holiday edits or deletions.

**Actual Evidence Screenshot:**
![Actual Live UI: Action Menu ('⋮') Disabled on Past Holidays Without Tooltip or User Guidance](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_past_days_tooltip.png)

#### Expected Result (Figma V2 Specification)
- 1. In accordance with Figma V2 ('Can't Edit & Delete Past days'), hovering over the disabled three-dot icon must trigger a dark tooltip popover: 'Only future holidays can be edited or deleted.'
- 2. Tooltip must be styled per Figma design system: dark background (#172B4D / #091E42), rounded corners (4px/8px), white text (#FFFFFF), and an arrow pointer anchored to the kebab button.
- 3. Tooltip must also display for screen readers (aria-describedby) and touch/keyboard focus.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 9135-104238 - 'Can't Edit & Delete Past days' Tooltip Popover](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_past_days_tooltip.png)

---

### UI-DEFECT-67: Complete Omission of 'Remove Holiday' Confirmation Dialog and Success Toast Feedback in Creation Modal: Rows Deleted Silently Without User Protection or Feedback

- **Module:** Company Calendar / Holiday List — Add Holidays Modal ('Remove Holiday' Row Deletion Flow)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 20-Nov-2026
- **Description:** Per the approved Figma V2 specification ('1 Holidays Creation (Company)' — Node 9135-104238: 'Remove Holiday'), removing a holiday row in the 'Add Holidays' modal is a guarded multi-step interaction designed to prevent accidental data loss. When an administrator clicks the remove icon ('⊖') on any holiday row (e.g. Founding Day, Eid al-Fitr), the UI must display a dedicated confirmation modal titled 'Remove' featuring a warning icon, explicit question copy 'Are you sure you want to remove this holiday?', and two actions: 'Cancel' (secondary) and 'Remove' (primary destructive orange/red). Upon user confirmation, the selected row must be removed from the modal table, and a green success toast notification ('Removed Successfully / Holidays removed successfully') must be displayed in the upper right. In the live portal on sp.dev.zoolwork.com, this entire guarded removal workflow is completely omitted: clicking the remove icon immediately deletes the row in memory with zero confirmation, no warning dialog appears, no success toast is triggered, and accidental clicks permanently wipe out user row input with no undo capability.

#### Actual Result (Live Portal)
- 1. Clicking the '-' remove icon on any row in the Add Holidays modal deletes the row immediately without prompting for confirmation.
- 2. Dedicated confirmation modal ('Remove / Are you sure you want to remove this holiday?') is completely missing from development.
- 3. No feedback toast notification ('Removed Successfully / Holidays removed successfully') appears after row deletion.
- 4. Accidental clicks permanently destroy populated row inputs with no recovery mechanism.

**Actual Evidence Screenshot:**
![Actual Live UI: Row Removal Executed Silently Without Confirmation Dialog or Toast Feedback](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_remove_holiday_flow.png)

#### Expected Result (Figma V2 Specification)
- 1. Clicking the '-' remove icon must launch the Figma V2 confirmation dialog: 'Remove / Are you sure you want to remove this holiday?' with [Cancel] and destructive [Remove] buttons.
- 2. Upon confirming removal, the target row must be removed from the table while keeping the modal open.
- 3. A green success toast notification must display: 'Removed Successfully / Holidays removed successfully'.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 9135-104238 - 'Remove Holiday' Confirmation Modal & Success Toast Flow](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_remove_holiday_flow.png)

---

### UI-DEFECT-68: Location Filter Dropdown Placeholder / Default Label Mislabeled as 'All Locations' Instead of Figma V2 Specification 'Location'

- **Module:** Configuration / Holidays — Location Filter Dropdown Component ('Location' vs 'All Locations')
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 20-Nov-2026
- **Description:** On the Configuration > Holidays landing page (List of Holiday Plans), administrators configure and view location-specific holiday plans. In the approved Figma V2 design specification ('2 Holidays Creation (Location)' — Node 9135-104238), the location filter dropdown component above the table card is labeled and placeholder-texted concisely as 'Location' with a standard dropdown chevron. In the live implementation on sp.dev.zoolwork.com, the dropdown is mislabeled as 'All Locations'. While 'All Locations' represents the default filter scope, displaying it as the default control label deviates from the approved design system naming convention, creates inconsistency with other single-select filter components, and clutters the interface.

#### Actual Result (Live Portal)
- 1. In Configuration > Holidays ('List of Holiday Plans'), the filter dropdown displays default label 'All Locations'.
- 2. Discrepancy against Figma V2 where the component is explicitly specified with label/placeholder 'Location'.

**Actual Evidence Screenshot:**
![Actual Live UI: Location Dropdown Mislabeled 'All Locations'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_location_dropdown_label.png)

#### Expected Result (Figma V2 Specification)
- 1. The dropdown component default label / placeholder must strictly match Figma V2 design specification: 'Location'.
- 2. In Arabic locale, the placeholder must translate to 'الموقع' ('Location') rather than 'جميع المواقع' ('All Locations').

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 9135-104238 - Location Filter Dropdown Specified as 'Location'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_location_dropdown_label.png)

---

### UI-DEFECT-69: 'Inherited from Company' Tag / Badge Styling Discrepancy: Boxy Rectangle (border-radius: 4px) Instead of Figma V2 Rounded Capsule Pill (border-radius: 9999px)

- **Module:** Configuration / Holidays — Location Holiday Plan Details ('Inherited from Company' Status Tag / Pill Component)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 20-Nov-2026
- **Description:** On the Location Holiday Plan Details page (and the List of Holiday Plans table), location-specific holiday plans that inherit from the company master schedule display an 'Inherited from Company' status tag next to the location name header (e.g. 'Holidays — Attendance 12 HQ'). In the approved Figma V2 design specification ('2 Holidays Creation (Location)' — Node 9135-104238), this status tag is explicitly designed as a fully rounded capsule pill: 'border-radius: 9999px' (or '50rem') producing smooth semi-circular end caps, framed by a distinct thin 1px blue outline border ('#4C9AFF' / '#0747A6') with symmetrical horizontal padding ('padding: 2px 10px'). In the live implementation on sp.dev.zoolwork.com, the tag renders as a standard boxy Bootstrap-style badge with 'border-radius: 4px' (flat vertical side edges), a faint background fill, cramped padding, and no crisp outline stroke, breaking design system fidelity.

#### Actual Result (Live Portal)
- 1. The 'Inherited from Company' tag renders with boxy rounded corners (border-radius: 4px) and flat vertical edges.
- 2. Faint background fill with negligible or absent border stroke.
- 3. Cramped padding violating design system status pill token.

**Actual Evidence Screenshot:**
![Actual Live UI: Boxy Rounded Rectangle Tag (border-radius: 4px)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_inherited_tag_style.png)

#### Expected Result (Figma V2 Specification)
- 1. Tag must be styled as a full capsule pill using 'border-radius: 9999px' (or '50rem') with completely circular end caps.
- 2. Distinct 1px solid blue border stroke ('#4C9AFF' or '#0747A6') on transparent / faint blue background.
- 3. Symmetrical horizontal padding ('2px 10px') and 11px medium typography.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 9135-104238 - Capsule Status Pill (border-radius: 9999px)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_inherited_tag_style.png)

---

### UI-DEFECT-70: 'Customise Location Holidays' Confirmation Dialog Formatting & Spelling Inconsistency: Missing Paragraph Break and CTA Button Spelling Clash ('Customize' vs 'Customise')

- **Module:** Configuration / Holidays — Location Holiday Plan Details ('Customise Location Holidays' Confirmation Dialog)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 20-Nov-2026
- **Description:** On the Location Holiday Plan Details page, clicking 'Customise' on an inherited location plan displays the 'Customise Location Holidays' confirmation dialog. In the approved Figma V2 design specification ('2 Holidays Creation (Location)' — Node 9135-104238), the dialog body copy is formatted into two distinct, separated paragraphs: 1) 'This will make this location independent from the company holiday calendar.' followed by a paragraph line break, and 2) 'Future company updates will not automatically apply here.' Furthermore, both the dialog title and the primary CTA button consistently use British spelling: 'Customise'. In the live implementation on sp.dev.zoolwork.com: 1) The body text is collapsed into a single continuous, unbroken 3-line block without the paragraph break, and 2) The primary CTA button is labeled with American spelling 'Customize' (with a 'z'), directly contradicting the modal title 'Customise Location Holidays' (with an 's') and Figma V2.

#### Actual Result (Live Portal)
- 1. Dialog body text runs together in one single unbroken paragraph without the required line/paragraph break before 'Future company updates...'.
- 2. Primary action button is labeled 'Customize' (American spelling with 'z'), conflicting with the modal title 'Customise Location Holidays' (with 's') and Figma V2.
- 3. Dialog displays an info icon '(i)' instead of the warning/alert icon '(!)' specified in Figma V2.

**Actual Evidence Screenshot:**
![Actual Live UI: Unbroken Body Text Block & 'Customize' Button Spelling Clash](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_customise_dialog_formatting.png)

#### Expected Result (Figma V2 Specification)
- 1. Dialog body copy must be formatted into two distinct paragraphs with vertical line separation: Paragraph 1 ('This will make this location independent from the company holiday calendar.') and Paragraph 2 ('Future company updates will not automatically apply here.').
- 2. Primary CTA button must be spelled 'Customise' with an 's' to match the modal title and Figma V2 design specification.
- 3. Modal icon should display the warning notice circle '(!)' per Figma V2.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 9135-104238 - Two Distinct Paragraphs & Consistent 'Customise' Spelling](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_customise_dialog_formatting.png)

---

### UI-DEFECT-71: CRITICAL TESTING BLOCKER: Inability to Add Holidays to Customized Location Calendar ('Submit' Button Unresponsive / Fails to Process Submission)

- **Module:** Configuration / Holidays — Location Customized Holiday Plan ('Add Holidays' Modal Submission Blocker)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 20-Nov-2026
- **Description:** On the Location Holiday Plan Details page (sp.dev.zoolwork.com/attendance/Configuration/holidays/{calendarId}) for a customized location plan ('Customized by Location'), administrators attempt to add location-specific holidays via the '+ Add Holiday' modal. In the live portal, clicking the 'Submit' button produces no action: the button is completely unresponsive or fails silently without triggering the PATCH command to /api/companies/{companyId}/holidaylist/{id}/{year}?locationId=... or displaying any user feedback. Furthermore, if fields are unfilled or partially filled, the button remains styled in an active/enabled blue state with zero inline validation messages (no red text, no invalid input styling). This issue is a critical functional blocker: QA and HR administrators are completely blocked from adding holidays to customized location schedules, preventing verification of the location holiday creation, edit, and deletion flows against the Figma V2 specification ('2 Holidays Creation (Location)').

#### Actual Result (Live Portal)
- 1. CRITICAL BLOCKER: Clicking the 'Submit' button in the 'Add Holidays - 2026' modal on a customized location plan does not execute submission; the button is unresponsive.
- 2. No network request is dispatched or unhandled failure occurs, leaving the modal stuck open.
- 3. Silent validation failure: When fields are unfilled/invalid, the button remains visually enabled without displaying inline field errors or guidance.
- 4. QA testing for Location Holiday creation, edit, and publication workflows is completely blocked.

**Actual Evidence Screenshot:**
![Actual Live UI: 'Submit' Button Dead / Unresponsive in Location Add Holidays Modal](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_location_submit_blocker.png)

#### Expected Result (Figma V2 Specification)
- 1. Clicking 'Submit' on a valid form must dispatch the PATCH command to update the location holiday calendar and successfully persist the new holiday.
- 2. Upon successful submission, the modal must close and display a green success toast: 'Added Successfully / Holidays added successfully' per Figma V2.
- 3. If any required field is empty, the button must either be disabled or clicking it must immediately highlight required fields with red validation messages ('Holiday Name is required', 'Please select a Holiday Type').
- 4. Fully unblock testing of location holiday workflows.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 9135-104238 - Add Holiday Flow with Success Toast](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_location_submit_blocker.png)

---

### UI-DEFECT-72: Overtime Policy: Form Design Discrepancies (Free Text Multipliers, Missing Holiday Row, Missing Calculation Info Card, Missing Arabic Placeholder, & Split Radio Labels)

- **Module:** Attendance Policy — Overtime Policy (Create / Edit Drawer)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Create Overtime Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), deep design fidelity comparison against approved Figma V2 specification (Node 500-53768) reveals six major discrepancies: 1. Multiplier Controls: 'Working day' and 'Day Off' are implemented as free text/number inputs prefilled with '1.5' and a static 'x' suffix tag, instead of Figma-specified rate multiplier dropdowns ('Select v' offering 1x, 1.5x, 2x) to enforce valid rates. 2. Missing Holiday Multiplier Row: In Figma, Calculation formula specifies three distinct rows ('Working day', 'Day Off', and 'Holiday'). In the live UI, the 'Holiday' multiplier row is completely omitted / missing. 3. Missing Calculation Informational Callout Card: Figma specifies an informative callout box below the formula ('More about overtime calculation' displaying formula 'Overtime = No. of overtime hrs * [Total cost per hr + (Overtime multiple * hour base cost)]' with an SAR calculation example). This entire card is omitted in live UI. 4. Missing Arabic Placeholder: The Arabic secondary policy name input is blank and missing the Figma-specified placeholder 'الإسكان'. 5. Radio Option Layout & Typography: In Figma, radio options feature inline formatting (bold title followed immediately by explanation on the same line: 'All Extra Hrs: All extra hours beyond shifts are overtime.'). Live UI breaks each option into two distinct vertical lines, creating excessive vertical bloat. 6. Title Casing Mismatch: Live UI renders 'Day off' (lowercase 'off') instead of Figma's 'Day Off'.

#### Actual Result (Live Portal)
- 1. Calculation formula multipliers implemented as free text inputs prefilled with '1.5' & static 'x' tag instead of dropdown selectors.
- 2. 'Holiday' multiplier row is completely missing from the Calculation formula section.
- 3. Informative callout card 'More about overtime calculation' (with formula & SAR example) is omitted.
- 4. Arabic policy name input is completely blank with zero placeholder text (missing 'الإسكان').
- 5. Radio button options are split into two vertical lines with redundant bold headers instead of inline flowing sentences.
- 6. Label renders 'Day off' (lowercase) instead of 'Day Off'.

**Actual Evidence Screenshot:**
![Actual Live UI: Free Text Multipliers, Missing Holiday Row & Info Card, Split Radio Labels](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_overtime_policy.png)

#### Expected Result (Figma V2 Specification)
- 1. Calculation formula multipliers must be implemented as dropdown selectors ('Select v' with 1x, 1.5x, 2x) per Figma V2.
- 2. Calculation formula must include all 3 rows: 'Working day', 'Day Off', and 'Holiday'.
- 3. Form must include the 'More about overtime calculation' callout card displaying the overtime formula and SAR example below the formula rows.
- 4. Arabic policy name field must display the placeholder 'الإسكان'.
- 5. Radio button labels must be concise inline sentences: bold title followed by description on the same line.
- 6. Field label must match Figma title casing: 'Day Off'.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 500-53768 - Dropdowns, 3 Rows, Info Card, Arabic Placeholder](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_overtime_policy.png)

---

### UI-DEFECT-73: Grace Period Policy: Deviation Controls Implemented as Dropdowns & Complete Omission of '+ Add Leave' Multi-Tier Allocation

- **Module:** Attendance Policy — Grace Period Policy (Create / Edit Drawer)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Grace Period Policy creation drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), administrators configure deviation thresholds and leave deductions. In the approved Figma V2 specification (Node 500-53768), 'Late check-in' and 'Early check-out' are designed as numeric text inputs with placeholder '[ e.g. 15 ] Mins' allowing flexible threshold minutes. In the live portal, they are incorrectly implemented as dropdown selectors ('Select v'). Furthermore, under 'Deduct day(s) from leave balance in the following orders', Figma provides a prominent '+ Add Leave' button allowing administrators to establish cascading multi-tier leave balance deductions (e.g. 1st Annual Leave, 2nd Casual Leave) before falling back to unpaid Absent. In the live UI, the '+ Add Leave' action is completely omitted, forcing a single hardcoded leave type, and fields default to hardcoded values ('Weekly' and '0') rather than selectable options.

#### Actual Result (Live Portal)
- 1. 'Late check-in' and 'Early check-out' are implemented as dropdown selects instead of flexible numeric text inputs with 'Mins' suffix.
- 2. Complete omission of '+ Add Leave' button, restricting administrators to a single leave deduction rule and preventing multi-tier leave balance allocation.
- 3. Hardcoded defaults ('Weekly', '0') applied without user selection.

**Actual Evidence Screenshot:**
![Actual Live UI: Dropdown Thresholds & Missing '+ Add Leave' Button](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_grace_period_policy.png)

#### Expected Result (Figma V2 Specification)
- 1. Late check-in and Early check-out must be numeric text inputs with placeholder '[ e.g. 15 ] Mins' per Figma V2.
- 2. A '+ Add Leave' button must be implemented under leave deduction order, enabling sequential deduction tiers before fallback to Absent.
- 3. Frequency selector ('times per') must offer clean options (Weekly, Bi-Weekly, Monthly) via dropdown.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 500-53768 - Numeric Inputs & Multi-Tier '+ Add Leave' Flow](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_grace_period_policy.png)

---

### UI-DEFECT-74: Break Policy: Breaks Section Container Card Border & Horizontal Divider Line Omitted from Live UI

- **Module:** Attendance Policy — Break Policy (Container Card & Layout)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the Breaks configuration section lacks the structural card container border and visual division specified in Figma V2 (Node 500-53768). In Figma, the entire breaks area is wrapped in a dedicated, rounded card container (border: 1px solid #E4E7EC, border-radius: 8px) and a full-width horizontal divider line (<hr>) separates the break list from the Total Duration calculation footer. In the live portal, the enclosing card border is missing (elements sit bare directly on the white drawer canvas) and the horizontal divider line is completely omitted, leaving awkward empty whitespace.

#### Actual Result (Live Portal)
- 1. Breaks section lacks the enclosing rounded card border container; elements sit bare on the canvas.
- 2. Horizontal divider line separating '+ Add Break' from Total Duration is completely missing.

**Actual Evidence Screenshot:**
![Actual Live UI: Missing Breaks Card Border & Missing Horizontal Divider Line](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_break_policy.png)

#### Expected Result (Figma V2 Specification)
- 1. Entire Breaks section must be enclosed in a rounded container card (#E4E7EC, 8px radius) per Figma V2.
- 2. A clean horizontal divider line must separate the break entries from the total duration footer.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 500-53768 - Enclosed Card Container & Horizontal Divider Line](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_break_policy.png)

---

### UI-DEFECT-75: Global Policy Modals: Silent Validation Failure on Incomplete Rules & Missing Inline Field Error Highlighting

- **Module:** Attendance Policy — Global (Overtime, Grace Period, & Break Modals)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** Across all three Attendance Policy creation drawers (Overtime, Grace Period, and Break), form validation behavior fails to meet enterprise design standards and Figma specifications. When a user clicks the primary 'Create' button without entering a Policy Name, the portal displays only a transient floating toast in the top-right corner ('Error / Please enter a policy name'). Critically, the Policy Name input field receives zero inline visual feedback: no red border highlight, no border color state change, and no red helper text ('Policy Name is required'). Even worse, when required sub-rules (such as calculation formula multipliers, deviation rules, or break durations) are left unconfigured or cleared, clicking 'Create' produces ZERO response: no toast appears, no inline error is shown, and no API request is dispatched, leading users to believe the button has frozen or crashed.

#### Actual Result (Live Portal)
- 1. Missing inline error styling (no red border, no red helper message) on Policy Name and required inputs upon validation failure.
- 2. Incomplete sub-rules cause silent validation failure where clicking 'Create' produces zero feedback or request dispatch.
- 3. Form validation relies exclusively on a transient toast that disappears after 3 seconds, leaving no persistent error context.

**Actual Evidence Screenshot:**
![Actual Live UI: Floating Toast Only & Zero Inline Field Error Highlighting](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_policy_silent_validation.png)

#### Expected Result (Figma V2 Specification)
- 1. When validation fails, invalid/required fields must receive red border outlines (#DE350B) and persistent inline helper text (e.g. 'Policy Name is required').
- 2. Sub-rule validation must provide explicit inline error guidance rather than failing silently.
- 3. 'Create' button should either remain disabled until mandatory inputs are satisfied or provide comprehensive field-level error messages upon click.

**Expected Specification Screenshot (Figma V2):**
![Enterprise Validation Specification: Inline Red Borders & Persistent Field Helper Errors](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_policy_silent_validation.png)

---

### UI-DEFECT-76: Policy List Table Card Header CTA Mislabeled ('Create' vs 'Create Policy') & Tab Header Capitalization Inconsistency

- **Module:** Attendance Policy — Policy Landing Table Card Headers
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 24-Nov-2026
- **Description:** On the Policy landing page (sp.dev.zoolwork.com/attendance/Configuration/policy) across all three policy tabs (Overtime, Grace Period, Break), the primary action button on empty states and table card headers is labeled simply 'Create'. In approved Figma V2 (Node 500-53768), the primary CTA is explicitly labeled 'Create Policy'. Furthermore, Figma V2 exhibits inconsistent title casing across the three tab table headers ('Overtime Policy list' vs 'Grace period Policy list' vs 'Break Policy List'). Both the live UI and specifications require standardization to clear, professional title casing ('Create Policy' and 'Overtime Policy List', 'Grace Period Policy List', 'Break Policy List').

#### Actual Result (Live Portal)
- 1. Primary button is mislabeled 'Create' instead of 'Create Policy' across all policy list headers.
- 2. Title casing inconsistencies across tab headers in Figma specifications ('Overtime Policy list' vs 'Grace period Policy list' vs 'Break Policy List').

**Actual Evidence Screenshot:**
![Actual Live UI: Button Mislabeled 'Create'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_policy_table_cta.png)

#### Expected Result (Figma V2 Specification)
- 1. Primary action button on table headers must be labeled 'Create Policy' per Figma V2 specifications.
- 2. Standardize tab table header titles to uniform Title Case: 'Overtime Policy List', 'Grace Period Policy List', 'Break Policy List'.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 500-53768 - Button Labeled 'Create Policy'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_policy_table_cta.png)

---

### UI-DEFECT-77: Create Break Policy Drawer & Validation Toast Completely Unlocalized in Arabic Mode

- **Module:** Attendance Policy — Break Policy (Arabic Localization & Toast)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** When the portal is switched to Arabic locale (ar), the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy) exhibits severe localization breakdowns. While the outer page tabs and bottom buttons ('إنشاء', 'إلغاء') are in Arabic, virtually the entire drawer content remains hardcoded in English: 1. Drawer Header: 'Create Break Policy' (unlocalized; expected 'إنشاء سياسة استراحة'). 2. Field & Section Labels: 'Policy Name' (expected 'اسم السياسة') and 'Breaks' (expected 'فترات الاستراحة'). 3. Table Column Headers: 'Name', 'Type', 'Duration' (expected 'الاسم', 'النوع', 'المدة'). 4. Action Link: 'Add Break +' (expected '+ إضافة استراحة'). 5. Calculation Summary: 'Total Duration' (expected 'إجمالي المدة') and duration units 'Mins 30' / 'Mins 0' (expected '30 دقيقة' / '0 دقيقة'). 6. Validation Toast Notification: Upon clicking 'إنشاء' with an empty policy name, the floating toast displays an Arabic title 'خطأ' but an unlocalized English body 'Please enter a policy name' (expected 'يرجى إدخال اسم السياسة').

#### Actual Result (Live Portal)
- 1. Drawer header 'Create Break Policy' remains in English in Arabic locale.
- 2. Field and section labels ('Policy Name', 'Breaks') are rendered in English.
- 3. Break table column headers ('Name', 'Type', 'Duration') are unlocalized.
- 4. Primary action text 'Add Break +' is displayed in English.
- 5. Summary label 'Total Duration' and unit strings ('Mins 30', 'Mins 0') are unlocalized in English.
- 6. Validation error toast has an Arabic title ('خطأ') but hardcoded English message body ('Please enter a policy name').

**Actual Evidence Screenshot:**
![Actual Live UI: Unlocalized Drawer Title, Labels, Headers, Units, & English Toast Body](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_break_policy_unlocalized_arabic.png)

#### Expected Result (Figma V2 Specification)
- 1. Drawer header must be localized to 'إنشاء سياسة استراحة' in Arabic mode.
- 2. Field and section labels must be translated to 'اسم السياسة' and 'فترات الاستراحة'.
- 3. Table headers must be translated to 'الاسم', 'النوع', and 'المدة'.
- 4. Action link must be localized to '+ إضافة استراحة'.
- 5. Summary label and units must be localized to 'إجمالي المدة' and '30 دقيقة' / '0 دقيقة'.
- 6. Validation toast message body must be fully localized: 'يرجى إدخال اسم السياسة'.

**Expected Specification Screenshot (Figma V2):**
![Localization Specification: Complete Arabic Translation for Drawer UI & Toast Notifications](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_break_policy_unlocalized_arabic.png)

---

### UI-DEFECT-78: Create Break Policy: Break Type ('Paid') and Duration ('30 Mins') Dropdowns Prematurely Pre-selected by Default Instead of Unselected Placeholder State ('Select ∨')

- **Module:** Attendance Policy — Break Policy (Default State & Validation)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the initial state of the break configuration row violates Figma V2 design specifications and enterprise form standards. Upon opening the drawer, Break Type is prematurely pre-selected to 'Paid', Duration is pre-selected to '30 Mins', and Break Name is pre-filled with 'Lunch Break'. In the approved Figma V2 specification (Node 500-53768), Break Type must display an unselected placeholder 'Select ∨' requiring deliberate administrator interaction, Break Duration must display an unselected numeric input with placeholder '[ e.g. 30 ] [ mins ]', and Break Name must be empty. Defaulting to 'Paid' and '30 Mins' introduces significant payroll risk: administrators may unintentionally create paid break entitlements that incur employer payroll obligations without explicit selection. Furthermore, pre-selecting values bypasses form validation rules that should verify mandatory selection of break attributes.

#### Actual Result (Live Portal)
- 1. Break Type dropdown is prematurely pre-selected to 'Paid' by default upon drawer opening.
- 2. Break Duration dropdown is prematurely pre-selected to '30 Mins' by default.
- 3. Break Name input is pre-filled with 'Lunch Break' instead of displaying an empty placeholder.
- 4. Form defaults bypass required selection validation and risk accidental creation of unauthorized paid breaks.

**Actual Evidence Screenshot:**
![Actual Live UI: Break Type Pre-Selected to 'Paid' and Duration Pre-Selected to '30 Mins' by Default](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_break_dropdown_default_preselected.png)

#### Expected Result (Figma V2 Specification)
- 1. Break Type dropdown must display the clean, unselected placeholder 'Select ∨' per Figma V2.
- 2. Break Duration must display an unselected numeric input with placeholder '[ e.g. 30 ]' and unit badge '[ mins ]'.
- 3. Break Name input must be empty initially, allowing users to enter custom break names.
- 4. User must actively click the dropdown to select a break type (Paid or Unpaid).

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 500-53768 - Unselected Placeholder 'Select ∨' & Empty Inputs](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_break_dropdown_default_preselected.png)

---

### UI-DEFECT-79: Break Policy: Total Duration Calculation Engine Failure (Displays '0 Mins' Despite Configured Break Durations)

- **Module:** Attendance Policy — Break Policy (Calculation Engine)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the calculation engine for Total Duration fails to sum active break row durations. When an administrator configures a break duration (e.g. Row 1 with 30 Mins), the 'Total Duration' field fails to recalculate dynamically and remains stuck displaying '0 Mins'. In Figma V2 (Node 500-53768), Total Duration must dynamically sum all configured break durations in real time (e.g. 30 Mins). This is a critical functional state management defect in the Angular component's reactive FormArray valueChanges subscription.

#### Actual Result (Live Portal)
- 1. 'Total Duration' displays '0 Mins' even when Break Row 1 duration is set to '30 Mins'.
- 2. Real-time duration summation fails to execute upon selecting or modifying break durations.

**Actual Evidence Screenshot:**
![Actual Live UI: Row 1 Duration Set to 30 Mins but Total Duration Stuck at '0 Mins'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_break_calculation_failure.png)

#### Expected Result (Figma V2 Specification)
- 1. 'Total Duration' must dynamically sum and display the total duration across all active break rows (e.g. '30 Mins') per Figma V2.
- 2. Real-time updates must trigger on duration input change.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 500-53768 - Real-Time Dynamic Total Duration Summation](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_break_calculation_failure.png)

---

### UI-DEFECT-80: Break Policy: Duration Control Restricted to Rigid 15-Minute Dropdown Instead of Flexible Numeric Input with Unit Badge ('mins')

- **Module:** Attendance Policy — Break Policy (Duration Control & Row Actions)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Create Break Policy drawer (sp.dev.zoolwork.com/attendance/Configuration/policy), the Break Duration input control deviates from approved Figma V2 specifications (Node 500-53768). In Figma, Break Duration is specified as a flexible numeric text input with placeholder '[ e.g. 30 ]' and an attached unit badge '[ mins ]', supporting any custom duration required by company policy (e.g. 10, 20, 25, 45, 60 mins). In the live portal, it is implemented as a rigid dropdown selector ('30 Mins v') with fixed 15-minute presets, preventing granular break durations like 10-minute prayer breaks or 20-minute rest intervals. Additionally, on mandatory Row 1, a disabled delete row icon ('-') is prematurely rendered (in Figma, Row 1 has no delete icon; '-' appears only dynamically on Row 2+).

#### Actual Result (Live Portal)
- 1. Break Duration is restricted to a rigid dropdown selector with 15-minute presets instead of a numeric text input with 'mins' suffix badge.
- 2. Mandatory Row 1 prematurely displays a disabled delete row icon ('-').

**Actual Evidence Screenshot:**
![Actual Live UI: Rigid Dropdown Selector ('30 Mins v') & Premature Delete Row Icon](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_break_policy.png)

#### Expected Result (Figma V2 Specification)
- 1. Break Duration must be implemented as a numeric text input with placeholder '[ e.g. 30 ]' and unit suffix badge '[ mins ]' per Figma V2.
- 2. Row 1 must have no delete icon; '-' must only appear on Row 2+.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Specification: Node 500-53768 - Numeric Input '[ e.g. 30 ] mins' & Clean Row 1](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_break_policy.png)

---

### UI-DEFECT-81: Attendance Policy Creation Toast Notification Copy, Dynamic Policy Name Interpolation, & Icon Mismatch vs Approved Figma V2 Design

- **Module:** Attendance Policy — Global (Creation Toast Notification Copy & Icon)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 24-Nov-2026
- **Description:** Upon successfully creating a policy across Attendance Policy tabs (Break, Overtime, Grace Period) at sp.dev.zoolwork.com/attendance/Configuration/policy, the top-right green success toast notification displays three discrepancies against Figma V2 specifications (Node 500-53768): 1. Toast Title: In the live portal, the title is a generic static label 'Success'. In Figma, the title is descriptive and module-specific: 'Break Created Successfully' (or 'Overtime Created Successfully', 'Grace Period Created Successfully'). 2. Message Body & Dynamic Interpolation: In the live UI, the message is a static lowercase sentence 'Break policy created' that completely ignores the user's entered policy name. In Figma, the toast dynamically interpolates the created policy's name: '{policy_name} created successfully' (e.g. 'Production break created successfully'). 3. Leading Icon: Live UI renders an exclamation mark inside a circle (!), which denotes an alert/warning rather than success. Figma specifies a clean green circular checkmark (✓).

#### Actual Result (Live Portal)
- 1. Toast title displays generic static text 'Success' instead of 'Break Created Successfully'.
- 2. Toast message body displays static 'Break policy created' without dynamic policy name interpolation.
- 3. Leading icon is an exclamation circle (!) rather than a success checkmark (✓).

**Actual Evidence Screenshot:**
![Actual Live Toast: Title 'Success', Message 'Break policy created', Exclamation Icon (!)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_policy_toast.png)

#### Expected Result (Figma V2 Specification)
- 1. Toast title must be module-specific Title Case: 'Break Created Successfully' (or Overtime / Grace Period) per Figma V2.
- 2. Toast message body must dynamically interpolate the created policy name: '{policy_name} created successfully' (e.g. 'Production break created successfully').
- 3. Leading icon must be a green circular checkmark (✓).

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Toast Specification: Title 'Break Created Successfully', Dynamic Name Message, Checkmark (✓)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_policy_toast.png)

---

### UI-DEFECT-82: Break Policy List Table 'Break Rules' Badges Rendered in Purple/Violet Instead of Approved Figma V2 Primary Blue for Paid Breaks

- **Module:** Attendance Policy — Break (Break Rules Badge Color Scheme & Pill Styling)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Break Policy List table (sp.dev.zoolwork.com/attendance/Configuration/policy, Break tab), the 'Break Rules' column displays rule pills for each configured break within a policy. When comparing the live portal against approved Figma V2 specifications (V2_Scheduler & Policy - Node 500-53768), multiple design-fidelity discrepancies exist: 1. Color Token & Semantic Inconsistency: In Figma, Paid breaks (e.g. 'Lunch: 30 Mins (Paid)') are strictly specified with a Primary Blue color theme (Background: #EFF8FF, Border: #B2DDFF, Text: #175CD3), while Unpaid breaks (e.g. 'Tea: 15 Mins (Unpaid)') use a Neutral Slate/Grey theme (Background: #F2F4F7, Border: #EAECF0, Text: #344054). In the live portal, Paid breaks are rendered in an unauthorized Purple/Violet theme (Background: #F9F5FF, Border: #D6BBFB, Text: #6941C6), violating the design system's status token palette. 2. Badge Padding & Spacing: Badges in the live UI exhibit overly compressed vertical padding (2px vs Figma 6px) and tight horizontal gaps (4px vs Figma 8px), resulting in cramped text and crowded wrapping when multiple breaks are assigned. 3. Visual Hierarchy: The dual-tone system (Blue for Paid, Grey for Unpaid) is broken, confusing HR administrators reviewing policy structures at a glance.

#### Actual Result (Live Portal)
- 1. Paid break pills are rendered in Purple/Violet (text #6941C6, border #D6BBFB, bg #F9F5FF) instead of Primary Blue.
- 2. Badge padding is cramped (approx 2px 8px vs Figma 6px 12px) with tight spacing between consecutive pills.
- 3. Visual contrast between Paid and Unpaid break rules fails to conform to Figma's dual-tone status system.

**Actual Evidence Screenshot:**
![Actual Live Portal: Paid Break Badges Rendered in Purple (#7F56D9) with Cramped Padding](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_break_rules_badges.png)

#### Expected Result (Figma V2 Specification)
- 1. Paid break badges must strictly render with Figma V2 Primary Blue tokens: Background #EFF8FF, Border 1px solid #B2DDFF, Text color #175CD3 (or #0066FF).
- 2. Unpaid break badges must render with Neutral Slate tokens: Background #F2F4F7, Border 1px solid #EAECF0, Text color #344054.
- 3. Badge dimensions must maintain 6px 12px padding, 9999px rounded pill radius, and 8px horizontal gap between adjacent break pills.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Design Spec: Paid Breaks in Primary Blue (#175CD3 / #EFF8FF), Unpaid Breaks in Neutral Grey](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_break_rules_badges.png)

---

### UI-DEFECT-83: Break Policy Landing Page Table Card Header, Column Headers, CTA Button, & Duration Units Completely Unlocalized in Arabic Mode

- **Module:** Attendance Policy — Break (Arabic Localization & Landing Page Table)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** When viewing the Break Policy Landing Page table at sp.dev.zoolwork.com/attendance/Configuration/policy in Arabic RTL mode, major interface elements fail to localize and remain hardcoded in English: 1. Primary Action CTA Button: The blue button displays English 'Create Policy' instead of Arabic 'إنشاء سياسة' (or 'إنشاء سياسة استراحة'). 2. Card Header Title: The section title displays English 'Break Policy List' instead of Arabic 'قائمة سياسات الاستراحة'. 3. Table Column Headers: While the first column 'الاسم' (Name) is localized, the remaining two column headers are in English: 'Break Rules' (should be 'قواعد الاستراحة') and 'Total Durations' (should be 'إجمالي المدة'). 4. Duration Cell Formatting: Under 'Total Durations', durations render with the English token 'Mins' in reversed order ('Mins 45', 'Mins 60') instead of localized Arabic '45 دقيقة' / '60 دقيقة'. 5. Break Rules Badge Units: Inside the break rule pills, durations retain English 'Mins' (e.g. '(مدفوعة) policy: 15 Mins') instead of Arabic 'دقيقة'.

#### Actual Result (Live Portal)
- 1. Primary CTA button displays English text 'Create Policy' instead of Arabic 'إنشاء سياسة'.
- 2. Table card header title displays English text 'Break Policy List' instead of Arabic 'قائمة سياسات الاستراحة'.
- 3. Table headers 'Break Rules' and 'Total Durations' remain hardcoded in English instead of 'قواعد الاستراحة' and 'إجمالي المدة'.
- 4. Total Durations table cells render English string 'Mins 45' and 'Mins 60' with reversed numeral order instead of Arabic '45 دقيقة' and '60 دقيقة'.
- 5. Break Rules pills retain English token 'Mins' (e.g., '(مدفوعة) policy: 15 Mins') instead of Arabic 'دقيقة'.

**Actual Evidence Screenshot:**
![Actual Live Portal: English Button 'Create Policy', Header 'Break Policy List', Columns 'Break Rules', 'Total Durations', and 'Mins' in Arabic Mode](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_break_landing_page_unlocalized_arabic.png)

#### Expected Result (Figma V2 Specification)
- 1. Primary CTA button must be localized to Arabic: 'إنشاء سياسة' (or 'إنشاء سياسة استراحة').
- 2. Card header title must be localized to Arabic: 'قائمة سياسات الاستراحة'.
- 3. All table headers must be localized to Arabic: 'الاسم' (Name), 'قواعد الاستراحة' (Break Rules), and 'إجمالي المدة' (Total Duration).
- 4. Duration cells and badge duration tokens must render localized Arabic unit 'دقيقة' with proper RTL numeral order (e.g., '45 دقيقة', '15 دقيقة').

**Expected Specification Screenshot (Figma V2):**
![Expected Arabic Localization: 'إنشاء سياسة', 'قائمة سياسات الاستراحة', 'قواعد الاستراحة', 'إجمالي المدة', '45 دقيقة'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_break_landing_page_unlocalized_arabic.png)

---

### UI-DEFECT-84: Attendance Policy Edit Flow Toast Notification Copy, Lifecycle Action State, & Icon Mismatch vs Approved Figma V2 (Displays 'Break policy created' Instead of 'Break Edited Successfully')

- **Module:** Attendance Policy — Global (Edit Policy Toast Notification Copy & Action State)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 24-Nov-2026
- **Description:** Upon successfully updating/editing an existing Attendance Policy (such as adding a break rule to an existing Break Policy) at sp.dev.zoolwork.com/attendance/Configuration/policy, the top-right green success toast notification displays three critical discrepancies against approved Figma V2 specifications (Node 500-53768): 1. Action & Title Mismatch: The live UI displays a generic static title 'Success' and erroneously displays 'Break policy created' in the body text—falsely informing the user that a new policy was created instead of acknowledging that an existing policy was updated/edited. In Figma, the toast title is specifically 'Break Edited Successfully' (or 'Overtime Edited Successfully', 'Grace Period Edited Successfully'). 2. Dynamic Policy Name Interpolation: Live UI shows static lowercase text 'Break policy created', failing to dynamically interpolate the edited policy name. In Figma, the message dynamically reads '{policy_name} edited successfully' (e.g. 'Production break edited successfully'). 3. Leading Icon: Live UI renders an alert exclamation mark inside a circle (!), whereas Figma specifies an affirmative circular green checkmark (✓).

#### Actual Result (Live Portal)
- 1. Toast title displays generic static label 'Success' instead of 'Break Edited Successfully'.
- 2. Toast body displays erroneous lifecycle action 'Break policy created' on an Edit operation, failing to indicate the policy was edited and ignoring dynamic policy name interpolation.
- 3. Leading icon is an exclamation circle (!) rather than a success checkmark (✓).

**Actual Evidence Screenshot:**
![Actual Live Toast on Edit: Title 'Success', Erroneous Message 'Break policy created', Exclamation Icon (!)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_policy_edit_toast.png)

#### Expected Result (Figma V2 Specification)
- 1. Toast title must be module-specific Title Case: 'Break Edited Successfully' (or Overtime / Grace Period) per Figma V2.
- 2. Toast message body must confirm edit action with dynamic policy name: '{policy_name} edited successfully' (e.g. 'Production break edited successfully').
- 3. Leading icon must be a green circular checkmark (✓).

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Edit Toast Spec: Title 'Break Edited Successfully', Dynamic Message '{policy_name} edited successfully', Checkmark (✓)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_policy_edit_toast.png)

---

### UI-DEFECT-85: Backend Policy Mutation Fails to Deactivate Previous Ledger (isActive Remains True on Edit), Generating Duplicate Active Policies & Causing HTTP Error on Policy Removal

- **Module:** Attendance Policy — API / Backend Ledger (Policy Mutation, State Deactivation & Deletion Blocker)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 24-Nov-2026
- **Description:** A critical data integrity and backend ledger failure was identified during Attendance Policy edit and deletion operations at sp.dev.zoolwork.com/attendance/Configuration/policy: 1. Ledger Mutation Flaw: When an existing policy (e.g. 'Break policy') is updated/edited, the backend executes a 'CREATE' methodology instead of an in-place mutation or immutable ledger versioning with proper deactivation. 2. Missing Deactivation (isActive Remains True): The existing/historical policy ledger record is NOT set to 'isActive: false'; instead, both the old record (45 Mins duration) and the new record (90 Mins duration) remain flagged as 'isActive: true' under the identical tenant and policy name. 3. Duplicate Entities in GET Query: When GET /attpolicies?state=active is fetched, the query returns multiple conflicting active records for the same policy, causing duplicate rows in the UI table. 4. Policy Removal Blocker: When attempting to remove/delete or confirm deactivation of the policy, the backend encounters ambiguity or unhandled foreign key constraints and fails with an HTTP error (visible as red failed /break requests in DevTools Network tab), completely blocking QA and administrators from removing the policy.

#### Actual Result (Live Portal)
- 1. Backend fails to set 'isActive: false' on the previous policy ledger upon edit, leaving multiple ledger records active concurrently.
- 2. GET /attpolicies?state=active returns duplicate records with identical names (e.g., two 'Break policy' records with 45 mins and 90 mins).
- 3. Policy removal flow fails completely with HTTP error (red failed /break calls in DevTools Network tab), blocking policy deletion.

**Actual Evidence Screenshot:**
![Actual Portal: Multiple Active Ledgers with isActive=true, Duplicate UI Rows, and HTTP Error on Removal](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_api_policy_ledger_isactive_duplicate_bug.png)

#### Expected Result (Figma V2 Specification)
- 1. On policy edit (PATCH/PUT), the backend must either update the entity in-place or, if using an append-only ledger pattern, atomically set the previous ledger record's 'isActive' flag to 'false'.
- 2. GET /attpolicies?state=active must return strictly one active record per policy entity.
- 3. Policy deletion/removal endpoint must execute cleanly without HTTP errors, successfully deactivating the target policy record.

**Expected Specification Screenshot (Figma V2):**
![Expected API Architecture: Single Active Ledger per Policy, Atomic Deactivation (isActive=false), and Clean Removal](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_api_policy_ledger_isactive_duplicate_bug.png)

---

### UI-DEFECT-86: Delete Policy Confirmation Modal Design Discrepancies (Orange CTA vs Destructive Red, Punctuation Spacing) & Complete Omission of Arabic Localization

- **Module:** Attendance Policy — Global (Delete Policy Confirmation Modal Design & Localization)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** When triggering policy deletion from the three-dot action menu across Attendance Policy tabs (Break, Overtime, Grace Period) at sp.dev.zoolwork.com/attendance/Configuration/policy, the confirmation dialog displays critical design token and localization discrepancies: 1. Destructive Button Color Inconsistency: The 'Delete' primary action CTA is styled with an orange background (#FA6400 / #FDAD43), violating Figma V2 design guidelines where irreversible destructive deletions strictly use Destructive Red (#D92D20 / #F04438). This creates an internal visual clash with the modal's red trash can icon badge (#D92D20). 2. Complete Omission of Arabic Localization: In Arabic mode, the modal remains 100% hardcoded in English (Title 'Delete Policy', body 'Are you sure you want to delete Break policy ?', and buttons 'Cancel' / 'Delete') and fails to flip to RTL orientation. 3. Typography & Punctuation Errors: The body sentence contains an ungrammatical space before the question mark ('Break policy ?' instead of 'Break policy?'). 4. Modal Header Casing & Context: Modal displays generic title 'Delete Policy' instead of module-specific title 'Delete Break Policy' (or Overtime / Grace Period).

#### Actual Result (Live Portal)
- 1. 'Delete' CTA button is styled in Orange (#FA6400) instead of Figma's Destructive Red (#D92D20).
- 2. Modal remains entirely in English in Arabic locale (Title, body text, and buttons), with zero RTL layout mirroring.
- 3. Body copy has an erroneous space before the question mark: 'Are you sure you want to delete Break policy ?'.
- 4. Modal title is generic 'Delete Policy' rather than module-specific 'Delete Break Policy'.

**Actual Evidence Screenshot:**
![Actual Portal: Orange Delete Button (#FA6400), Space Before '?', and Completely Unlocalized in Arabic](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_delete_policy_modal.png)

#### Expected Result (Figma V2 Specification)
- 1. Primary destructive 'Delete' button must use Figma V2 Destructive Red token (#D92D20 / #F04438) matching the red icon badge.
- 2. In Arabic mode, all text must be localized: Title 'حذف السياسة' (or 'حذف سياسة الاستراحة'), body 'هل أنت متأكد من رغبتك في حذف "{policy_name}"؟', and buttons 'إلغاء' / 'حذف' with mirrored RTL layout.
- 3. Punctuation spacing must be corrected with no space before the question mark.
- 4. Modal title must be module-specific Title Case: 'Delete Break Policy' (or Overtime / Grace Period).

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Destructive Red Button (#D92D20), Clean Punctuation, and Full Arabic RTL Localization](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_vs_expected_delete_policy_modal.png)

---

### UI-DEFECT-87: Critical Testing Blocker: 'Delete' Button in Delete Policy Confirmation Modal is Completely Unresponsive (Dead Click), Failing to Dispatch API Call and Blocking Policy Deletion

- **Module:** Attendance Policy — Global (Policy Deletion Confirmation Modal Dead Click / Frontend Blocker)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 24-Nov-2026
- **Description:** When attempting to delete an Attendance Policy (e.g. 'Policy 1' or 'Break policy') from the policy list table at sp.dev.zoolwork.com/attendance/Configuration/policy, the user opens the three-dot menu, clicks 'Delete', and is presented with the 'Delete Policy' confirmation dialog ('Are you sure you want to delete Policy 1 ?'). However, clicking the primary 'Delete' confirmation button results in a completely dead click: 1. Zero Network Traffic: The frontend event handler fails to dispatch any HTTP request (DELETE, PATCH, or POST) to the backend API; DevTools Network panel remains completely static (frozen at 4/9 requests with zero pending/dispatched calls). 2. UI Lock / No Feedback: The modal neither enters a loading state, nor dismisses, nor displays any validation or error toast feedback. 3. Critical Workflow Blocker: Administrators and QA engineers are completely blocked from deleting, cleaning up, or testing the deletion lifecycle of any Attendance Policy across Break, Overtime, and Grace Period modules.

#### Actual Result (Live Portal)
- 1. Clicking 'Delete' in the confirmation modal is completely unresponsive (dead click).
- 2. No HTTP API request (DELETE / PATCH / POST) is dispatched to the backend (Network panel shows 0 new requests).
- 3. Modal remains frozen open with zero user feedback, blocking policy deletion.

**Actual Evidence Screenshot:**
![Actual Portal: 'Delete' Confirmation Button Dead Click, Zero API Requests Dispatched (Network Panel 4/9)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_delete_button_dead_click_blocker.png)

#### Expected Result (Figma V2 Specification)
- 1. Clicking 'Delete' must immediately trigger the policy deletion API endpoint with a visible button loading spinner.
- 2. Upon successful deletion, the modal must dismiss, the table must refresh to remove the deleted policy row, and a green success toast ('Break Deleted Successfully' / 'Policy deleted successfully') must be displayed.
- 3. If an API error occurs (e.g. Cit.Attendance:1505), inline error toast or banner must inform the user.

**Expected Specification Screenshot (Figma V2):**
![Expected Behavior: Dispatches Deletion API Call, Shows Loading Spinner, Dismisses Modal, and Displays Feedback](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_delete_button_dead_click_blocker.png)

---

### UI-DEFECT-88: Grace Period Policy: Complete Omission of '+ Add Leave' Multi-Tier Deduction Workflow & Container Card Border Styling

- **Module:** Attendance Policy — Grace Period (Multi-Tier Leave Deduction & Card Container)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Create Grace Period Policy modal at sp.dev.zoolwork.com/attendance/Configuration/policy, the Leave Type deduction configuration card completely omits the '+ Add Leave' multi-tier allocation button specified in approved Figma V2 (Node 500-53768). In Figma, administrators can click '+ Add Leave' to define sequential deduction tiers across leave types (e.g. deduct first from Annual Leave balance, then Casual Leave, before fallback to Absent). In the live portal, this workflow is omitted entirely, restricting administrators to a single unexpandable Leave Type dropdown directly followed by Absent. Additionally, the outer container card lacks the defined #E4E7EC border outline and rounded 8px corner radius.

#### Actual Result (Live Portal)
- 1. Complete omission of '+ Add Leave' action button, restricting deduction configuration to a single tier.
- 2. Inability to define multi-tier sequential leave deduction order prior to Absent fallback.
- 3. Container card border outline (#E4E7EC) is omitted from the live UI.

**Actual Evidence Screenshot:**
![Actual Portal: Omission of '+ Add Leave' Button & Missing Card Border](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_missing_add_leave.png)

#### Expected Result (Figma V2 Specification)
- 1. A dedicated '+ Add Leave' primary action link/button must be rendered below the primary Leave Type dropdown per Figma V2.
- 2. Clicking '+ Add Leave' must dynamically append sequential leave balance deduction dropdown tiers.
- 3. Container card must render with 1px solid #E4E7EC border and 8px border-radius.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Dedicated '+ Add Leave' Action Enabling Multi-Tier Leave Allocation](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_missing_add_leave.png)

---

### UI-DEFECT-89: Grace Period Policy: Deviation Frequency Dropdown Prematurely Pre-Selected with 'Weekly' by Default Instead of Unselected Placeholder State ('Select ∨')

- **Module:** Attendance Policy — Grace Period (Deviation Frequency & Deduction Default Values)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Create Grace Period Policy modal (sp.dev.zoolwork.com/attendance/Configuration/policy), the deviation frequency dropdown under 'When deviations are' ('times per') is prematurely pre-populated with 'Weekly' by default upon modal opening. In contrast, all peer dropdowns in the same form ('Late check-in', 'Early check-out', 'more than', 'Leave Type') correctly initialize with the unselected placeholder 'Select ∨'. Pre-selecting 'Weekly' bypasses deliberate administrator choice, creates inconsistency with peer form controls, and risks unintentional weekly deduction rules if the user intended monthly or alternate intervals. Per Figma V2 Node 500-53768, all deviation controls must open in an unselected placeholder state ('Select ∨').

#### Actual Result (Live Portal)
- 1. In the 'When deviations are' section, the frequency interval dropdown ('times per') is hardcoded to 'Weekly' by default upon modal opening.
- 2. All peer dropdowns in the same modal ('more than', 'Late check-in', 'Early check-out', 'Leave Type') correctly initialize to unselected placeholder 'Select ∨'.
- 3. Pre-selecting 'Weekly' bypasses explicit user selection and risks accidental submission of weekly deduction policies without active user intent.

**Actual Evidence Screenshot:**
![Actual Portal: 'Weekly' Prematurely Pre-Selected by Default vs 'Select ∨' on Peer Dropdowns](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_weekly_dropdown_default.png)

#### Expected Result (Figma V2 Specification)
- 1. Per Figma V2 'V2_Scheduler & Policy' (Node 500-53768), the frequency dropdown must initialize in an unselected placeholder state ('Select ∨'), exactly matching peer dropdowns in the form.
- 2. The user must be required to actively select their desired frequency interval ('Weekly', 'Monthly', etc.) prior to policy creation.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Clean Unselected Placeholder State ('Select ∨') for All Deviation Controls](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_grace_period_policy_drawer.png)

---

### UI-DEFECT-90: Grace Period Policy: Policy Name Input Placeholders Inconsistent vs Figma V2 (Arabic Input Missing Placeholder 'الإسكان' & English Inconsistency)

- **Module:** Attendance Policy — Grace Period (Policy Name Placeholders)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Create Grace Period Policy modal at sp.dev.zoolwork.com/attendance/Configuration/policy, the Policy Name input fields display placeholder discrepancies against Figma V2: 1. Arabic Name Placeholder: In Figma V2, the Arabic Name input displays designated placeholder text 'الإسكان' (Housing). In the live UI, the field is completely blank with no placeholder. 2. English Name Placeholder: Live UI displays 'Enter policy name' whereas Figma specifies a clean input with no placeholder text.

#### Actual Result (Live Portal)
- 1. Arabic Policy Name input has no placeholder (empty) instead of Figma designated 'الإسكان'.
- 2. English Policy Name input displays extraneous placeholder 'Enter policy name' vs Figma clean field.

**Actual Evidence Screenshot:**
![Actual Portal: Missing Arabic Placeholder and Inconsistent English Placeholder](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_placeholders.png)

#### Expected Result (Figma V2 Specification)
- 1. Arabic Policy Name input must display placeholder 'الإسكان' per Figma V2 design system.
- 2. Policy Name inputs must follow consistent placeholder conventions across all policy creation forms.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Arabic Placeholder 'الإسكان' Specified](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_placeholders.png)

---

### UI-DEFECT-91: Grace Period Policy 'Deduct' Days Field Value Pre-populated with '0' as Active Value Instead of Placeholder, Causing Appended Leading Zero ('03.5') on User Input

- **Module:** Attendance Policy — Grace Period (Deduct Days Number Input Formatting & Leading Zero Defect)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Create Grace Period Policy modal at sp.dev.zoolwork.com/attendance/Configuration/policy, the 'Deduct' day(s) field exhibits a critical form interaction and input formatting defect: 1. Value vs Placeholder Misimplementation: The input field is initialized with an active string/numeric value of '0' (controlled state value={0}) rather than being initialized empty with an optional placeholder (as specified in approved Figma V2 Node 500-53768, which shows a blank input). 2. Lack of Auto-Clear / Selection on Focus: When the user clicks or focuses the input field, the pre-populated '0' is not cleared, nor is it highlighted/selected. 3. Input String Corruption: As the user enters a desired numeric deduction value (e.g. '3.5' or '1'), the keystrokes are appended after the initial zero, resulting in corrupt values with leading zeros such as '03.5' or '01'. The user is forced to perform manual backspace deletion to fix the value, risking backend API validation rejections and payroll deduction calculation discrepancies.

#### Actual Result (Live Portal)
- 1. 'Deduct' input is pre-populated with active value '0' rather than an empty placeholder.
- 2. Focusing the input field does not clear or select the '0'.
- 3. Entering numbers appends to the zero, resulting in invalid leading-zero strings (e.g., '03.5' instead of '3.5').

**Actual Evidence Screenshot:**
![Actual Portal: Hardcoded '0' Fails to Clear on Focus, Appending Input to '03.5'](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_deduct_leading_zero.png)

#### Expected Result (Figma V2 Specification)
- 1. The 'Deduct' day(s) field must open completely blank per Figma V2, with no hardcoded pre-populated value.
- 2. If a default numeric value is ever used, focusing the input must auto-select all text or clear the initial zero upon first keystroke.
- 3. Input sanitization must strip unnecessary leading zeros and ensure clean decimal values (e.g. '3.5' instead of '03.5').

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Clean Blank Input Field Without Pre-populated Zero](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_deduct_leading_zero.png)

---

### UI-DEFECT-92: Attendance Policy: Grace Period Creation Toast Notification Copy ('Success' vs 'Grace period Created Successfully'), Dynamic Name Interpolation, & Leading Icon Mismatch

- **Module:** Attendance Policy — Grace Period (Creation Toast Notification)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), creating a Grace Period policy triggers a toast notification with multiple design discrepancies vs approved Figma V2 (Node 500-53768): 1. Title Copy: Live toast displays generic static text 'Success'. Figma V2 specifies 'Grace period Created Successfully'. 2. Subtitle Copy & Name Interpolation: Live toast displays static text 'Grace period policy created' without dynamic interpolation of the newly created policy name. In Figma V2, the toast dynamically interpolates '<Policy Name> created successfully' (e.g. 'Production OT created successfully' / 'Production GP created successfully'). 3. Leading Icon: Live toast renders an exclamation mark '(!)' inside a circular warning badge rather than the approved semantic green dual-ring checkmark '(✓)'.

#### Actual Result (Live Portal)
- 1. Toast header displays generic static copy 'Success' instead of 'Grace period Created Successfully'.
- 2. Toast body displays static text 'Grace period policy created' without dynamic interpolation of the newly created policy name.
- 3. Leading icon renders as an alert exclamation '(!)' instead of semantic checkmark '(✓)'.

**Actual Evidence Screenshot:**
![Actual Portal: Generic 'Success' Toast & (!) Icon](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_create_toast.png)

#### Expected Result (Figma V2 Specification)
- 1. Toast header must display 'Grace period Created Successfully' per approved Figma V2 design (Node 500-53768).
- 2. Toast body must dynamically interpolate the configured policy name: '<Policy Name> created successfully'.
- 3. Leading icon must render the dual-ring success checkmark '(✓)' (#12B76A).

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: 'Grace period Created Successfully' with Dynamic Policy Name & (✓) Icon](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_create_toast.png)

---

### UI-DEFECT-93: Attendance Policy Edit Flow: Grace Period Toast Notification Erroneously Displays 'Grace period policy created' Instead of 'Grace period Edited Successfully' with Dynamic Policy Name Interpolation

- **Module:** Attendance Policy — Grace Period (Edit Flow Toast Notification)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), modifying an existing Grace Period policy triggers an erroneous toast notification: 1. Action Verb Mismatch: Saving changes to an existing Grace Period policy erroneously triggers the creation toast 'Grace period policy created' instead of the dedicated edit confirmation 'Grace period Edited Successfully'. 2. Subtitle Copy & Name Interpolation: Live toast displays static text without dynamic policy name interpolation. Figma V2 specifies '<Policy Name> edited successfully' (e.g. 'Production GP edited successfully'). 3. Icon Mismatch: Toast displays an alert exclamation mark '(!)' instead of the semantic success checkmark '(✓)'.

#### Actual Result (Live Portal)
- 1. Editing an existing Grace Period policy erroneously displays 'Grace period policy created' instead of 'Grace period Edited Successfully'.
- 2. Header displays generic 'Success' rather than specific edit confirmation.
- 3. Toast fails to dynamically interpolate the edited policy name.
- 4. Leading icon displays alert exclamation mark '(!)' instead of semantic success checkmark '(✓)'.

**Actual Evidence Screenshot:**
![Actual Portal: Erroneous 'created' Copy Triggered on Edit Flow](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_edit_toast.png)

#### Expected Result (Figma V2 Specification)
- 1. Toast header must display 'Grace period Edited Successfully' per approved Figma V2 design (Node 500-53768).
- 2. Toast body must dynamically interpolate the edited policy name: '<Policy Name> edited successfully'.
- 3. Leading icon must render semantic success checkmark '(✓)'.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: 'Grace period Edited Successfully' with Dynamic Policy Name & (✓) Icon](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_edit_toast.png)

---

### UI-DEFECT-94: Grace Period Policy: Landing Page Table Headers, Column Headers, Units, and All Action Toaster Messages (Create, Edit, Delete) Completely Unlocalized in Arabic Mode

- **Module:** Attendance Policy — Grace Period (Arabic Localization & RTL)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** When switching the portal to Arabic RTL mode at sp.dev.zoolwork.com/attendance/Configuration/policy (Tab 'فترة السماح'), the Grace Period landing page table, column headers, units, and all operational feedback notifications fail Arabic localization: 1. Table Card Header: Displays raw English 'Grace period Policy list' instead of Arabic ('قائمة سياسة فترة السماح'). 2. Table Column Headers: 4 out of 5 columns display in raw English: 'Late Check-in allowed', 'Early Check-out allowed', 'Deviations applicable', and 'Deduct days - leave balance from' (only 'الاسم' is localized). 3. Units & Data Badges: Duration badges render in English with reversed RTL word order ('mins 30', 'mins 15', 'days 0') instead of localized Arabic ('30 دقيقة', '0 يوم'). 4. Action Toaster Feedback: Triggering Create, Edit, or Delete actions displays English toasts ('Success', 'Grace period policy created', 'Grace period Edited Successfully', 'Grace period deleted successfully') without Arabic translation ('تم إنشاء سياسة فترة السماح بنجاح', 'تم تعديل سياسة فترة السماح بنجاح', 'تم حذف سياسة فترة السماح بنجاح'). 5. Delete Dialog: Confirmation modal copy remains in English.

#### Actual Result (Live Portal)
- 1. Table card header renders in English 'Grace period Policy list' in Arabic RTL mode.
- 2. Four table column headers remain in English ('Late Check-in allowed', 'Early Check-out allowed', 'Deviations applicable', 'Deduct days - leave balance from').
- 3. Duration and deduction units display in English with inverted RTL word order ('mins 30', 'days 0').
- 4. All operational toaster feedback notifications (Create, Edit, Delete) trigger in English with zero Arabic translation.
- 5. Delete confirmation modal displays unlocalized English text.

**Actual Evidence Screenshot:**
![Actual Portal: Unlocalized Table Card Header, Column Headers, Units, & Toasts in Arabic Mode](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_unlocalized_arabic.png)

#### Expected Result (Figma V2 Specification)
- 1. Table card header must render localized Arabic 'قائمة سياسة فترة السماح' per approved Figma V2 (Node 500-53768 & Node 3702-97230).
- 2. All column headers must be fully localized into Arabic (e.g. 'السماح بتسجيل الدخول المتأخر', 'السماح بتسجيل الخروج المبكر', 'الانحرافات المطبقة', 'خصم الأيام من رصيد الإجازة').
- 3. Units must display in proper Arabic RTL format (e.g. '30 دقيقة', '0 يوم').
- 4. All action feedback toasts must display in grammatically correct Arabic with dynamic policy name interpolation ('تم إنشاء سياسة [اسم السياسة] بنجاح', 'تم تعديل سياسة [اسم السياسة] بنجاح', 'تم حذف سياسة [اسم السياسة] بنجاح').

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Comprehensive Arabic RTL Localization across Grace Period Policies & Feedback](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_grace_period_policy_drawer.png)

---

### UI-DEFECT-95: Attendance Policy Edit Flow: Grace Period Policy Arabic Name ('name.ar') Fails to Pre-populate in Form Input Field, Risking Silent Data Loss on Save

- **Module:** Attendance Policy — Grace Period (Edit Flow Form Binding & Bilingual State)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), editing an existing Grace Period policy demonstrates a severe frontend state-binding failure: 1. Field Binding Omission: While the English policy name ('name.en') correctly pre-populates into the 'Policy Name' input, the 'Arabic' input field remains completely blank. 2. Backend Verification: DevTools Network inspection proves that the policy payload successfully includes the bilingual Arabic string ('name': { 'en': 'Create Grace Period Policy', 'ar': 'إنشاء سياسة فترة السماح' }), verifying that the backend database stores the Arabic translation. 3. Silent Data Loss Hazard: If an administrator edits any other policy attribute (e.g. deviation minutes, deviation threshold, or deduction days) and submits the form via 'Save Changes', the empty Arabic input field serializes an empty string or null into the PATCH/PUT payload, silently overwriting and wiping out the existing Arabic translation in the database.

#### Actual Result (Live Portal)
- 1. In the 'Edit Grace Period Policy' modal, the Arabic policy name input field is completely blank upon opening.
- 2. The loaded API entity contains a valid Arabic name ('name.ar': 'إنشاء سياسة فترة السماح'), but the UI fails to bind it to the form control.
- 3. Saving policy changes sends an empty/null Arabic name, resulting in silent data loss of bilingual policy names.

**Actual Evidence Screenshot:**
![Actual Portal: Empty Arabic Input Field in Edit Modal Despite Populated 'name.ar' in API Payload](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_edit_arabic_not_prepopulated.png)

#### Expected Result (Figma V2 Specification)
- 1. The 'Edit Grace Period Policy' modal must correctly pre-populate both 'name.en' and 'name.ar' from the loaded policy record.
- 2. The Arabic input state must be initialized with 'policy.name?.ar || ""' on modal mount.
- 3. Saving policy edits must preserve the existing Arabic translation unless explicitly cleared or modified by the administrator.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Full Bilingual Pre-population and State Binding across Policy Edit Flows](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_grace_period_policy_drawer.png)

---

### UI-DEFECT-96: CRITICAL TESTING BLOCKER: Grace Period Policy Edit Flow Fails with Error 'Cit.Attendance:1505' ('Another policy already has exactly the same settings'), Blocking Policy Modifications

- **Module:** Attendance Policy — Grace Period (API Contract & Edit Mutation Blocker)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy), clicking 'Save Changes' in the 'Edit Grace Period Policy' modal fails with a fatal HTTP API error and leaves the modal permanently stuck open: 1. Duplicate Settings Validation Error: The backend rejects the edit request with error code 'Cit.Attendance:1505' and message 'Another policy of this type already has exactly the same settings. The policy "Create Grace Period Policy" (4863ee68-ae85-4e4...) already exists with these settings'. 2. Root Cause: The backend uniqueness validation logic compares the submitted policy settings against all active policies without excluding the ID of the policy currently being edited ('WHERE id != currentPolicyId'), OR because the edit mutation methodology creates a new ledger entry while the previous ledger record remains active ('isActive: true'), generating an immediate duplicate collision against itself. 3. Total Testing & Administrative Blocker: Administrators are completely unable to update, fine-tune, or correct existing Grace Period policies. 4. Zero Frontend Error Feedback: The frontend completely ignores the API rejection, failing to display any error banner, inline field notification, or toast message, leaving the user trapped on the modal.

#### Actual Result (Live Portal)
- 1. Clicking 'Save Changes' in the Edit Grace Period Policy modal dispatches an API request that immediately fails with error 'Cit.Attendance:1505'.
- 2. Backend rejects the request claiming another policy already has the exact same settings, erroneously matching the existing record being edited.
- 3. The modal remains stuck open, the button is non-functional, and zero error feedback is rendered on the UI.
- 4. Complete administrative inability to edit or update existing Grace Period policies.

**Actual Evidence Screenshot:**
![Actual Portal: Edit Grace Period Policy API Fails with Error Cit.Attendance:1505 and Modal Stuck Open](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_edit_1505_error.png)

#### Expected Result (Figma V2 Specification)
- 1. Editing a Grace Period policy must successfully update and save policy parameters via PATCH/PUT API.
- 2. Backend uniqueness validation must exclude the current policy ID being updated ('Id != currentId').
- 3. Previous ledger versions must be deactivated ('isActive = false') atomically when creating new ledger entries.
- 4. Frontend must display a clear, localized success toast upon save ('Grace period Edited Successfully') or an explicit error banner if the API rejects the request.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Seamless Grace Period Policy Modification, Persistence, and Feedback](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_grace_period_policy_drawer.png)

---

### UI-DEFECT-97: CRITICAL TESTING BLOCKER: 'Delete' Action in Grace Period Policy Row / Modal is Completely Non-Functional — Frontend Fails to Dispatch DELETE API Call, Permanently Blocking Policy Deletion

- **Module:** Attendance Policy — Grace Period (Delete Flow Frontend Blocker)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Grace Period'), attempting to delete a policy via the row three-dot kebab menu ('Delete') and confirmation dialog fails completely on the frontend: 1. Dead Click / Zero API Dispatch: Clicking the 'Delete' confirmation button produces no network request in DevTools Network tab. The frontend fails to invoke the deletion mutation API, leaving the policy unchanged in the table. 2. Systematic Across Policy Tables: This defect mirrors the critical deletion failure identified in Break Policy (UI-DEFECT-87), demonstrating a systematic frontend disconnect where delete dialog action buttons are not hooked to the attendance policy delete API service. 3. Total Functional Blocker: QA and administrators cannot delete or remove obsolete, duplicate, or test Grace Period policies, permanently cluttering active policies.

#### Actual Result (Live Portal)
- 1. Clicking 'Delete' for a Grace Period policy fails to dispatch any HTTP request to the backend.
- 2. The DevTools Network tab displays zero requests upon confirming deletion.
- 3. The policy remains permanently in the list, completely blocking administrators from deleting Grace Period policies.

**Actual Evidence Screenshot:**
![Actual Portal: Delete Action Triggered on Grace Period Policy with Zero Network Requests Dispatched](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_delete_dead_click.png)

#### Expected Result (Figma V2 Specification)
- 1. Confirming deletion must dispatch 'DELETE /api/companies/{companyId}/attpolicies/{id}'.
- 2. Upon successful 200/204 response, the deleted policy must be removed from the table list.
- 3. A localized success toast ('Grace period deleted successfully' / 'تم حذف سياسة فترة السماح بنجاح') must be displayed.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Responsive Policy Deletion, Active API Dispatch, & Feedback](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_grace_period_policy_drawer.png)

---

### UI-DEFECT-98: Overtime Policy: Creation Toast Notification Copy ('Success' vs 'Overtime Created Successfully'), Dynamic Name Interpolation, & Leading Icon Mismatch ('(!)' vs '(✓)')

- **Module:** Attendance Policy — Overtime (Creation Toast Notification)
- **Severity:** `P3 - MEDIUM`
- **Date Logged:** 24-Nov-2026
- **Description:** Upon submitting the Create Overtime Policy drawer/modal, the toast notification suffers from multiple discrepancies against Figma V2 specification (Node 500-53768): 1. Header Mismatch: Displays generic 'Success' instead of approved 'Overtime Created Successfully'. 2. Static Copy & Zero Dynamic Name Interpolation: Subtitle statically displays 'Overtime policy created' without interpolating the policy name ('<Policy Name> created successfully'), leaving administrators without confirmation of the policy created. 3. Leading Icon Mismatch: Employs an amber/red alert warning exclamation icon '(!)' instead of an green checkmark '(✓)' success icon. 4. Arabic RTL Failure: Toast messages remain in English in Arabic RTL mode instead of displaying 'تم إنشاء سياسة العمل الإضافي بنجاح'. Exact parity with UI-DEFECT-90 (Break) and UI-DEFECT-92 (Grace Period).

#### Actual Result (Live Portal)
- 1. Toast header displays generic 'Success'.
- 2. Toast body displays static 'Overtime policy created' with zero dynamic policy name interpolation.
- 3. Leading icon is an alert exclamation '(!)' instead of a checkmark circle '(✓)'.
- 4. Toast remains in English when creating in Arabic RTL mode.

**Actual Evidence Screenshot:**
![Actual Portal: Overtime Creation Toast Notification ('Success' / 'Overtime policy created' with Exclamation Icon)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_overtime_create_toast.png)

#### Expected Result (Figma V2 Specification)
- 1. Toast title must be 'Overtime Created Successfully'.
- 2. Toast body must dynamically interpolate the policy name: '<Policy Name> created successfully' (e.g. 'Production OT created successfully').
- 3. Leading icon must be a green checkmark circle '(✓)'.
- 4. In Arabic RTL mode, display 'تم إنشاء سياسة العمل الإضافي بنجاح'.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Overtime Creation Toast Notification ('Overtime Created Successfully' with Green Checkmark)](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_overtime_policy_drawer.png)

---

### UI-DEFECT-99: CRITICAL TESTING BLOCKER: Overtime Policy Edit Flow Fails with Error 'Cit.Attendance:1505' ('Another policy of this type already has exactly the same settings. Change at least one setting') — Backend Validator Fails to Exclude Current Policy ID, Permanently Blocking Policy Modifications

- **Module:** Attendance Policy — Overtime (Edit Flow Backend Blocker)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Overtime'), editing an existing policy and clicking 'Save Changes' fails with HTTP 400 'Cit.Attendance:1505': 1. Backend Self-Collision: The backend uniqueness validator checks active overtime policies for duplicate settings without excluding the record's own ID ('Id != currentPolicyId'). 2. Save Blocked Without Multiplier Mutation: If an administrator edits the policy name, Arabic name, or description, or saves without altering multiplier numbers, the backend rejects the update with error 'The policy “...” already has exactly the same settings. Change at least one setting.'. 3. Modal Stuck Permanently: The drawer/modal remains stuck open with an error toast, completely preventing normal policy maintenance. Exact parity with UI-DEFECT-96 (Grace Period).

#### Actual Result (Live Portal)
- 1. Clicking 'Save Changes' triggers backend HTTP 400 error 'Cit.Attendance:1505': 'The policy “...” already has exactly the same settings. Change at least one setting.'.
- 2. The edit modal remains permanently stuck open, blocking the user from saving.
- 3. The backend uniqueness query self-collides against the active policy record being updated.

**Actual Evidence Screenshot:**
![Actual Portal: Overtime Policy Edit Fails with 'Cit.Attendance:1505' Uniqueness Error Toast](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_overtime_edit_1505_error.png)

#### Expected Result (Figma V2 Specification)
- 1. Modifying and saving an Overtime policy must successfully update MongoDB and return HTTP 200 OK.
- 2. The uniqueness validator must exclude the current policy ID being updated: 'p.Id != currentPolicyId'.
- 3. Upon saving, the drawer must close smoothly and display 'Overtime Edited Successfully' with dynamic name interpolation.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Seamless Policy Modification, Proper Ledger Updates, & Confirmation](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_overtime_policy_drawer.png)

---

### UI-DEFECT-100: CRITICAL TESTING BLOCKER: 'Delete' Action in Overtime Policy Row / Confirmation Modal is Completely Non-Functional — Frontend Fails to Dispatch DELETE API Call (Dead Click, 0 Network Activity), Permanently Blocking Policy Deletion

- **Module:** Attendance Policy — Overtime (Delete Flow Frontend Blocker)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Overtime'), attempting to delete a policy via the row three-dot kebab menu ('Delete') and confirmation dialog fails completely on the frontend: 1. Dead Click / Zero API Dispatch: Clicking the 'Delete' button in the confirmation modal produces 0 HTTP requests in DevTools Network tab. The frontend fails to dispatch any DELETE request to '/api/companies/{companyId}/attpolicies/{id}'. 2. Policy Remains Active: The policy is never deleted from MongoDB or removed from the reactive table state. 3. Systematic Across All Policy Tables: This defect mirrors the critical deletion dead-clicks identified in Break Policy (UI-DEFECT-87) and Grace Period Policy (UI-DEFECT-97), confirming a global frontend flaw across policy delete dialogs. 4. Total QA / Admin Blocker: Administrators cannot delete obsolete or invalid test Overtime policies.

#### Actual Result (Live Portal)
- 1. Confirming deletion produces 0 network requests in DevTools.
- 2. The frontend fails to invoke the policy deletion mutation API.
- 3. The Overtime policy remains permanently in the list, completely blocking administrators from deleting policies.

**Actual Evidence Screenshot:**
![Actual Portal: Delete Action Triggered on Overtime Policy with Zero Network Requests Dispatched](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_overtime_delete_dead_click.png)

#### Expected Result (Figma V2 Specification)
- 1. Confirming deletion must dispatch 'DELETE /api/companies/{companyId}/attpolicies/{id}'.
- 2. Upon successful 200/204 response, the deleted policy must be removed from the table list.
- 3. A localized success toast ('Overtime policy deleted successfully' / 'تم حذف سياسة العمل الإضافي بنجاح') must be displayed.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Responsive Policy Deletion, Active API Dispatch, & Feedback](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_overtime_policy_drawer.png)

---

### UI-DEFECT-101: Grace Period Policy: Forced Mandatory Leave Type Deduction When User Does Not Wish to Deduct Leave (Missing 'Not Applicable' Option in Dropdown & Inflexible HR Workflow)

- **Module:** Attendance Policy — Grace Period (Leave Deduction Optionality)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 24-Nov-2026
- **Description:** In the Grace Period Policy creation and edit drawers, the 'Leave Type' dropdown forces the user to select an active leave type ('Annual Leave', 'Casual Leave', 'Sick Leave') with no option to select 'Not Applicable' or leave it empty: 1. Backend Schema Disconnect: In backend GracePeriodPolicyDto, GracePeriodLeaveDeductionType explicitly supports '0 = NotApplicable'. The backend was architected to allow optional leave deduction for companies that only track tardiness without deducting balances. 2. Frontend Mandate: The UI forces selecting a leave type even when 'Deduct 0 day(s)' is specified, persisting an invalid leave type linkage. 3. Saudi Labor Law & Compliance: Forcing leave deductions for tardiness without optionality risks illegal deductions from statutory Sick Leave (Article 117) or Annual Leave (Article 109). 4. Inflexible HR Workflow: Employers who manage attendance tardiness through payroll salary deductions or disciplinary warnings rather than deducting leave days are blocked from configuring a compliant Grace Period policy.

#### Actual Result (Live Portal)
- 1. UI forces mandatory selection of Leave Type ('Annual Leave', 'Casual Leave', 'Sick Leave').
- 2. Dropdown omits 'Not Applicable' / 'None', preventing users from creating Grace Period policies without leave deduction.
- 3. Even with 'Deduct 0 days', the UI requires picking a leave type.

**Actual Evidence Screenshot:**
![Actual Portal: Forced Leave Type Selection with Deduct 0 Days and Missing 'Not Applicable' Option](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_grace_period_leave_deduction_mandatory.png)

#### Expected Result (Figma V2 Specification)
- 1. Leave deduction must be completely optional: UI must provide an unselected state ('Select ∨') or an explicit 'Not Applicable' option (matching backend GracePeriodLeaveDeductionType.NotApplicable = 0).
- 2. If user specifies 'Deduct 0 day(s)', the UI must not force selecting an active leave type.
- 3. Alternatively, provide a toggle checkbox ('Deduct from leave balance') to enable or disable leave deduction entirely for tardiness, ensuring full compliance with Saudi Labor Law (Articles 109 & 117).

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Optional Leave Deduction & Compliance-Safe Configuration](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_grace_period_policy_drawer.png)

---

### UI-DEFECT-102: CRITICAL ARCHITECTURAL / API BLOCKER: Overtime Policy Backend Ledger Fails to Deactivate Previous Record on Edit ('isActive' Remains True), Creating Duplicate Active Policies in Table and Ledger

- **Module:** Attendance Policy — Overtime (Ledger Deactivation Failure)
- **Severity:** `P1 - CRITICAL`
- **Date Logged:** 25-Nov-2026
- **Description:** In the Attendance Policy module (sp.dev.zoolwork.com/attendance/Configuration/policy, Tab 'Overtime'), editing an existing policy setting and saving causes the backend to insert a new document while failing to set 'isActive: false' on the previous policy version: 1. Multiple Active Policies: 'GET /api/companies/{companyId}/attpolicies?state=active&type=overtime' returns multiple documents with 'isActive: true' for the same policy identity. 2. Duplicate Table Rows: The live Overtime landing page table renders 3 active rows simultaneously with identical policy names ('Overtime Audit 3697') with differing multipliers ('Working day: 1.5x', 'Working day: 2x', 'Working day: 2.5x'). 3. Payroll Calculation Corruption: Conflicting active overtime policies in the same company create non-deterministic overtime wage calculations in payroll shifts. Exact parity with UI-DEFECT-85 (Break Policy).

#### Actual Result (Live Portal)
- 1. Modifying and saving an Overtime policy leaves prior policy versions with 'isActive: true'.
- 2. 'GET /attpolicies?state=active&type=overtime' returns multiple active records for the same policy.
- 3. The Overtime table displays duplicate active rows for the same policy name.

**Actual Evidence Screenshot:**
![Actual Portal: Overtime Table Showing 3 Active Duplicate Rows for the Same Policy](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_overtime_ledger_duplicate_active.png)

#### Expected Result (Figma V2 Specification)
- 1. Policy modification must update MongoDB in-place or atomically set 'isActive: false' on the prior policy document.
- 2. Only exactly ONE active overtime policy per configured type may exist in the active ledger.
- 3. The Overtime table must display exactly one row per policy.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Clean Single Active Policy Ledger State](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_overtime_policy_drawer.png)

---

### UI-DEFECT-103: Overtime Policy: Table Rule Labels ('All Extra Time'), Multiplier Badges ('Working day: 1.5x'), Card Header, & Toasts Completely Unlocalized in Arabic RTL Mode

- **Module:** Attendance Policy — Overtime (Arabic RTL Localization)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 25-Nov-2026
- **Description:** When accessing the Overtime Policy module in Arabic RTL mode (/attendance/Configuration/policy, Tab 'العمل الإضافي'), key UI elements remain in English: 1. Table Rule Labels: Table cells display hardcoded English 'All Extra Time' instead of Arabic 'جميع الساعات الإضافية'. 2. Multiplier Badges: Table displays English 'Working day: 1.5x' / 'Working day: 2x' instead of Arabic 'يوم عمل: 1.5x'. 3. Card Header: Title displays English 'Overtime Policy list' instead of Arabic 'قائمة سياسات العمل الإضافي'. 4. Operational Toaster Messages: Create and Edit toast notifications render in English ('Success' / 'Overtime policy created') instead of Arabic ('تم إنشاء سياسة العمل الإضافي بنجاح'). Exact parity with UI-DEFECT-83 (Break) and UI-DEFECT-94 (Grace Period).

#### Actual Result (Live Portal)
- 1. Table rule cell renders in English: 'All Extra Time'.
- 2. Multiplier badges render in English: 'Working day: 1.5x'.
- 3. Card header renders in English: 'Overtime Policy list'.
- 4. Operation toasts render in English instead of Arabic.

**Actual Evidence Screenshot:**
![Actual Portal: Overtime Table in Arabic Mode Displaying Hardcoded English Strings](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_overtime_unlocalized_arabic.png)

#### Expected Result (Figma V2 Specification)
- 1. Table rule cell must display localized Arabic string: 'جميع الساعات الإضافية'.
- 2. Multiplier badges must display: 'يوم عمل: 1.5x', 'يوم راحة: 2x', 'عطلة رسمية: 2.5x'.
- 3. Card header must display: 'قائمة سياسات العمل الإضافي'.
- 4. Toast notifications must display localized Arabic text: 'تم إنشاء سياسة العمل الإضافي بنجاح'.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Complete Arabic Localization across Overtime Module](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_overtime_policy_drawer.png)

---

### UI-DEFECT-104: Overtime Policy: Buffer Time Checkbox Triggers Error Toast with Zero Inline Field Highlighting & Missing Inline Error Feedback

- **Module:** Attendance Policy — Overtime (Buffer Duration Validation)
- **Severity:** `P2 - HIGH`
- **Date Logged:** 25-Nov-2026
- **Description:** In the Create/Edit Overtime Policy drawer, checking 'Set a buffer time before overtime starts.' enables buffer duration. Submitting the form without specifying a duration displays a floating toast 'Error: Please enter a valid buffer duration', but completely fails to provide inline visual validation: 1. Zero Field Highlighting: The buffer duration input field container is not styled with red border error highlighting (.ng-invalid.ng-dirty). 2. Missing Inline Error Label: No inline text message ('Buffer duration is required') appears beneath the input. 3. Usability Violation: Users in a complex multi-field drawer must guess which field caused the submission block. Exact parity with UI-DEFECT-75 (Global Policy Modals: Silent Validation Failure & Missing Inline Highlighting).

#### Actual Result (Live Portal)
- 1. Submitting with enabled buffer time and empty duration triggers toast 'Please enter a valid buffer duration'.
- 2. The input field displays zero red border highlighting or error state.
- 3. Zero inline error label is displayed beneath the field.

**Actual Evidence Screenshot:**
![Actual Portal: Buffer Time Error Toast with Zero Inline Field Highlighting](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_overtime_buffer_validation.png)

#### Expected Result (Figma V2 Specification)
- 1. When buffer duration is invalid, the input must receive red border error styling ('border-color: #D92D20').
- 2. An inline error label must be displayed beneath the input: 'Buffer duration is required' / 'مدة التخزين المؤقت مطلوبة'.
- 3. Client-side form validation must prevent submission before triggering API errors.

**Expected Specification Screenshot (Figma V2):**
![Figma V2 Spec: Clear Inline Field Validation & User Guidance](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/figma_overtime_policy_drawer.png)

---

### V2-DEFECT-01: Shift Templates CTA Button Mislabeled 'Create Work Plan'

- **Module:** Shift Templates Tab
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** On the Templates landing tab, the primary header button is erroneously labeled 'Create Work Plan' instead of 'Create Shift Template'.

#### Actual Result (Live Portal)
- CTA button is labeled 'Create Work Plan' despite being on the Shift Templates tab.

**Actual Evidence Screenshot:**
![Actual Mislabeled CTA ('Create Work Plan')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_mislabeled_button.png)

#### Expected Result (Figma V2 Specification)
- CTA button must be labeled 'Create Shift Template' matching Figma V2 navigation.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 CTA ('Create Shift Template')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_figma_action.png)

---

### V2-DEFECT-02: Work Plan Creation Missing Inline Attendance Policy Selectors

- **Module:** Work Plan Creation
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** Work Plan wizard lacks inline policy attachment selectors (Grace Period, Overtime, Break Deduction) specified in Figma V2.

#### Actual Result (Live Portal)
- Work Plan form has zero policy selection controls, requiring detached multi-page configuration.

**Actual Evidence Screenshot:**
![Actual Form Missing Policy Selectors](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_missing_policy_linkage.png)

#### Expected Result (Figma V2 Specification)
- Inline selector dropdowns for Grace Period Policy, Overtime Policy, and Break Deduction Policy directly on the creation screen.

**Expected Specification Screenshot (Figma V2):**
![Expected Figma V2 Inline Policy Linkage Selectors](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_expected_policy_linkage.png)

---

### V2-DEFECT-05: Global Arabic RTL Layout Direction Failure

- **Module:** Global Localization
- **Severity:** `P2 - HIGH`
- **Date Logged:** 18-Nov-2026
- **Description:** Switching the UI language to Arabic updates text strings but fails to switch the HTML document direction to dir='rtl', keeping sidebar and controls on the left.

#### Actual Result (Live Portal)
- Arabic text renders inside an LTR container (dir='ltr'), sidebar remains on the left, alignment is inverted.

**Actual Evidence Screenshot:**
![Actual Arabic LTR Sidebar (dir='ltr')](file:///d:/Code/Attendance%20Testing/UI%20Defects/screenshots/annotated/annotated_actual_arabic_ltr_sidebar.png)

#### Expected Result (Figma V2 Specification)
- Full RTL orientation: html dir='rtl', navigation sidebar flips to the right, inputs align right-to-left.

**Expected Specification Screenshot (Figma V2):**
*No expected screenshot required*

---
