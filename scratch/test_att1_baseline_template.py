# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import json

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1200})
    
    requests = []
    page.on("request", lambda r: requests.append({
        "url": r.url,
        "method": r.method,
        "post_data": r.post_data
    }) if "worktemplate" in r.url or "shift" in r.url.lower() else None)
    
    # Login (starts on Attendance 1 by default)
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
    
    # Navigate to templates/create on Attendance 1
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    print("--- Checking Locations dropdown on Attendance 1 ---")
    loc_dd = page.locator("p-multiselect").first
    loc_dd.click()
    page.wait_for_timeout(1000)
    options = page.locator(".p-multiselect-panel .p-multiselect-item").all()
    print("Locations on Attendance 1:", len(options))
    for o in options[:5]:
        print("  Option:", o.inner_text().strip())
        
    # Check parent <p-button> class before filling
    p_btn = page.locator("p-button:has-text('Add Shift')").first
    print("p-button class before filling:", p_btn.get_attribute("class"))
    
    # Fill Name & Code
    name_inp = page.locator("input[placeholder*='General Shift']").first
    name_inp.fill("Test Fixed Template")
    code_inp = page.locator("input[placeholder*='GENSH01']").first
    code_inp.fill("TSTFX01")
    name_inp.click() # blur
    page.wait_for_timeout(1000)
    
    print("p-button class after Name & Code:", p_btn.get_attribute("class"))
    
    # Toggle Monday
    page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(500)
    
    # Set Monday 09:00 AM to 05:00 PM
    start_inp = page.locator("[data-test-id='aStartTime1'] input").first
    start_inp.click()
    page.wait_for_timeout(200)
    nh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(9):
        nh.click()
        page.wait_for_timeout(20)
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(200)
    
    end_inp = page.locator("[data-test-id='aEndTime1'] input").first
    end_inp.click()
    page.wait_for_timeout(200)
    enh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(5):
        enh.click()
        page.wait_for_timeout(20)
    page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
    page.wait_for_timeout(200)
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(500)
    
    print("p-button class after Monday time set (without location):", p_btn.get_attribute("class"))
    
    # Now select a location on Attendance 1
    if len(options) > 0:
        loc_dd.click()
        page.wait_for_timeout(500)
        page.locator(".p-multiselect-panel .p-multiselect-item").first.click()
        page.locator("body").click()
        page.wait_for_timeout(500)
        print("p-button class after Location selected:", p_btn.get_attribute("class"))
        
    page.screenshot(path="d:/Code/Attendance Testing/scratch/att1_template_ready.png", full_page=True)
    
    # Click Add Shift
    requests.clear()
    add_btn = page.locator("button:has-text('Add Shift')").first
    print("Is Add Shift disabled?", add_btn.is_disabled())
    add_btn.click()
    page.wait_for_timeout(4000)
    
    print("\nRequests fired during submission on Attendance 1:")
    for req in requests:
        print(f"[{req['method']}] {req['url']}")
        if req['post_data']:
            print("Payload:", req['post_data'])
            
    print("Page URL after submission:", page.url)
    toasts = page.locator(".p-toast, .p-toast-message").all_inner_texts()
    print("Toasts:", [t.strip() for t in toasts if t.strip()])
    
    browser.close()
