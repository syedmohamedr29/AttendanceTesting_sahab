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
    
    # Click Configure Calendar
    page.goto("https://sp.dev.zoolwork.com/organization", wait_until="networkidle")
    page.wait_for_timeout(2000)
    page.locator("button:has-text('Configure Calendar')").first.click()
    page.wait_for_timeout(3000)
    
    # Click Add Shift
    page.locator("button:has-text('Add Shift')").first.click()
    page.wait_for_timeout(4000)
    
    print("URL 4 seconds after clicking Add Shift:", page.url)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/company_ws_clicked_wait4s.png", full_page=True)
    
    text = page.locator("main, .content, app-root").first.inner_text()
    print("Text snippet:\n", text[:1000].replace('\n', ' | '))
    
    browser.close()
