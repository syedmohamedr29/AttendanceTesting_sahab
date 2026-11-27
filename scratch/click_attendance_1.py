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
    
    # Locate Attendance 1
    att1 = page.locator("text='Attendance 1'").first
    print("Found Attendance 1:", att1.is_visible())
    att1.click()
    page.wait_for_timeout(1500)
    
    page.screenshot(path=r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\company_dropdown_click.png")
    
    # Check what items appeared
    menu_items = page.locator(".dropdown-menu, .popover, .menu-items, ul[role='menu'], div[role='menu'], .cdk-overlay-pane").all_inner_texts()
    print("Menu items visible:", menu_items)
    
    # Check for Attendance 12
    att12 = page.locator("text='Attendance 12'")
    print("Attendance 12 count:", att12.count())
    if att12.count() > 0:
        print("Clicking Attendance 12...")
        att12.first.click()
        page.wait_for_timeout(3000)
        page.screenshot(path=r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\switched_to_attendance_12.png")
        print("Switched! Current header text:", page.locator("text='Attendance 12'").count())
        
    browser.close()
