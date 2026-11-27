# -*- coding: utf-8 -*-
import os
import sys
import time
from playwright.sync_api import sync_playwright

SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots\new_design"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

def audit():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1600, "height": 950})
        
        print("=== Step 1: Login ===", flush=True)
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
        print("Logged in successfully. URL:", page.url, flush=True)
        
        # 1. Audit Company WS
        print("=== Step 2: COMPANY WS -> Shift Template ===", flush=True)
        page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "01_company_ws_shift_template_en.png"))
        print("Company WS Title:", page.title(), flush=True)
        print("Company WS Header text:", [x.strip() for x in page.locator("h1, h2, h3, h4, h5, .card-title").all_inner_texts() if x.strip()])
        print("Company WS Buttons:", [x.strip() for x in page.locator("button").all_inner_texts() if x.strip()])
        
        # Also check under attendance portal for Company WS
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "01_attendance_company_wt_banner_en.png"))
        
        # 2. Audit SHIFT & ROTATION
        print("=== Step 3: SHIFT & ROTATION ===", flush=True)
        # 2a. Overview
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=overview", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "02_shift_rotation_overview_en.png"))
        
        # 2b. Regular & Rotation Shift Template
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "02_regular_shift_template_tab_en.png"))
        
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=rotation", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "02_rotation_shift_template_tab_en.png"))
        
        # 2c. Regular & Rotation Work Plan
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=schedules&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "02_regular_work_plan_tab_en.png"))
        
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=schedules&tab=rotation", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "02_rotation_work_plan_tab_en.png"))
        
        # 3. Audit SCHEDULER
        print("=== Step 4: SCHEDULER ===", flush=True)
        # 3a. Scheduler Overview
        page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=overview", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "03_scheduler_overview_en.png"))
        
        # 3b. Schedule Shift Template / Roster Templates
        page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=templates", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "03_scheduler_templates_en.png"))
        
        # 3c. Boards
        page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=boards", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "03_scheduler_boards_en.png"))
        
        # 3d. Schedule Plan / Roster Plans
        page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=schedules", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "03_scheduler_plans_en.png"))
        
        # 4. Audit POLICY & SETTINGS
        print("=== Step 5: POLICY & SETTINGS ===", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "04_policy_settings_landing_en.png"))
        
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/holidays", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "04_holidays_calendar_en.png"))
        
        # Check Arabic version for key screens
        print("=== Step 6: Arabic Localization Audit ===", flush=True)
        context_ar = browser.new_context(viewport={"width": 1600, "height": 950})
        context_ar.add_cookies([
            {"name": ".AspNetCore.Culture", "value": "c%3Dar%7Cuic%3Dar", "domain": ".dev.zoolwork.com", "path": "/"},
            {"name": "currentLanguage", "value": "ar", "domain": ".dev.zoolwork.com", "path": "/"},
            {"name": ".AspNetCore.Culture", "value": "c%3Dar%7Cuic%3Dar", "domain": "sp.dev.zoolwork.com", "path": "/"},
            {"name": "currentLanguage", "value": "ar", "domain": "sp.dev.zoolwork.com", "path": "/"}
        ])
        page_ar = context_ar.new_page()
        page_ar.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule", wait_until="networkidle")
        page_ar.wait_for_timeout(2000)
        page_ar.screenshot(path=os.path.join(SCREENSHOT_DIR, "01_company_ws_shift_template_ar.png"))
        
        page_ar.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
        page_ar.wait_for_timeout(2000)
        page_ar.screenshot(path=os.path.join(SCREENSHOT_DIR, "02_shifts_templates_regular_ar.png"))
        
        page_ar.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=boards", wait_until="networkidle")
        page_ar.wait_for_timeout(2000)
        page_ar.screenshot(path=os.path.join(SCREENSHOT_DIR, "03_scheduler_boards_ar.png"))
        
        page_ar.goto("https://sp.dev.zoolwork.com/attendance/Configuration", wait_until="networkidle")
        page_ar.wait_for_timeout(2000)
        page_ar.screenshot(path=os.path.join(SCREENSHOT_DIR, "04_configuration_ar.png"))
        
        browser.close()
        print("=== Audit Finished Successfully! ===", flush=True)

if __name__ == "__main__":
    audit()
