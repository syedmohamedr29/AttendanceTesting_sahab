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
    
    page.goto("https://sp.dev.zoolwork.com/organization", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    print("Clicking 'Configure Calendar'...")
    cal_btn = page.locator("button:has-text('Configure Calendar')").first
    cal_btn.click()
    page.wait_for_timeout(3000)
    
    print("URL after clicking Configure Calendar:", page.url)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/configure_calendar_page.png", full_page=True)
    
    # Look for "Add Shift" or "Create" or empty state text
    body_text = page.locator("main, .content, app-root").first.inner_text()
    print("Page text snippet:\n", body_text[:600].replace('\n', ' | '))
    
    # Look for "Add a shift for the company" or "Add Shift"
    add_shift_btn = page.locator("button:has-text('Add Shift'), button:has-text('Create')").all()
    print("Add shift / Create buttons:", len(add_shift_btn))
    for b in add_shift_btn:
        print("Btn:", b.inner_text().strip())
        
    if len(add_shift_btn) > 0:
        print("Clicking first Add Shift button...")
        add_shift_btn[0].click()
        page.wait_for_timeout(3000)
        print("URL after Add Shift click:", page.url)
        page.screenshot(path="d:/Code/Attendance Testing/scratch/company_add_shift_dialog.png", full_page=True)
        
        # Check what dialog or route opened!
        dialog = page.locator(".modal.show, p-dialog, [role='dialog'], form, lib-work-template-create").all()
        print("Dialogs/components:", len(dialog))
        for d in dialog:
            print("Tag:", d.evaluate("el => el.tagName"), "Text:", d.inner_text()[:300].replace('\n', ' '))
            
    browser.close()
