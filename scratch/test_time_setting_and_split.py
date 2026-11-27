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
    
    # Switch to Attendance 12
    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    print("--- 1. Testing Setting Time via Timepicker Buttons in Fixed Mode ---")
    page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(1000)
    
    # Open Start time picker
    start_inp = page.locator("[data-test-id='aStartTime1'] input").first
    start_inp.click()
    page.wait_for_timeout(500)
    
    # Click "Next Hour" 9 times (12 AM -> 9 AM)
    next_hr = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(9):
        next_hr.click()
        page.wait_for_timeout(100)
        
    # Close overlay by clicking outside (e.g. on Monday text)
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(500)
    print("Start time value after 9 clicks:", start_inp.input_value())
    
    # Open End time picker
    end_inp = page.locator("[data-test-id='aEndTime1'] input").first
    end_inp.click()
    page.wait_for_timeout(500)
    
    # Click "Next Hour" 5 times (12 -> 5) and click 'pm'
    end_next_hr = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(5):
        end_next_hr.click()
        page.wait_for_timeout(100)
        
    pm_btn = page.locator(".p-datepicker:visible button[aria-label='pm']").first
    pm_btn.click()
    page.wait_for_timeout(200)
    
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(500)
    print("End time value after setting 5 PM:", end_inp.input_value())
    
    dur = page.locator("[data-test-id='aDuration1']").first.inner_text().strip()
    print("Monday duration now:", dur)
    
    # Check Summary card on right
    summary = page.locator("text=Summary").first.locator("xpath=ancestor::div[contains(@class, 'card') or contains(@class, 'col')][1]").inner_text()
    print("Summary panel:\n", summary.replace('\n', ' | '))
    
    # Check if Add Shift is enabled now
    add_btn = page.locator("button:has-text('Add Shift')").first
    print("Add Shift enabled without Name/Code?", add_btn.is_enabled())
    
    # Fill Name and Code
    name_inp = page.locator("input[placeholder*='General Shift']").first
    name_inp.fill("Fixed General Shift")
    code_inp = page.locator("input[placeholder*='GENSH01']").first
    code_inp.fill("FIXED01")
    page.wait_for_timeout(500)
    
    print("Add Shift enabled with Name + Code + Monday time?", add_btn.is_enabled())
    
    # Check if location required
    if not add_btn.is_enabled():
        print("Checking Location dropdown...")
        loc_dd = page.locator("p-multiselect").first
        loc_dd.click()
        page.wait_for_timeout(500)
        # Select first option in multiselect
        first_opt = page.locator(".p-multiselect-panel .p-multiselect-item").first
        if first_opt.is_visible():
            print("Selecting location:", first_opt.inner_text())
            first_opt.click()
            page.locator("body").click()
            page.wait_for_timeout(500)
            print("Add Shift enabled after selecting location?", add_btn.is_enabled())
        else:
            print("No location options found in panel!")
            
    page.screenshot(path="d:/Code/Attendance Testing/scratch/fixed_shift_ready_to_create.png", full_page=True)
    
    print("\n--- 2. Checking Split Shift mode slots ---")
    # Click Split Shift button
    page.locator("button:has-text('Split Shift')").first.click()
    page.wait_for_timeout(1000)
    
    # Toggle Monday in Split Shift mode
    page.locator("[data-test-id='aSplitShiftTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(1000)
    
    # Check what appeared inside Monday Split
    split_mon = page.locator("[data-test-id='aDay1']").first
    print("Monday Split text:\n", split_mon.inner_text()[:600])
    page.screenshot(path="d:/Code/Attendance Testing/scratch/split_shift_monday_enabled.png", full_page=True)
    
    browser.close()
