# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1200})
    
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
    
    # 3. Go to /organization/company-schedule/work-schedule
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    page.screenshot(path="d:/Code/Attendance Testing/scratch/company_ws_att12.png", full_page=True)
    print("Page URL:", page.url)
    
    # Find all buttons
    btns = page.locator("button").all()
    print("Buttons found on company-schedule/work-schedule:")
    for b in btns:
        if b.is_visible():
            print(" -", b.inner_text().strip().replace('\n', ' '))
            
    # Click Add Shift / Create button
    add_shift_btn = page.locator("button:has-text('Add Shift'), button:has-text('Create')").first
    if add_shift_btn.is_visible():
        print(f"Clicking button: '{add_shift_btn.inner_text().strip()}'")
        add_shift_btn.click()
        page.wait_for_timeout(3000)
        print("URL after click:", page.url)
        page.screenshot(path="d:/Code/Attendance Testing/scratch/company_ws_after_click.png", full_page=True)
        
        # Check dialog or new page
        forms = page.locator("form, .p-dialog, [role='dialog'], app-create-work-schedule, lib-work-template-create").all()
        print("Forms/dialogs found:", len(forms))
        for f in forms:
            print("Form tag:", f.evaluate("el => el.tagName"), "text:", f.inner_text()[:200].replace('\n', ' '))
    else:
        print("No Add Shift button found!")
        
    browser.close()
