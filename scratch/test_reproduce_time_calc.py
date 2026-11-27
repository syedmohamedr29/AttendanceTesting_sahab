# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1200})
    
    # Login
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
    
    # Navigate to create work schedule
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule/create-work-schedule", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Check default duration on row 1 (Monday)
    row1 = page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first
    if row1.is_visible():
        # Turn Monday ON if not on
        pass
        
    # Let's inspect the input elements for start time and end time
    start_inp = page.locator("input").filter(has_text="").nth(4) # Let's find inputs
    print("Page title:", page.title())
    
    # Save a screenshot to verify current screen
    page.screenshot(path="d:/Code/Attendance Testing/scratch/test_time_calc_screen.png")
    print("Screenshot saved")
    browser.close()
