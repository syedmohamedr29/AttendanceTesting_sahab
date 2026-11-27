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
    
    print("--- 1. Testing Inline Validation on Name & Code Inputs ---")
    name_input = page.locator("input[placeholder*='General Shift']").first
    ar_name_input = page.locator("input[placeholder*='الإسكان']").first
    code_input = page.locator("input[placeholder*='GENSH01']").first
    
    # Focus and blur name_input to trigger required validation
    name_input.click()
    name_input.fill("")
    code_input.click() # blur name
    page.wait_for_timeout(500)
    
    # Check invalid class on name_input
    print("Name input classes:", name_input.get_attribute("class"))
    
    # Test Code input with invalid length (e.g. "ABC" - only 3 chars)
    code_input.fill("ABC")
    name_input.click() # blur code
    page.wait_for_timeout(500)
    print("Code input ('ABC') classes:", code_input.get_attribute("class"))
    page.screenshot(path="d:/Code/Attendance Testing/scratch/invalid_code_length.png")
    
    # Check any error text in DOM
    errors = page.locator(".p-error, .text-danger, small, .invalid-feedback").all_inner_texts()
    print("Errors after blur:", [e.strip() for e in errors if e.strip()])
    
    # Test Code input with 7 chars (e.g. "FIXED01")
    code_input.fill("FIXED01")
    name_input.click()
    page.wait_for_timeout(500)
    print("Code input ('FIXED01') classes:", code_input.get_attribute("class"))
    
    print("\n--- 2. Toggling Weekday Switches ---")
    # Sun is index 0, Mon is 1, Tue is 2, Wed is 3, Thu is 4, Fri is 5, Sat is 6
    for day_idx in range(7):
        switch = page.locator(f"[data-test-id='aTableSwitch{day_idx}'] .p-inputswitch-slider").first
        if switch.is_visible():
            print(f"Switch {day_idx} is visible")
            
    # Toggle Monday (index 1)
    page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(1000)
    
    page.screenshot(path="d:/Code/Attendance Testing/scratch/monday_toggled.png", full_page=True)
    
    # Inspect what DOM changed around Monday
    mon_cell = page.locator("[data-test-id='aTableSwitch1']").locator("xpath=ancestor::tr | ancestor::div[contains(@class, 'table') or contains(@class, 'grid') or contains(@class, 'row')]").first
    print("Monday row text:\n", mon_cell.inner_text()[:600])
    
    # Check button state
    add_btn = page.locator("button:has-text('Add Shift')").first
    print("Add Shift enabled after toggling Monday?", add_btn.is_enabled())
    
    # Fill Name
    name_input.fill("Test Fixed Shift")
    page.wait_for_timeout(500)
    print("Add Shift enabled after filling Name?", add_btn.is_enabled())
    
    # Check if location required
    loc_dropdown = page.locator("p-multiselect").first
    print("Location multiselect text:", loc_dropdown.inner_text())
    
    browser.close()
