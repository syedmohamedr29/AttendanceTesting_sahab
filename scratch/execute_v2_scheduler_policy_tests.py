# -*- coding: utf-8 -*-
import os
import sys
import time
from playwright.sync_api import sync_playwright

OUT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots\v2_scheduler_policy"
os.makedirs(OUT_DIR, exist_ok=True)

def login(page):
    print("Navigating to portal...", flush=True)
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
    if page.locator("#AbpTenantSwitchLink").is_visible():
        page.locator("#AbpTenantSwitchLink").click()
        page.wait_for_timeout(1000)
        page.locator(".modal.show input").first.fill("Attendance")
        page.locator(".modal.show button[type='submit']").first.click()
        page.wait_for_timeout(2000)
        
    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    page.locator("#LoginInput_Password").fill("Admin@123")
    page.locator("button[type='submit']").click()
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(3000)
    print("Login success:", page.url, flush=True)

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 950})
        page = context.new_page()
        
        login(page)
        
        # Switch to Attendance 11 if available
        print("Checking company selector...", flush=True)
        page.screenshot(path=os.path.join(OUT_DIR, "00_post_login_dashboard.png"))
        
        # -------------------------------------------------------------
        # MODULE 1: COMPANY WS -> Shift Template
        # -------------------------------------------------------------
        print("\n--- Testing Module 1: COMPANY WS ---", flush=True)
        page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "01_company_ws_main.png"))
        
        # Click Add Shift if present
        add_shift_btn = page.locator("button:has-text('Add Shift'), button:has-text('Create')").first
        if add_shift_btn.is_visible():
            print("Clicking Add Shift button on Company WS...", flush=True)
            add_shift_btn.click()
            page.wait_for_timeout(2000)
            page.screenshot(path=os.path.join(OUT_DIR, "01_company_ws_add_shift_modal.png"))
            
            # Check modal title & fields
            m_title = page.locator(".modal.show h1, .modal.show h2, .modal.show h3, .modal.show h4, .modal.show h5, .modal.show .modal-title").all_inner_texts()
            print("Modal Title:", m_title, flush=True)
            
            # Close modal
            cancel_btn = page.locator(".modal.show button:has-text('Cancel'), .modal.show .btn-close").first
            if cancel_btn.is_visible():
                cancel_btn.click()
                page.wait_for_timeout(1000)

        # -------------------------------------------------------------
        # MODULE 2: SHIFT & ROTATION
        # -------------------------------------------------------------
        print("\n--- Testing Module 2: SHIFT & ROTATION ---", flush=True)
        # 2a. Overview
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=overview", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "02_shifts_rotation_overview.png"))
        
        # 2b. Regular Shift Template
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "02_regular_shift_template_tab.png"))
        
        # Check action button on regular templates tab
        btns_reg = [x.strip() for x in page.locator("button").all_inner_texts() if x.strip()]
        print("Buttons on Regular Templates Tab:", btns_reg, flush=True)
        
        # Click primary action button
        act_btn = page.locator("button:has-text('Create Work Plan'), button:has-text('Create Template'), button:has-text('Add Template')").first
        if act_btn.is_visible():
            act_btn.click()
            page.wait_for_timeout(2000)
            page.screenshot(path=os.path.join(OUT_DIR, "02_regular_shift_template_modal.png"))
            cancel_btn = page.locator(".modal.show button:has-text('Cancel'), .modal.show .btn-close").first
            if cancel_btn.is_visible():
                cancel_btn.click()
                page.wait_for_timeout(1000)

        # 2c. Rotation Shift Template
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=rotation", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "02_rotation_shift_template_tab.png"))
        
        # 2d. Regular Work Plan
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=schedules&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "02_regular_work_plan_tab.png"))
        
        # 2e. Rotation Work Plan
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=schedules&tab=rotation", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "02_rotation_work_plan_tab.png"))

        # -------------------------------------------------------------
        # MODULE 3: SCHEDULER
        # -------------------------------------------------------------
        print("\n--- Testing Module 3: SCHEDULER ---", flush=True)
        # 3a. Sidebar Navigation Click Test
        print("Testing Left Sidebar click on Scheduler...", flush=True)
        sched_link = page.locator("[data-test-id='Dn_3_30'], a:has-text('Scheduler')").first
        if sched_link.is_visible():
            sched_link.click()
            page.wait_for_timeout(3000)
            print("Sidebar Scheduler clicked! Landed URL:", page.url, flush=True)
            page.screenshot(path=os.path.join(OUT_DIR, "03_scheduler_sidebar_click_destination.png"))
            
        # 3b. Overview
        page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=overview", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "03_scheduler_overview_tab.png"))
        
        # 3c. Schedule Shift Template
        page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=templates", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "03_scheduler_shift_templates_tab.png"))
        
        # 3d. Boards
        page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=boards", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "03_scheduler_boards_grid.png"))
        
        # Click Create Board
        create_board_btn = page.locator("button:has-text('Create Board'), button:has-text('Add Board'), button:has-text('New Board')").first
        if create_board_btn.is_visible():
            print("Clicking Create Board button...", flush=True)
            create_board_btn.click()
            page.wait_for_timeout(2000)
            page.screenshot(path=os.path.join(OUT_DIR, "03_create_board_modal.png"))
            cancel_btn = page.locator(".modal.show button:has-text('Cancel'), .modal.show .btn-close").first
            if cancel_btn.is_visible():
                cancel_btn.click()
                page.wait_for_timeout(1000)

        # 3e. Schedule Plan
        page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=schedules", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "03_scheduler_schedule_plan_tab.png"))

        # -------------------------------------------------------------
        # MODULE 4: POLICY & SETTINGS
        # -------------------------------------------------------------
        print("\n--- Testing Module 4: POLICY & SETTINGS ---", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "04_configuration_landing.png"))
        cards = [x.strip() for x in page.locator(".card, .tile, h4, h5").all_inner_texts() if x.strip()]
        print("Configuration landing items:", cards, flush=True)
        
        # Holiday Calendar
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/holidays", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "04_holidays_page.png"))
        
        # Click Add Holiday
        add_hol_btn = page.locator("button:has-text('Add Holiday'), button:has-text('Create Holiday')").first
        if add_hol_btn.is_visible():
            print("Clicking Add Holiday...", flush=True)
            add_hol_btn.click()
            page.wait_for_timeout(2000)
            page.screenshot(path=os.path.join(OUT_DIR, "04_add_holiday_modal.png"))
            
            # Check mandatory asterisks
            labels = page.locator(".modal.show label").all_inner_texts()
            print("Add Holiday Modal Labels:", [l.strip() for l in labels], flush=True)
            cancel_btn = page.locator(".modal.show button:has-text('Cancel'), .modal.show .btn-close").first
            if cancel_btn.is_visible():
                cancel_btn.click()
                page.wait_for_timeout(1000)

        # -------------------------------------------------------------
        # ARABIC LOCALIZATION AUDIT
        # -------------------------------------------------------------
        print("\n--- Testing Arabic Localization ---", flush=True)
        # Navigate to login with Arabic culture
        page.goto("https://sp.dev.zoolwork.com?culture=ar&ui-culture=ar", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(OUT_DIR, "05_arabic_dashboard.png"))
        html_dir = page.locator("html").get_attribute("dir")
        html_lang = page.locator("html").get_attribute("lang")
        print(f"Arabic HTML tag: dir='{html_dir}', lang='{html_lang}'", flush=True)
        
        # Shifts & Rotation in Arabic
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular&culture=ar&ui-culture=ar", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "05_arabic_shifts_regular.png"))
        
        # Scheduler in Arabic
        page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=boards&culture=ar&ui-culture=ar", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "05_arabic_scheduler_boards.png"))
        
        # Holidays in Arabic
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/holidays?culture=ar&ui-culture=ar", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "05_arabic_holidays.png"))

        browser.close()
        print("\n=== All Tests Completed Successfully! ===", flush=True)

if __name__ == "__main__":
    run_tests()
