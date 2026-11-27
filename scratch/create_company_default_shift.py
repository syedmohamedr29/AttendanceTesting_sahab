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
    }) if "worktemplate" in r.url or "schedule" in r.url else None)
    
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
    
    # 3. Navigate to Company WS Create
    page.goto("https://sp.dev.zoolwork.com/organization", wait_until="networkidle")
    page.wait_for_timeout(2000)
    page.locator("button:has-text('Configure Calendar')").first.click()
    page.wait_for_timeout(3000)
    page.locator("button:has-text('Add Shift')").first.click()
    page.wait_for_timeout(3000)
    
    print("On Company WS Create. Filling details...")
    page.locator("input[placeholder*='General Shift']").first.fill("Company Default Shift")
    code_inp = page.locator("input[placeholder*='GENSH01']").first
    code_inp.fill("CMPFX12")
    page.locator("input[placeholder*='General Shift']").first.click() # blur
    page.wait_for_timeout(1000)
    
    # Enable Sun, Mon, Tue, Wed, Thu
    # Let's inspect switches on this page
    switches = page.locator("[data-test-id*='Switch'] .p-inputswitch-slider, p-inputswitch .p-inputswitch-slider").all()
    print("Switches found on Company WS:", len(switches))
    
    # Toggle first 5 switches
    for idx in range(min(5, len(switches))):
        switches[idx].click()
        page.wait_for_timeout(300)
        
    # Check start and end time inputs
    start_inputs = page.locator("input[placeholder='Start']").all()
    end_inputs = page.locator("input[placeholder='End']").all()
    print(f"Time inputs: {len(start_inputs)} start, {len(end_inputs)} end")
    
    for i in range(min(5, len(start_inputs))):
        start_inputs[i].click()
        page.wait_for_timeout(150)
        nh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
        for _ in range(9): nh.click(); page.wait_for_timeout(20)
        page.locator("body").click()
        page.wait_for_timeout(150)
        
        end_inputs[i].click()
        page.wait_for_timeout(150)
        enh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
        for _ in range(5): enh.click(); page.wait_for_timeout(20)
        page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
        page.locator("body").click()
        page.wait_for_timeout(200)
        
    page.screenshot(path="d:/Code/Attendance Testing/scratch/company_ws_filled.png", full_page=True)
    
    # Submit Add Shift
    add_btn = page.locator("button:has-text('Add Shift')").first
    print("Is Add Shift enabled?", add_btn.is_enabled())
    requests.clear()
    add_btn.click()
    page.wait_for_timeout(4000)
    
    print("\nRequests fired during Company WS submission:")
    for r in requests:
        print(f"[{r['method']}] {r['url']}")
        if r['post_data']:
            print("Payload:", r['post_data'])
            
    print("Page URL after submission:", page.url)
    toasts = page.locator(".p-toast, .p-toast-message").all_inner_texts()
    print("Toasts:", [t.strip() for t in toasts if t.strip()])
    page.screenshot(path="d:/Code/Attendance Testing/scratch/company_ws_post_submission.png", full_page=True)
    
    browser.close()
