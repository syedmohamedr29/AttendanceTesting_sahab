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
    
    print("=================== TEST 1: NEGATIVE VALIDATION (EMPTY NAME/CODE BUT SCHEDULE SET) ===================")
    # Enable Monday and set 09:00 AM to 05:00 PM
    page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(500)
    
    start_inp = page.locator("[data-test-id='aStartTime1'] input").first
    start_inp.click()
    page.wait_for_timeout(300)
    next_hr = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(9):
        next_hr.click()
        page.wait_for_timeout(50)
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(300)
    
    end_inp = page.locator("[data-test-id='aEndTime1'] input").first
    end_inp.click()
    page.wait_for_timeout(300)
    end_next_hr = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
    for _ in range(5):
        end_next_hr.click()
        page.wait_for_timeout(50)
    page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
    page.wait_for_timeout(200)
    page.locator("[data-test-id='aTableDayText1']").first.click()
    page.wait_for_timeout(500)
    
    # Click Add Shift with empty Name & Code
    add_btn = page.locator("button:has-text('Add Shift')").first
    print("Clicking Add Shift with empty Name and Code...")
    add_btn.click()
    page.wait_for_timeout(2000)
    
    # Check for toasts, alerts, or inline error highlights
    toasts = page.locator(".p-toast, .p-toast-message, .alert, .p-message, .p-error, .invalid-feedback").all_inner_texts()
    print("Toasts/Errors after clicking Add Shift:", [t.strip() for t in toasts if t.strip()])
    page.screenshot(path="d:/Code/Attendance Testing/scratch/empty_name_code_submission.png", full_page=True)
    
    print("\n=================== TEST 2: POSITIVE CREATION - FIXED SHIFT TEMPLATE ===================")
    # Fill Name & Code
    name_inp = page.locator("input[placeholder*='General Shift']").first
    name_inp.fill("Fixed Std 09-17")
    ar_name_inp = page.locator("input[placeholder*='الإسكان']").first
    ar_name_inp.fill("وردية ثابتة 9-17")
    code_inp = page.locator("input[placeholder*='GENSH01']").first
    code_inp.fill("FIX0001")
    page.wait_for_timeout(500)
    
    # Also enable Tuesday, Wednesday, Thursday
    for day_idx in [2, 3, 4]:
        page.locator(f"[data-test-id='aTableSwitch{day_idx}'] .p-inputswitch-slider").first.click()
        page.wait_for_timeout(300)
        # Set start
        s_inp = page.locator(f"[data-test-id='aStartTime{day_idx}'] input").first
        s_inp.click()
        page.wait_for_timeout(200)
        nh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
        for _ in range(9):
            nh.click()
            page.wait_for_timeout(30)
        page.locator(f"[data-test-id='aTableDayText{day_idx}']").first.click()
        page.wait_for_timeout(200)
        # Set end
        e_inp = page.locator(f"[data-test-id='aEndTime{day_idx}'] input").first
        e_inp.click()
        page.wait_for_timeout(200)
        enh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
        for _ in range(5):
            enh.click()
            page.wait_for_timeout(30)
        page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
        page.wait_for_timeout(200)
        page.locator(f"[data-test-id='aTableDayText{day_idx}']").first.click()
        page.wait_for_timeout(300)
        
    page.screenshot(path="d:/Code/Attendance Testing/scratch/fixed_template_filled.png", full_page=True)
    
    # Submit Add Shift
    print("Submitting Fixed Shift template...")
    add_btn.click()
    page.wait_for_timeout(4000)
    
    print("URL after submission:", page.url)
    toasts_after = page.locator(".p-toast, .p-toast-message").all_inner_texts()
    print("Toasts after submission:", [t.strip() for t in toasts_after if t.strip()])
    page.screenshot(path="d:/Code/Attendance Testing/scratch/after_fixed_submission.png", full_page=True)
    
    # If not redirected, check if there was an error
    if "/templates/create" in page.url:
        print("Still on create page! Checking any error banners...")
        errs = page.locator(".text-danger, .p-error, .p-toast, .p-inline-message").all_inner_texts()
        print("Errors visible:", [e.strip() for e in errs if e.strip()])
    else:
        print("Successfully navigated away from create page! Checking templates list...")
        cards = page.locator(".p-card, tr, .template-card, [class*='card']").all_inner_texts()
        print("Templates on list:", len(cards))
        for c in cards[:5]:
            print("Card snippet:", c.strip().replace('\n', ' ')[:100])
            
    browser.close()
