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
    
    # Go to create-work-schedule
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule/create-work-schedule", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Let's inspect the first day row
    # In live UI, Monday is row 1
    # Check recurrence dropdown options
    # Check start time and end time inputs
    time_inputs = page.locator("input.p-inputtext")
    count = time_inputs.count()
    print("Total p-inputtext on page:", count)
    for i in range(min(count, 15)):
        val = time_inputs.nth(i).input_value()
        ph = time_inputs.nth(i).get_attribute("placeholder")
        print(f"Input {i}: val='{val}', placeholder='{ph}'")
        
    # Check duration elements
    durations = page.locator("text=/.*[0-9]+h [0-9]+m.*/").all_text_contents()
    print("Durations found:", durations)
    
    # Let's find total duration text
    footers = page.locator("text=/Total Duration.*/").all_text_contents()
    print("Footers found:", footers)
    
    browser.close()
