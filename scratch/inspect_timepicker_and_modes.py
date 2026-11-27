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
    
    # Check Timepicker interaction in Fixed mode
    print("--- 1. Testing Timepicker interaction in Fixed mode ---")
    page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(1000)
    
    # Click start time input to open picker
    start_inp = page.locator("[data-test-id='aStartTime1'] input").first
    start_inp.click()
    page.wait_for_timeout(1000)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/timepicker_opened.png")
    
    # Check overlay / picker elements
    pickers = page.locator(".p-datepicker, .p-timepicker, .p-overlay, [class*='timepicker']").all()
    print("Pickers visible:", len(pickers))
    for pk in pickers:
        print("Picker:", pk.evaluate("el => ({class: el.className, text: el.innerText.replace(/\\n/g, ' ')})"))
        
    # Check what buttons / controls exist inside the timepicker
    tp_btns = page.locator(".p-datepicker button, .p-timepicker button, .p-link").all()
    print("Timepicker buttons:", len(tp_btns))
    for b in tp_btns:
        print("TP Btn:", b.evaluate("el => ({class: el.className, text: el.innerText, aria: el.getAttribute('aria-label')})"))
        
    # Now check Split Shift DOM
    print("\n--- 2. Checking Split Shift DOM ---")
    page.locator("button:has-text('Split Shift')").first.click()
    page.wait_for_timeout(2000)
    
    # Check what switches exist now
    switches = page.locator("[data-test-id*='Switch'], p-inputswitch").all()
    print("Switches in Split Shift mode:", len(switches))
    for s in switches:
        print("Switch:", s.get_attribute("data-test-id"), s.evaluate("el => el.parentElement.innerText.replace(/\\n/g, ' ')"))
        
    page.screenshot(path="d:/Code/Attendance Testing/scratch/split_mode_inspected.png", full_page=True)
    
    browser.close()
