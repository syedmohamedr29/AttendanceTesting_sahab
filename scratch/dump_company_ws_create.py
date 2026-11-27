# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    
    # Login
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
    if page.locator("#AbpTenantSwitchLink").is_visible():
        page.locator("#AbpTenantSwitchLink").click()
        page.wait_for_timeout(1000)
        page.locator(".modal.show input").fill("Attendance")
        page.locator(".modal.show button[type='submit']").click()
        page.wait_for_timeout(2000)
        
    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    page.locator("#LoginInput_Password").fill("Admin@123")
    page.locator("button[type='submit']").click()
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(3000)
    
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule/create-work-schedule", wait_until="networkidle")
    page.wait_for_timeout(3000)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/company_ws_create_screen.png", full_page=True)
    open("d:/Code/Attendance Testing/scratch/company_ws_create.html", "w", encoding="utf-8").write(page.content())
    print("Dumped company_ws_create!")
    browser.close()
