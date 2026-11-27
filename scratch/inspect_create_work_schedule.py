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
    
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule/create-work-schedule", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    page.screenshot(path="d:/Code/Attendance Testing/scratch/create_work_schedule_full.png", full_page=True)
    print("Page URL:", page.url)
    
    # Inspect text snippet
    text = page.locator("main, .content, app-root").first.inner_text()
    print("Page text snippet (first 1500 chars):\n", text[:1500])
    
    # Inspect buttons
    btns = page.locator("button").all()
    print("\nButtons found:")
    for b in btns:
        if b.is_visible():
            print(" -", b.inner_text().strip().replace('\n', ' '))
            
    # Inspect inputs
    inps = page.locator("input:visible").all()
    print("\nVisible inputs:")
    for i, inp in enumerate(inps):
        info = inp.evaluate("el => ({placeholder: el.placeholder, val: el.value, type: el.type, class: el.className})")
        print(f" [{i}] {info}")
        
    browser.close()
