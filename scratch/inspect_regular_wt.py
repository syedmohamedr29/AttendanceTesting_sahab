# -*- coding: utf-8 -*-
import os
import sys
import time
from playwright.sync_api import sync_playwright

SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots"

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1600, "height": 950})
        
        print("Logging in to sp.dev.zoolwork.com...", flush=True)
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
        print("Logged in successfully. Current URL:", page.url, flush=True)
        
        # 1. Inspect Regular Work Template
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "regular_wt_tab_overview.png"))
        print("Saved regular_wt_tab_overview.png", flush=True)
        
        # Click Create / Add button if available
        add_btn = page.locator("button:has-text('Create'), button:has-text('Add'), button:has-text('New')")
        for i in range(add_btn.count()):
            btn_txt = add_btn.nth(i).inner_text().strip()
            print(f"Template Tab Button {i}: {btn_txt}", flush=True)
            
        create_btn = page.locator("button:has-text('Create Template'), button:has-text('Add Template'), button:has-text('New Template'), button:has-text('Create')").first
        if create_btn.is_visible():
            print("Clicking Create button:", create_btn.inner_text(), flush=True)
            create_btn.click()
            page.wait_for_timeout(2000)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "regular_wt_create_wizard.png"))
            print("Saved regular_wt_create_wizard.png", flush=True)
            
            # Close modal or cancel
            close_btn = page.locator(".modal.show button:has-text('Cancel'), .modal.show .btn-close, .modal.show button[aria-label='Close']").first
            if close_btn.is_visible():
                close_btn.click()
                page.wait_for_timeout(1000)
                
        # 2. Inspect Work Plans Tab
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=schedules", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "regular_work_plan_list.png"))
        print("Saved regular_work_plan_list.png", flush=True)
        
        add_plan_btn = page.locator("button:has-text('Create Work Plan'), button:has-text('Add Work Plan'), button:has-text('Create Plan'), button:has-text('Create')").first
        if add_plan_btn.is_visible():
            print("Clicking Create Work Plan button:", add_plan_btn.inner_text(), flush=True)
            add_plan_btn.click()
            page.wait_for_timeout(2000)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "regular_work_plan_create_modal.png"))
            print("Saved regular_work_plan_create_modal.png", flush=True)
            
        browser.close()
        print("Done!", flush=True)

if __name__ == "__main__":
    run()
