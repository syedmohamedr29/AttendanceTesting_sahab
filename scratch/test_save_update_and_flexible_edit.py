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
    
    # Go to edit screen for Fixed template
    print("--- 1. Testing Modification & Save on Fixed Template ---")
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/edit/d76260f4-cf3d-4b3d-b2a0-991487dd5fbe", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    name_inp = page.locator("input[placeholder*='General Shift']").first
    name_inp.fill("Fixed Regular 09-17 Updated")
    page.wait_for_timeout(500)
    
    # Look for save/update button
    save_btns = page.locator("button:has-text('Update'), button:has-text('Save'), button:has-text('Add Shift')").all()
    print("Action buttons on Edit page:")
    for b in save_btns:
        print("  Button:", b.inner_text().strip(), "enabled:", b.is_enabled())
        
    if len(save_btns) > 0:
        print(f"Clicking '{save_btns[0].inner_text().strip()}' button...")
        save_btns[0].click()
        page.wait_for_timeout(4000)
        print("URL after Save:", page.url)
        page.screenshot(path="d:/Code/Attendance Testing/scratch/fixed_after_update_save.png", full_page=True)
        toasts = page.locator(".p-toast, .p-toast-message").all_inner_texts()
        print("Toasts after update:", [t.strip() for t in toasts if t.strip()])
        
    # --- 2. Testing Edit Mode for Flexible Template ---
    print("\n--- 2. Inspecting Flexible Template Edit Mode ---")
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Click Templates tab
    for t in page.locator("a[role='tab'], button[role='tab'], .p-tabview-nav-link").all():
        if "template" in t.inner_text().lower():
            t.click()
            page.wait_for_timeout(2000)
            break
            
    flex_row = page.locator("text='Flexi 8H Template'").locator("xpath=ancestor::div[contains(@class, 'template-row')]").first
    print("Flexible row text:", flex_row.inner_text().replace('\n', ' | '))
    
    # Click menu button
    flex_menu_btn = flex_row.locator("button, [data-test-id='EtIcon']").last
    flex_menu_btn.click()
    page.wait_for_timeout(1000)
    
    edit_opt = page.locator(".p-menuitem:has-text('Edit'), a:has-text('Edit')").first
    edit_opt.click()
    page.wait_for_timeout(3000)
    
    print("Flexible Edit URL:", page.url)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/flexi_edit_prepopulated_live.png", full_page=True)
    
    # Read all inputs on Flexible edit screen
    inps = page.locator("input:visible").all()
    for i, inp in enumerate(inps):
        info = inp.evaluate("el => ({placeholder: el.placeholder, val: el.value, disabled: el.disabled})")
        print(f"Flexible Edit Inp {i}: {info}")
        
    browser.close()
