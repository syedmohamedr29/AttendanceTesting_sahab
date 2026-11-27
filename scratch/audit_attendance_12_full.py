# -*- coding: utf-8 -*-
import os
import json
from playwright.sync_api import sync_playwright

OUT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12"
os.makedirs(OUT_DIR, exist_ok=True)

def audit():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1600, "height": 950})
        
        print("Logging in...", flush=True)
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
        
        # Switch to Attendance 12
        print("Switching to Attendance 12...", flush=True)
        page.locator("text='Attendance 1'").first.click()
        page.wait_for_timeout(1000)
        page.locator("text='Attendance 12'").first.click()
        page.wait_for_timeout(3000)
        
        # Reload to recover from switch crash
        page.reload(wait_until="networkidle")
        page.wait_for_timeout(3000)
        print("Attendance 12 active:", page.locator("text='Attendance 12'").count() > 0, flush=True)
        page.screenshot(path=os.path.join(OUT_DIR, "att12_00_dashboard.png"))
        
        # 1. Module 1: COMPANY WS -> Shift Template
        print("\n--- Auditing Attendance 12: COMPANY WS ---", flush=True)
        page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "att12_01_company_ws.png"))
        
        # 2. Module 2: SHIFT & ROTATION
        print("\n--- Auditing Attendance 12: SHIFT & ROTATION ---", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=overview", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "att12_02_shifts_overview.png"))
        
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "att12_02_regular_templates.png"))
        
        # Click action button
        btn = page.locator("button:has-text('Create Work Plan'), button:has-text('Create Template'), button:has-text('Add Shift')").first
        if btn.is_visible():
            btn.click()
            page.wait_for_timeout(2000)
            page.screenshot(path=os.path.join(OUT_DIR, "att12_02_regular_templates_modal.png"))
            cancel = page.locator(".modal.show button:has-text('Cancel'), .modal.show .btn-close").first
            if cancel.is_visible():
                cancel.click()
                page.wait_for_timeout(1000)
                
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=schedules&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "att12_02_regular_work_plans.png"))
        
        # 3. Module 3: SCHEDULER
        print("\n--- Auditing Attendance 12: SCHEDULER ---", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=overview", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "att12_03_scheduler_overview.png"))
        
        page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=boards", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "att12_03_scheduler_boards.png"))
        
        # 4. Module 4: POLICY & SETTINGS
        print("\n--- Auditing Attendance 12: POLICY & SETTINGS ---", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/holidays", wait_until="networkidle")
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(OUT_DIR, "att12_04_holidays.png"))
        
        # Click Add Holiday
        add_hol = page.locator("button:has-text('Add Holiday'), button:has-text('Create')").first
        if add_hol.is_visible():
            add_hol.click()
            page.wait_for_timeout(2000)
            page.screenshot(path=os.path.join(OUT_DIR, "att12_04_add_holiday_modal.png"))
            cancel = page.locator(".modal.show button:has-text('Cancel'), .modal.show .btn-close").first
            if cancel.is_visible():
                cancel.click()
                page.wait_for_timeout(1000)
                
        print("Attendance 12 full audit completed successfully!", flush=True)
        browser.close()

if __name__ == "__main__":
    audit()
