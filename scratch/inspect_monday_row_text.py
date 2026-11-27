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
    
    # Click Flexible card
    page.locator(".shift-type-card:has-text('Flexible')").first.click()
    page.wait_for_timeout(2000)
    
    # Toggle Monday
    switches = page.locator("p-inputswitch").all()
    switches[0].click()
    page.wait_for_timeout(1000)
    
    # Find all visible inputs
    inps = page.locator("input:visible").all()
    mon_inp = inps[6] # Monday input
    
    print("Testing typing 6 into Monday input...", flush=True)
    mon_inp.fill("6")
    page.wait_for_timeout(1000)
    
    # Print text in the row container
    row = page.locator(".work-schedule, .ws-form, .card, form").locator("div:has-text('Mon')").first
    print("Monday row text:", row.inner_text().replace('\n', ' | '), flush=True)
    
    # Find all elements matching duration
    dur_els = page.locator("text=/\\d+h \\d+m/").all()
    print(f"Found {len(dur_els)} duration elements:")
    for el in dur_els:
        print("  -", el.inner_text().strip())

    browser.close()
