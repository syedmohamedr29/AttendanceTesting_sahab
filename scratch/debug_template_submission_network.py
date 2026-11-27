# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import json

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1200})
    
    # Track network and console
    network_logs = []
    console_logs = []
    
    page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))
    page.on("response", lambda res: network_logs.append({
        "url": res.url,
        "status": res.status,
        "method": res.request.method,
        "post_data": res.request.post_data[:300] if res.request.post_data else None
    }) if "/api/" in res.url or "shift" in res.url.lower() or "template" in res.url.lower() else None)
    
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
    
    network_logs.clear()
    console_logs.clear()
    
    # Fill Name & Code
    page.locator("input[placeholder*='General Shift']").first.fill("Fixed Shift 01")
    page.locator("input[placeholder*='الإسكان']").first.fill("وردية ثابتة 01")
    page.locator("input[placeholder*='GENSH01']").first.fill("FIXED01")
    page.wait_for_timeout(500)
    
    # Enable Monday
    page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(500)
    
    # Set Monday 09:00 AM to 05:00 PM
    start_inp = page.locator("[data-test-id='aStartTime1'] input").first
    start_inp.click()
    page.wait_for_timeout(300)
    nh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(9):
        nh.click()
        page.wait_for_timeout(50)
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(300)
    
    end_inp = page.locator("[data-test-id='aEndTime1'] input").first
    end_inp.click()
    page.wait_for_timeout(300)
    enh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(5):
        enh.click()
        page.wait_for_timeout(50)
    page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
    page.wait_for_timeout(200)
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(500)
    
    # Click Add Shift
    add_btn = page.locator("button:has-text('Add Shift')").first
    print("Add Shift enabled?", add_btn.is_enabled())
    add_btn.click()
    page.wait_for_timeout(4000)
    
    print("\n--- Network Responses During Click ---")
    for net in [n for n in network_logs if n]:
        print(f"[{net['method']}] {net['status']} -> {net['url']}")
        if net.get('post_data'):
            print(f"   Payload: {net['post_data']}")
            
    print("\n--- Console Logs During Click ---")
    for c in console_logs[-15:]:
        print(c)
        
    page.screenshot(path="d:/Code/Attendance Testing/scratch/fixed_submission_network_audit.png", full_page=True)
    browser.close()
