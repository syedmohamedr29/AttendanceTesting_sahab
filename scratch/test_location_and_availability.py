# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1200})
    
    responses = []
    page.on("response", lambda r: responses.append({
        "url": r.url,
        "status": r.status,
        "body": r.text() if "availability" in r.url or "worktemplate" in r.url else ""
    }) if "availability" in r.url or "worktemplate" in r.url else None)
    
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
    
    # Fill Name & Code
    name_inp = page.locator("input[placeholder*='General Shift']").first
    name_inp.fill("Fixed Shift 01")
    code_inp = page.locator("input[placeholder*='GENSH01']").first
    code_inp.fill("FIXED01")
    
    # Check what happens on blur of code_inp
    name_inp.click() # blur code
    page.wait_for_timeout(1500)
    print("Responses after blurring code input:")
    for r in responses:
        print(f"[{r['status']}] {r['url']} -> body: {r['body']}")
    responses.clear()
    
    # Also select a Location from Locations dropdown!
    print("\n--- Selecting Location ---")
    loc_dd = page.locator("p-multiselect").first
    loc_dd.click()
    page.wait_for_timeout(500)
    options = page.locator(".p-multiselect-panel .p-multiselect-item").all()
    print("Location options count:", len(options))
    for o in options:
        print("  Location option:", o.inner_text().strip())
    if len(options) > 0:
        options[0].click()
        page.wait_for_timeout(300)
    page.locator("body").click() # close multiselect panel
    page.wait_for_timeout(500)
    
    # Enable Monday & set times
    page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(500)
    
    start_inp = page.locator("[data-test-id='aStartTime1'] input").first
    start_inp.click()
    page.wait_for_timeout(300)
    nh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(9):
        nh.click()
        page.wait_for_timeout(30)
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(300)
    
    end_inp = page.locator("[data-test-id='aEndTime1'] input").first
    end_inp.click()
    page.wait_for_timeout(300)
    enh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(5):
        enh.click()
        page.wait_for_timeout(30)
    page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
    page.wait_for_timeout(200)
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(500)
    
    print("\nClicking Add Shift after selecting location + setting time...")
    add_btn = page.locator("button:has-text('Add Shift')").first
    add_btn.click()
    page.wait_for_timeout(4000)
    
    print("\nResponses after clicking Add Shift:")
    for r in responses:
        print(f"[{r['status']}] {r['url']} -> body: {r['body']}")
        
    print("Final URL:", page.url)
    toasts = page.locator(".p-toast, .p-toast-message, .p-error, .text-danger").all_inner_texts()
    print("Toasts/errors:", [t.strip() for t in toasts if t.strip()])
    
    browser.close()
