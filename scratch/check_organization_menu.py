# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    # Login
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
    tenant_link = page.locator("#AbpTenantSwitchLink")
    if tenant_link.is_visible():
        tenant_link.click()
        page.wait_for_timeout(1000)
        page.locator(".modal.show input, #AbpTenantSwitchModal input").first.fill("Attendance")
        page.locator(".modal.show button[type='submit'], .modal.show button:has-text('Save')").first.click()
        page.wait_for_timeout(2000)

    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    page.locator("#LoginInput_Password").fill("Admin@123")
    page.locator("button[type='submit']:has-text('Login')").click()

    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=25000)
    page.wait_for_timeout(4000)

    # 1. Check My Company
    print("\n--- Inspecting My Company ---", flush=True)
    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(3000)
    print("My Company URL:", page.url, flush=True)
    print("My Company Text:")
    print(page.locator("body").inner_text()[:600], flush=True)

    # 2. Check Entities
    print("\n--- Inspecting Entities ---", flush=True)
    page.locator("text='Entities'").first.click()
    page.wait_for_timeout(3000)
    print("Entities URL:", page.url, flush=True)
    print("Entities Text:")
    print(page.locator("body").inner_text()[:600], flush=True)

    browser.close()
