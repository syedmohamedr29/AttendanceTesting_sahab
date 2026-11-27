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

    # Inspect Shifts & Rotation -> Templates Tab
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=overview", wait_until="networkidle")
    page.wait_for_timeout(2000)
    page.locator("text='Templates'").first.click()
    page.wait_for_timeout(2000)

    # Print all text under main content area
    content = page.locator(".layout-content, main, .content-wrapper, .router-outlet, div[class*='layout']").all_inner_texts()
    print("=== Templates Tab Main Content ===")
    for c in content:
        print(c[:400])

    # Check for all buttons
    all_btns = page.locator("button, a[role='button']").all()
    print(f"\nAll buttons count: {len(all_btns)}")
    for b in all_btns:
        if b.is_visible():
            txt = b.inner_text().strip().replace('\n', ' ')
            if txt:
                print("Visible button:", repr(txt))

    browser.close()
