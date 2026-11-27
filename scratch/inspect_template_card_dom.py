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
    
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Click Templates tab
    tabs = page.locator("a[role='tab'], button[role='tab'], .p-tabview-nav-link, li[role='presentation']").all()
    for t in tabs:
        if "template" in t.inner_text().lower():
            t.click()
            page.wait_for_timeout(2000)
            break
            
    # Find element containing 'Fixed Regular 09-17'
    fixed_el = page.locator("text='Fixed Regular 09-17'").first
    print("Fixed element found:", fixed_el.is_visible())
    
    # Get its immediate row container
    row = fixed_el.locator("xpath=..").locator("xpath=..")
    print("Row HTML:\n", row.evaluate("el => el.outerHTML"))
    
    # Find all buttons/clickable elements inside this row
    clickables = row.locator("button, a, i, svg, [role='button']").all()
    print("Clickables in row:", len(clickables))
    for c in clickables:
        print("Clickable:", c.evaluate("el => ({tag: el.tagName, class: el.className, html: el.outerHTML.slice(0, 100)})"))
        
    # Click the last clickable (usually the 3 dots menu)
    if len(clickables) > 0:
        clickables[-1].click()
        page.wait_for_timeout(1000)
        page.screenshot(path="d:/Code/Attendance Testing/scratch/menu_clicked.png")
        
        # Check all visible text overlays / menus
        overlays = page.locator(".p-menu:visible, .p-overlay:visible, [role='menu']:visible, .p-menuitem:visible").all()
        print("Visible overlay elements:", len(overlays))
        for o in overlays:
            print("Overlay text:", o.inner_text().replace('\n', ' '))
            
        # Click Edit
        edit_btn = page.locator("text='Edit'").first
        if edit_btn.is_visible():
            print("Clicking Edit...")
            edit_btn.click()
            page.wait_for_timeout(3000)
            print("URL after clicking Edit:", page.url)
            page.screenshot(path="d:/Code/Attendance Testing/scratch/fixed_edit_screen.png", full_page=True)
            
            # Read inputs on edit screen
            inps = page.locator("input:visible").all()
            for i, inp in enumerate(inps):
                info = inp.evaluate("el => ({placeholder: el.placeholder, val: el.value, disabled: el.disabled})")
                print(f"Edit Inp {i}: {info}")
                
            # Check duration and days
            summary = page.locator("text=Summary").first.locator("xpath=ancestor::div[contains(@class, 'card') or contains(@class, 'col')][1]").inner_text()
            print("Edit Screen Summary:\n", summary.replace('\n', ' | '))
            
    browser.close()
