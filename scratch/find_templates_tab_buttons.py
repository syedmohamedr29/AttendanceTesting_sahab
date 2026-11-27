# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})
    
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
    
    # Find all tabs in the page
    tabs = page.locator("a[role='tab'], button[role='tab'], .p-tabview-nav-link, li[role='presentation']").all()
    print("Found tabs:", len(tabs))
    for i, t in enumerate(tabs):
        print(f"Tab {i}: text='{t.inner_text().strip()}', selected={t.get_attribute('aria-selected')}")
        
    # Click the Templates tab (usually tab 1: "Templates" / "قوالب")
    for t in tabs:
        if "template" in t.inner_text().lower():
            print("Clicking tab:", t.inner_text())
            t.click()
            page.wait_for_timeout(2000)
            break
            
    # Now check buttons on the active Templates tab!
    btns = page.locator("button").all()
    print("Buttons after clicking Templates tab:", len(btns))
    for i, b in enumerate(btns):
        txt = b.inner_text().strip().replace('\n', ' ')
        if txt and b.is_visible():
            print(f"Btn {i}: '{txt}'")
            
    # Also check if there's any subtab (Regular, Rotation)
    subtabs = page.locator(".p-tabview-nav li, ul.nav-tabs li, .subtabs *").all_inner_texts()
    print("Subtabs:", [s.strip() for s in subtabs if s.strip()])
    
    browser.close()
