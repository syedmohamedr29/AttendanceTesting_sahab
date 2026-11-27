# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    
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
    
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    page.locator(".shift-type-card:has-text('Flexible')").first.click()
    page.wait_for_timeout(2000)
    
    switches = page.locator("p-inputswitch").all()
    switches[0].click()
    page.wait_for_timeout(1000)
    
    # Find the input in the first row
    # It has placeholder 'hours' and is inside the row
    row_inps = page.locator("input[placeholder='hours']").all()
    print(f"Found {len(row_inps)} inputs with placeholder 'hours'")
    
    for idx, r_inp in enumerate(row_inps):
        print(f"Testing row_inp {idx} with fill('6')...", flush=True)
        r_inp.click()
        r_inp.fill("6")
        r_inp.dispatch_event("input")
        r_inp.dispatch_event("change")
        r_inp.press("Tab")
        page.wait_for_timeout(1000)
        
        dur_els = page.locator("text=/\\d+h \\d+m/").all()
        print(f"After typing into inp {idx}, durations found:")
        for el in dur_els:
            print("  -", el.inner_text().strip())
        footer = page.locator("text=/Total Duration/").first.inner_text()
        print(f"Footer: {footer}")
        
    browser.close()
