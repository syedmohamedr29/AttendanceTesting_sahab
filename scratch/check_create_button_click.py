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
    
    # Go to templates tab
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    btn = page.locator("button:has-text('Create Work Plan')").first
    print("Button HTML:", btn.evaluate("e => e.outerHTML"))
    
    # Listen to navigation or popup
    url_before = page.url
    btn.click()
    page.wait_for_timeout(3000)
    url_after = page.url
    print("URL before click:", url_before)
    print("URL after click:", url_after)
    
    # Check if a drawer, offcanvas, or new elements appeared
    print("Page dialogs/modals/drawers:")
    for sel in ['.modal', '.offcanvas', '.drawer', '.ant-modal', '.dx-popup', 'app-create', 'app-work-plan', 'form']:
        count = page.locator(sel).count()
        if count > 0:
            print(f"Selector {sel}: {count} elements found, visible: {page.locator(sel).first.is_visible()}")
            
    browser.close()
