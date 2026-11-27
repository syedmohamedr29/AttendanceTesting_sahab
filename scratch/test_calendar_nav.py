# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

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
    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=25000)
    page.wait_for_timeout(3000)

    # Click My Company
    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(2000)
    
    # Click Calendar
    print("Clicking Calendar...", flush=True)
    page.locator("text='Calendar'").first.click()
    page.wait_for_timeout(3000)
    print("Calendar URL:", page.url, flush=True)
    
    # Look for Add Shift or Create
    add_btns = page.locator("button:has-text('Add Shift'), button:has-text('Create'), a:has-text('Add Shift')").all()
    print("Buttons found on Calendar page:", [b.inner_text().strip() for b in add_btns if b.is_visible()], flush=True)
    
    if len(add_btns) > 0:
        add_btns[0].click()
        page.wait_for_timeout(3000)
        print("URL after clicking Add Shift:", page.url, flush=True)
        
        # Check Flexible card
        flex = page.locator("text='Flexible'").first
        print("Flexible card visible:", flex.is_visible(), flush=True)
        if flex.is_visible():
            flex.click()
            page.wait_for_timeout(2000)
            page.screenshot(path="scratch/add_shift_flexible_ready.png")
            print("Flexible card clicked! Screenshot saved.", flush=True)

    browser.close()
