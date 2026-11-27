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
            page.wait_for_timeout(3000)
            break
            
    # Inspect all text in main content
    main_text = page.locator("main, .content, app-root").first.inner_text()
    print("Templates Tab Main Text:\n", main_text[:2000])
    
    # Check tables, cards, rows
    tables = page.locator("p-table, table, tbody, tr").all()
    print("Tables/rows count:", len(tables))
    for r in page.locator("tr").all()[:8]:
        print("Row:", r.inner_text().strip().replace('\n', ' | '))
        
    page.screenshot(path="d:/Code/Attendance Testing/scratch/templates_tab_live.png", full_page=True)
    browser.close()
