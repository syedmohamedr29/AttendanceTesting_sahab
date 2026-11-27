# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})
    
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
    
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Click Templates tab
    tabs = page.locator("a[role='tab'], button[role='tab'], .p-tabview-nav-link, li[role='presentation']").all()
    for t in tabs:
        if "template" in t.inner_text().lower():
            t.click()
            page.wait_for_timeout(2000)
            break
            
    print("Current URL before click:", page.url)
    add_btn = page.locator("button:has-text('Add Regular Shift')").first
    print("Add Regular Shift button HTML:", add_btn.evaluate("el => el.outerHTML"))
    
    # Click it and wait
    add_btn.click()
    page.wait_for_timeout(3000)
    print("Current URL after click:", page.url)
    
    # Check all visible elements, modals, sidebars, offcanvas, dialogs
    print("Visible drawers/modals/dialogs:")
    for sel in [".p-sidebar", ".p-dialog", ".modal", ".offcanvas", "app-create-shift", "app-shift-template", "app-add-shift", "form"]:
        matches = page.locator(sel).all()
        for i, m in enumerate(matches):
            if m.is_visible():
                print(f"Match {sel} [{i}]: visible=True, class='{m.get_attribute('class')}'")
                print("Text snippet:", m.inner_text()[:300].replace('\n', ' '))
                
    # Also inspect all inputs on page
    inputs = page.locator("input:visible, select:visible, p-dropdown:visible, textarea:visible").all()
    print("Total visible inputs after clicking:", len(inputs))
    for inp in inputs[:15]:
        print("Input:", inp.evaluate("el => ({tagName: el.tagName, id: el.id, name: el.name, placeholder: el.placeholder, class: el.className, text: el.innerText})"))
        
    page.screenshot(path="d:/Code/Attendance Testing/scratch/after_add_regular_shift_click.png", full_page=True)
    browser.close()
