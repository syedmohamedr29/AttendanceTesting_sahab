# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

print("Starting Login Flow...", flush=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1200})
    
    # 1. Login
    print("Opening sp.dev.zoolwork.com ...", flush=True)
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
    print("URL after initial goto:", page.url, flush=True)
    
    if page.locator("#AbpTenantSwitchLink").is_visible():
        print("Tenant switch link visible, switching to Attendance...", flush=True)
        page.locator("#AbpTenantSwitchLink").click()
        page.wait_for_timeout(1000)
        page.locator(".modal.show input").first.fill("Attendance")
        page.locator(".modal.show button[type='submit']").first.click()
        page.wait_for_timeout(2000)
        
    print("Filling credentials...", flush=True)
    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    page.locator("#LoginInput_Password").fill("Admin@123")
    print("Submitting login...", flush=True)
    page.locator("button[type='submit']").click()
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(4000)
    print("URL after login:", page.url, flush=True)
    
    # Now go to create work schedule
    print("Navigating to create-work-schedule...", flush=True)
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule/create-work-schedule", wait_until="networkidle")
    page.wait_for_timeout(3000)
    print("URL after navigation:", page.url, flush=True)
    
    # Look for Flexible card
    flex_btn = page.locator("text='Flexible'").first
    print("Is Flexible card visible?", flex_btn.is_visible(), flush=True)
    if flex_btn.is_visible():
        print("Clicking Flexible card...", flush=True)
        flex_btn.click()
        page.wait_for_timeout(2000)
        page.screenshot(path="scratch/flexible_card_clicked.png")
        print("Screenshot saved to scratch/flexible_card_clicked.png", flush=True)
        
    browser.close()
print("Done.", flush=True)
