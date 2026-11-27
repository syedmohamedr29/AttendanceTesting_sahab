# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import json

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
    
    # Direct navigate to templates/create
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    page.screenshot(path="d:/Code/Attendance Testing/scratch/templates_create_full.png", full_page=True)
    
    # Inspect all elements on this page
    # 1. Page title / headings
    headings = page.locator("h1, h2, h3, h4, h5, .page-title, .title").all_inner_texts()
    print("Headings:", [h.strip() for h in headings if h.strip()])
    
    # 2. All labels
    labels = page.locator("label").all_inner_texts()
    print("Labels:", [l.strip() for l in labels if l.strip()])
    
    # 3. Radio buttons / checkboxes / select buttons / tabs
    radios = page.locator("p-radiobutton, input[type='radio'], p-selectbutton, .p-selectbutton-item, p-checkbox, input[type='checkbox']").all()
    print("\nSelectables (radios/checkboxes/selectbuttons):", len(radios))
    for r in radios:
        print("Selectable:", r.evaluate("el => ({tagName: el.tagName, class: el.className, text: el.innerText})"))
        
    # 4. Buttons
    buttons = page.locator("button").all()
    print("\nButtons:", len(buttons))
    for b in buttons:
        if b.is_visible():
            print("Button:", b.inner_text().strip().replace('\n', ' '))
            
    # 5. Full text content of main container
    main = page.locator("main, .content, app-root").first
    print("\nMain text snippet (first 1500 chars):")
    print(main.inner_text()[:1500])
    
    browser.close()
