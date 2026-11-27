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
    
    # 1. Check clicking "Add Shift" empty
    print("--- 1. Testing Empty Form Submission ---")
    page.locator("button:has-text('Add Shift')").first.click()
    page.wait_for_timeout(1000)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/empty_submission.png", full_page=True)
    
    # Find all error messages
    errors = page.locator(".text-danger, .error, .p-error, .invalid-feedback, [class*='error']").all_inner_texts()
    print("Error texts found:", [e.strip() for e in errors if e.strip()])
    
    # 2. Toggle Sunday switch
    print("\n--- 2. Toggling Sunday Switch ---")
    sun_slider = page.locator("[data-test-id='aTableSwitch0'] .p-inputswitch-slider, [data-test-id='aTableSwitch0']").first
    sun_slider.click()
    page.wait_for_timeout(1500)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/sunday_toggled_on.png")
    
    # Print what appeared inside Sunday row/card
    sun_row = page.locator("[data-test-id='aTableSwitch0']").locator("xpath=ancestor::tr | ancestor::div[contains(@class, 'row') or contains(@class, 'flex')][2]").first
    print("Sunday row text after toggle:\n", sun_row.inner_text())
    
    # Check visible inputs on the page now
    inputs = page.locator("input:visible").all()
    print("Total visible inputs now:", len(inputs))
    for i, inp in enumerate(inputs):
        info = inp.evaluate("""el => ({
            placeholder: el.placeholder || '',
            value: el.value || '',
            type: el.type || '',
            id: el.id || '',
            name: el.name || '',
            className: el.className
        })""")
        print(f"[{i}] {info}")
        
    browser.close()
