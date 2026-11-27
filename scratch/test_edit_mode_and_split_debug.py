# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import json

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
    
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Click Templates tab
    tabs = page.locator("a[role='tab'], button[role='tab'], .p-tabview-nav-link, li[role='presentation']").all()
    for t in tabs:
        if "template" in t.inner_text().lower():
            t.click()
            page.wait_for_timeout(2000)
            break
            
    # Find all rows/items containing Fixed Regular 09-17
    print("--- 1. Testing Edit Mode for Fixed Regular 09-17 ---")
    fixed_row = page.locator("text=Fixed Regular 09-17").locator("xpath=ancestor::div[contains(@class, 'flex') or contains(@class, 'row') or contains(@class, 'card')][3]").first
    print("Fixed template row text:", fixed_row.inner_text().replace('\n', ' | '))
    
    # Find action button / ellipsis menu in fixed_row
    action_btn = fixed_row.locator("button, [icon*='ellipsis'], i.pi-ellipsis-v, .p-splitbutton-menubutton, svg").last
    print("Action button HTML:", action_btn.evaluate("el => el.outerHTML"))
    action_btn.click()
    page.wait_for_timeout(1000)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/fixed_action_menu_opened.png")
    
    # Check menu options
    menu_items = page.locator(".p-menuitem, .p-menu, [role='menuitem'], [class*='menu']").all()
    print("Menu items visible:", len(menu_items))
    for m in menu_items:
        txt = m.inner_text().strip().replace('\n', ' ')
        if txt and m.is_visible():
            print("  Menu option:", txt)
            
    # Click Edit option
    edit_opt = page.locator("text=Edit, text=تعديل").first
    if edit_opt.is_visible():
        print("Clicking Edit option...")
        edit_opt.click()
        page.wait_for_timeout(3000)
        print("URL in Edit mode:", page.url)
        page.screenshot(path="d:/Code/Attendance Testing/scratch/fixed_edit_prepopulated.png", full_page=True)
        
        # Verify pre-populated values
        name_val = page.locator("input[placeholder*='General Shift']").first.input_value()
        code_val = page.locator("input[placeholder*='GENSH01']").first.input_value()
        code_disabled = page.locator("input[placeholder*='GENSH01']").first.is_disabled()
        loc_val = page.locator("p-multiselect").first.inner_text().strip()
        print(f"Pre-populated: Name='{name_val}', Code='{code_val}', CodeDisabled={code_disabled}, Loc='{loc_val}'")
        
        # Check days pre-populated
        day_switches = page.locator("[data-test-id*='Switch'] input[type='checkbox']").all()
        print("Day switches checked status:")
        for i, s in enumerate(day_switches[:7]):
            print(f"  Day {i}: checked={s.is_checked()}")
            
    print("\n--- 2. Testing Edit Mode for Flexi 8H Template ---")
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    flex_row = page.locator("text=Flexi 8H Template").locator("xpath=ancestor::div[contains(@class, 'flex') or contains(@class, 'row') or contains(@class, 'card')][3]").first
    flex_action_btn = flex_row.locator("button, [icon*='ellipsis'], i.pi-ellipsis-v, svg").last
    flex_action_btn.click()
    page.wait_for_timeout(1000)
    
    edit_opt = page.locator("text=Edit, text=تعديل").first
    if edit_opt.is_visible():
        print("Clicking Edit option on Flexible...")
        edit_opt.click()
        page.wait_for_timeout(3000)
        print("URL in Flexible Edit mode:", page.url)
        page.screenshot(path="d:/Code/Attendance Testing/scratch/flexi_edit_prepopulated.png", full_page=True)
        
        # Verify pre-populated values
        name_val = page.locator("input[placeholder*='General Shift']").first.input_value()
        code_val = page.locator("input[placeholder*='GENSH01']").first.input_value()
        code_disabled = page.locator("input[placeholder*='GENSH01']").first.is_disabled()
        h_inp = page.locator("input[placeholder*='hour'], input[type='number'], p-inputnumber input").first
        h_val = h_inp.input_value() if h_inp.is_visible() else "N/A"
        print(f"Flexible Pre-populated: Name='{name_val}', Code='{code_val}', CodeDisabled={code_disabled}, Hours={h_val}")
        
    browser.close()
