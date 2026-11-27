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
    
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Locate row for Fixed Regular 09-17
    print("Clicking action menu for Fixed Regular 09-17...")
    row = page.locator("text=Fixed Regular 09-17").locator("xpath=ancestor::div[contains(@class, 'flex') and contains(@class, 'align-items-center') and contains(@class, 'justify-content-between') or contains(@class, 'border-round')]").first
    btn = row.locator("svg, button").last
    btn.click()
    page.wait_for_timeout(1000)
    
    # Click Edit menu item
    edit_item = page.locator(".p-menuitem:has-text('Edit'), a[role='menuitem']:has-text('Edit')").first
    print("Edit item text:", edit_item.inner_text().strip())
    edit_item.click()
    page.wait_for_timeout(4000)
    
    print("URL after clicking Edit:", page.url)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/fixed_edit_page_live.png", full_page=True)
    
    # Check pre-populated inputs
    inps = page.locator("input:visible").all()
    print("Inputs in Edit mode:", len(inps))
    for i, inp in enumerate(inps):
        info = inp.evaluate("el => ({placeholder: el.placeholder, val: el.value, disabled: el.disabled, class: el.className})")
        print(f" [{i}] {info}")
        
    # Check page text snippet
    txt = page.locator("main, .content, app-root").first.inner_text()
    print("Edit page text snippet:\n", txt[:1200].replace('\n', ' | '))
    
    browser.close()
