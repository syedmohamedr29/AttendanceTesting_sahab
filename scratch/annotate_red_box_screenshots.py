# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

SCREENSHOTS_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots"
V2_DIR = os.path.join(SCREENSHOTS_DIR, "v2_scheduler_policy")
ATT12_DIR = os.path.join(SCREENSHOTS_DIR, "attendance_12")
ANNOTATED_DIR = os.path.join(SCREENSHOTS_DIR, "annotated")
os.makedirs(ANNOTATED_DIR, exist_ok=True)

def draw_red_box(draw, bbox, width=5):
    # bbox: (x0, y0, x1, y1)
    for i in range(width):
        draw.rectangle([bbox[0]-i, bbox[1]-i, bbox[2]+i, bbox[3]+i], outline="red")

def annotate():
    print("=== Generating Red Line Annotated Screenshots ===", flush=True)

    # 1. Actual: Regular Shift Template Mislabeled Button
    p_actual_btn = os.path.join(V2_DIR, "02_regular_shift_template_tab.png")
    if os.path.exists(p_actual_btn):
        im = Image.open(p_actual_btn).convert("RGB")
        draw = ImageDraw.Draw(im)
        # Button "Create Work Plan" is located around top right: x ~ 1380 to 1570, y ~ 125 to 175
        draw_red_box(draw, (1350, 115, 1580, 180), width=6)
        out_path = os.path.join(ANNOTATED_DIR, "annotated_actual_mislabeled_button.png")
        im.save(out_path)
        print(f"Saved: {out_path}", flush=True)

    # 2. Expected: Figma Design Button / Header
    p_exp_design = os.path.join(SCREENSHOTS_DIR, "company_schedule_empty_state_expected_design.png")
    if os.path.exists(p_exp_design):
        im = Image.open(p_exp_design).convert("RGB")
        draw = ImageDraw.Draw(im)
        # Mark the title and the "Create" button in Figma design
        # "Create a work schedule for the company" is around center x: 300-800, y: 350-480
        # button "Create" is around center x: 450-550, y: 500-580
        draw_red_box(draw, (320, 340, 720, 580), width=6)
        out_path = os.path.join(ANNOTATED_DIR, "annotated_expected_figma_action.png")
        im.save(out_path)
        print(f"Saved: {out_path}", flush=True)

    # 3. Actual: Company Switch Crash (Attendance 12 blank white screen)
    p_crash = os.path.join(ATT12_DIR, "switched_to_attendance_12.png")
    if os.path.exists(p_crash):
        im = Image.open(p_crash).convert("RGB")
        draw = ImageDraw.Draw(im)
        # The entire screen is blank, draw a large red border around screen and a center box
        w, h = im.size
        draw_red_box(draw, (50, 50, w-50, h-50), width=8)
        draw_red_box(draw, (w//4, h//3, 3*w//4, 2*h//3), width=6)
        out_path = os.path.join(ANNOTATED_DIR, "annotated_actual_company_switch_crash.png")
        im.save(out_path)
        print(f"Saved: {out_path}", flush=True)

    # 4. Actual: Work Plan Missing Policy Selectors
    p_plan = os.path.join(V2_DIR, "02_regular_work_plan_tab.png")
    if os.path.exists(p_plan):
        im = Image.open(p_plan).convert("RGB")
        draw = ImageDraw.Draw(im)
        # Mark table / form container where policy bindings are missing
        draw_red_box(draw, (280, 200, 1550, 750), width=6)
        out_path = os.path.join(ANNOTATED_DIR, "annotated_actual_missing_policy_linkage.png")
        im.save(out_path)
        print(f"Saved: {out_path}", flush=True)

    # 5. Expected: Policy Linkages in Design
    p_exp_grid = os.path.join(SCREENSHOTS_DIR, "expected_fixed_schedule_grid.png")
    if os.path.exists(p_exp_grid):
        im = Image.open(p_exp_grid).convert("RGB")
        draw = ImageDraw.Draw(im)
        w, h = im.size
        # Mark policy & schedule definition matrix
        draw_red_box(draw, (30, 80, w-30, h-60), width=6)
        out_path = os.path.join(ANNOTATED_DIR, "annotated_expected_policy_linkage.png")
        im.save(out_path)
        print(f"Saved: {out_path}", flush=True)

    # 6. Actual: Arabic LTR Layout Defect
    p_ar = os.path.join(V2_DIR, "05_arabic_dashboard.png")
    if os.path.exists(p_ar):
        im = Image.open(p_ar).convert("RGB")
        draw = ImageDraw.Draw(im)
        # Mark the left-pinned sidebar that should be on the right in RTL
        draw_red_box(draw, (0, 0, 280, 950), width=8)
        out_path = os.path.join(ANNOTATED_DIR, "annotated_actual_arabic_ltr_sidebar.png")
        im.save(out_path)
        print(f"Saved: {out_path}", flush=True)

    print("All annotated screenshots generated successfully!", flush=True)

if __name__ == "__main__":
    annotate()
