# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

os.makedirs("UI Defects/screenshots/annotated", exist_ok=True)

def draw_header_banner(img, title_text, bg_color=(220, 38, 38)):
    w, h = img.size
    canvas = Image.new("RGB", (w, h + 50), (255, 255, 255))
    canvas.paste(img, (0, 50))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([(0, 0), (w, 50)], fill=bg_color)
    draw.text((20, 12), title_text, fill=(255, 255, 255))
    return canvas

# 1. UI-DEFECT-44: Table Columns & Missing Copy Previous Year
im_table = Image.open("scratch/holiday_audit/08_holiday_table_populated.png")
draw = ImageDraw.Draw(im_table)
# Box table headers
draw.rectangle([(150, 240), (1450, 310)], outline=(220, 38, 38), width=3)
draw.text((160, 215), "ACTUAL: Only 'Name', 'Type', 'Date' headers. MISSING 'Duration' and 'Status' columns!", fill=(220, 38, 38))
# Box top action bar
draw.rectangle([(1200, 190), (1500, 240)], outline=(220, 38, 38), width=3)
draw.text((950, 165), "ACTUAL: 'Copy Previous Year' action is completely MISSING!", fill=(220, 38, 38))
ann_table_act = draw_header_banner(im_table, "ACTUAL: Company Holiday List Table Layout & Missing Columns / Actions")
ann_table_act.save("UI Defects/screenshots/annotated/annotated_actual_holiday_table_layout_gaps.png")

# Expected UI-DEFECT-44: Figma V2 table
im_exp44 = Image.open("scratch/figma_crops/row1_frames.png").resize((1400, 400))
ann_table_exp = draw_header_banner(im_exp44, "EXPECTED (FIGMA V2): Columns ['Holiday Name', 'Holiday Type', 'Duration', 'Dates', 'Status'] + 'Copy Previous Year'", bg_color=(22, 101, 52))
ann_table_exp.save("UI Defects/screenshots/annotated/annotated_expected_holiday_table_figma_v2.png")

# 2. UI-DEFECT-45: Disabled Kebab Menu on Past Holidays
im_kebab = Image.open("scratch/holiday_audit/14_two_holidays_table.png")
draw2 = ImageDraw.Draw(im_kebab)
# Box row 0 disabled kebab button
draw2.rectangle([(1400, 310), (1450, 360)], outline=(220, 38, 38), width=4)
draw2.text((900, 325), "ACTUAL: Kebab menu disabled for past holiday (Row 1). Edit/Delete completely BLOCKED!", fill=(220, 38, 38))
# Box row 1 future holiday
draw2.rectangle([(1400, 365), (1450, 415)], outline=(34, 197, 94), width=3)
draw2.text((1050, 380), "Future holiday kebab enabled", fill=(22, 101, 52))
ann_kebab_act = draw_header_banner(im_kebab, "ACTUAL: Row Action Kebab Menu Permanently Disabled for Past Holidays in Current Year")
ann_kebab_act.save("UI Defects/screenshots/annotated/annotated_actual_past_holiday_kebab_disabled.png")

im_exp45 = Image.open("scratch/holiday_audit/15_future_kebab_menu.png")
ann_kebab_exp = draw_header_banner(im_exp45, "EXPECTED: Action Kebab Menu must allow Edit & Delete with audit trail / permission rules", bg_color=(22, 101, 52))
ann_kebab_exp.save("UI Defects/screenshots/annotated/annotated_expected_kebab_actions_available.png")

# 3. UI-DEFECT-46: Silent Validation on Empty Modal
im_modal = Image.open("scratch/holiday_audit/03_empty_submit_validation.png")
draw3 = ImageDraw.Draw(im_modal)
# Box submit button
draw3.rectangle([(1000, 680), (1120, 740)], outline=(220, 38, 38), width=3)
draw3.text((600, 695), "ACTUAL: Submit clicked with empty fields -> Zero feedback, no error borders, no toast!", fill=(220, 38, 38))
ann_modal_act = draw_header_banner(im_modal, "ACTUAL: Silent Validation Failure on Empty Submit (No Feedback)")
ann_modal_act.save("UI Defects/screenshots/annotated/annotated_actual_holiday_modal_silent_validation.png")

im_exp46 = Image.open("scratch/holiday_audit/05_modal_filled_valid.png")
ann_modal_exp = draw_header_banner(im_exp46, "EXPECTED: Inline validation errors highlighting required fields ('Name', 'Type', 'Dates')", bg_color=(22, 101, 52))
ann_modal_exp.save("UI Defects/screenshots/annotated/annotated_expected_modal_validation_feedback.png")

# 4. UI-DEFECT-47: Delete Modal Typo & Abbreviated Title
im_del = Image.open("scratch/holiday_audit/17_delete_confirmation_modal.png")
draw4 = ImageDraw.Draw(im_del)
# Box title 'Delete'
draw4.rectangle([(550, 380), (650, 420)], outline=(220, 38, 38), width=3)
draw4.text((450, 350), "ACTUAL: Abbreviated Title 'Delete' (Figma: 'Delete Holiday')", fill=(220, 38, 38))
# Box message missing question mark
draw4.rectangle([(550, 420), (1050, 460)], outline=(220, 38, 38), width=3)
draw4.text((450, 470), "ACTUAL: Typo: 'Are you sure you want to delete this holiday' (MISSING QUESTION MARK '?')", fill=(220, 38, 38))
ann_del_act = draw_header_banner(im_del, "ACTUAL: Delete Modal Grammatical Typo (Missing '?') & Abbreviated Title")
ann_del_act.save("UI Defects/screenshots/annotated/annotated_actual_delete_holiday_modal_typo.png")

im_exp47 = Image.open("scratch/figma_crops/row4_frames.png").resize((1000, 300))
ann_del_exp = draw_header_banner(im_exp47, "EXPECTED (FIGMA V2): Title 'Delete Holiday', Message 'Are you sure you want to delete this holiday?'", bg_color=(22, 101, 52))
ann_del_exp.save("UI Defects/screenshots/annotated/annotated_expected_delete_holiday_figma_v2.png")

print("All annotated images generated successfully!")
