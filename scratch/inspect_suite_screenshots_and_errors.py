# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import json

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1200})
    
    responses = []
    page.on("response", lambda r: responses.append({
        "url": r.url,
        "status": r.status,
        "method": r.request.method,
        "body": r.text()[:400] if "/api/" in r.url else ""
    }) if "/api/" in r.url else None)
    
    # 1. Login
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
    
    # 2. Switch to Attendance 12
    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    print("\n--- 1. Testing Fixed Shift Submission on Attendance 12 with full request tracing ---")
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    page.locator("input[placeholder*='General Shift']").first.fill("Fixed Std 09-17")
    code_inp = page.locator("input[placeholder*='GENSH01']").first
    code_inp.fill("FIXED12")
    page.locator("input[placeholder*='General Shift']").first.click() # blur
    page.wait_for_timeout(1000)
    
    # Select location Attendance 12 HQ
    loc_dd = page.locator("p-multiselect").first
    loc_dd.click()
    page.wait_for_timeout(500)
    opt = page.locator(".p-multiselect-panel .p-multiselect-item").first
    if opt.is_visible():
        print("Selecting location:", opt.inner_text().strip())
        opt.click()
        page.wait_for_timeout(300)
    page.locator("body").click()
    page.wait_for_timeout(500)
    
    # Set Monday 09:00 AM to 05:00 PM
    page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(300)
    s_inp = page.locator("[data-test-id='aStartTime1'] input").first
    s_inp.click()
    page.wait_for_timeout(200)
    nh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(9): nh.click(); page.wait_for_timeout(20)
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(200)
    
    e_inp = page.locator("[data-test-id='aEndTime1'] input").first
    e_inp.click()
    page.wait_for_timeout(200)
    enh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(5): enh.click(); page.wait_for_timeout(20)
    page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(500)
    
    add_btn = page.locator("button:has-text('Add Shift')").first
    print("Add shift disabled?", add_btn.is_disabled())
    responses.clear()
    add_btn.click()
    page.wait_for_timeout(4000)
    
    print("Responses during click on Attendance 12:")
    for r in responses:
        if "worktemplate" in r['url'] or "short-code" in r['url']:
            print(f"[{r['method']}] {r['status']} -> {r['url']}")
            print("  Body:", r['body'])
            
    print("Page URL now:", page.url)
    
    # 2. Check why Split Shift button was disabled
    print("\n--- 2. Inspecting Split Shift Form Controls ---")
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    page.locator("button:has-text('Split Shift')").first.click()
    page.wait_for_timeout(1000)
    
    # Check what fields are marked invalid or required
    page.locator("[data-test-id='aSplitShiftTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(1000)
    
    # Inspect inputs inside Split Monday
    split_inputs = page.locator("[data-test-id='aDay1'] input").all()
    print("Total inputs inside Split Monday:", len(split_inputs))
    for i, inp in enumerate(split_inputs):
        info = inp.evaluate("el => ({placeholder: el.placeholder, val: el.value, cls: el.className, disabled: el.disabled})")
        print(f"  Split Inp {i}: {info}")
        
    page.screenshot(path="d:/Code/Attendance Testing/scratch/split_shift_debug.png", full_page=True)
    browser.close()
