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
    
    print("=================== 1. FIXED SHIFT INSPECTION ===================")
    # Check if there is any Break section or button on the page
    breaks = page.locator("text=Break, text=break, text=Rest, text=Interval").all()
    print("Break elements found in Fixed mode:", len(breaks))
    for b in breaks:
        print("Break el:", b.evaluate("el => ({text: el.innerText, tag: el.tagName, class: el.className})"))
        
    # Toggle Monday
    page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(500)
    
    # Set Monday Start to 09:00 AM and End to 05:00 PM
    start_inp = page.locator("[data-test-id='aStartTime1'] input").first
    end_inp = page.locator("[data-test-id='aEndTime1'] input").first
    
    start_inp.fill("09:00 AM")
    start_inp.press("Enter")
    page.wait_for_timeout(500)
    
    end_inp.fill("05:00 PM")
    end_inp.press("Enter")
    page.wait_for_timeout(500)
    
    dur = page.locator("[data-test-id='aDuration1']").first.inner_text().strip()
    print("Monday duration after setting 09:00 AM to 05:00 PM:", dur)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/fixed_mon_time_set.png")
    
    print("\n=================== 2. SPLIT SHIFT INSPECTION ===================")
    page.locator("button:has-text('Split Shift')").first.click()
    page.wait_for_timeout(1000)
    
    # Check Monday row in Split Shift mode
    page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(1000)
    
    mon_split = page.locator("[data-test-id='aDay1']").first
    print("Monday row text in Split Shift mode:\n", mon_split.inner_text())
    
    # Check all test-ids inside Monday Split
    test_ids = mon_split.locator("[data-test-id]").all()
    print("Test-ids in Monday Split:")
    for tid in test_ids:
        print("  -", tid.get_attribute("data-test-id"), ":", tid.inner_text().strip().replace('\n', ' ')[:60])
        
    page.screenshot(path="d:/Code/Attendance Testing/scratch/split_shift_mode.png", full_page=True)
    
    print("\n=================== 3. FLEXIBLE SHIFT INSPECTION ===================")
    page.locator("button:has-text('Flexible')").first.click()
    page.wait_for_timeout(1000)
    
    # Check Flexible mode options
    flex_radios = page.locator("p-radiobutton, input[type='radio'], .p-radiobutton").all()
    print("Flexible radios:", len(flex_radios))
    for r in flex_radios:
        print("Radio:", r.evaluate("el => ({text: el.parentElement.innerText.trim(), checked: el.querySelector('input')?.checked})"))
        
    # Check Hours input
    hours_inps = page.locator("input[placeholder*='hour'], input[type='number'], p-inputnumber input").all()
    print("Hours inputs found:", len(hours_inps))
    for h in hours_inps:
        print("Hour inp:", h.evaluate("el => ({placeholder: el.placeholder, val: el.value, class: el.className})"))
        
    page.screenshot(path="d:/Code/Attendance Testing/scratch/flexible_shift_mode.png", full_page=True)
    
    browser.close()
