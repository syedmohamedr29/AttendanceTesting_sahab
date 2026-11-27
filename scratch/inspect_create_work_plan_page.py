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
    
    # Check what routes exist for creating templates:
    # 1. /attendance/ShiftsRotation/create-work-plan
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/create-work-plan", wait_until="networkidle")
    page.wait_for_timeout(3000)
    page.screenshot(path=r"D:\Code\Attendance Testing\UI Defects\screenshots\att12_template_testing\create_work_plan_full_page.png")
    print("create-work-plan page title:", page.locator("h1, h2, h3, h4, h5, .page-title, .title").all_inner_texts())
    labels = [x.strip() for x in page.locator("label").all_inner_texts() if x.strip()]
    print("create-work-plan labels:", labels[:15])
    
    # Check if there is a template create route
    # Let's inspect router or links in Angular
    links = [a.get_attribute("href") for a in page.locator("a[href*='template'], a[href*='shift']").all()]
    print("Links with template/shift:", links)
    
    browser.close()
