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
    if page.locator("text='Attendance 1'").is_visible():
        page.locator("text='Attendance 1'").first.click()
        page.wait_for_timeout(1000)
        page.locator("text='Attendance 12'").first.click()
        page.wait_for_timeout(3000)
        page.reload(wait_until="networkidle")
        page.wait_for_timeout(3000)
        
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule/create-work-schedule", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Click Flexible card
    flex_card = page.locator("text='Flexible'").first
    print("Clicking Flexible card...")
    flex_card.click()
    page.wait_for_timeout(2000)
    
    # Inspect inputs in flexible section
    inputs = page.locator("input").all()
    print(f"Total inputs on page: {len(inputs)}")
    for i, inp in enumerate(inputs):
        if inp.is_visible():
            val = inp.input_value()
            ph = inp.get_attribute("placeholder") or ""
            inp_type = inp.get_attribute("type") or ""
            print(f"Input {i}: type='{inp_type}', placeholder='{ph}', value='{val}'")
            
    # Inspect toggles
    toggles = page.locator("input[type='checkbox'], .form-check-input, .switch").all()
    print(f"Total toggles: {len(toggles)}")
    
    # Screenshot initial flexible view
    page.screenshot(path="scratch/initial_flexible_view.png", full_page=True)
    print("Screenshot saved to scratch/initial_flexible_view.png")
    
    browser.close()
