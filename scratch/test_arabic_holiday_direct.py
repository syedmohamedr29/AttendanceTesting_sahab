# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(viewport={"width": 1600, "height": 950})
    context.add_cookies([
        {"name": ".AspNetCore.Culture", "value": "c=ar|uic=ar", "domain": "sp.dev.zoolwork.com", "path": "/"},
        {"name": ".AspNetCore.Culture", "value": "c=ar|uic=ar", "domain": "auth8.dev.zoolwork.com", "path": "/"}
    ])
    page = context.new_page()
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
    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=30000)
    page.wait_for_timeout(3000)

    # Switch company
    page.locator(".company-selector, [class*='company']").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)

    # Go directly to holiday-list
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/holiday-list", wait_until="networkidle")
    page.wait_for_timeout(4000)

    page.screenshot(path="scratch/holiday_audit/arabic_holiday_list_populated.png")

    print("HTML dir:", page.locator("html").get_attribute("dir"))
    print("\n=== Arabic Page Text ===")
    print(page.locator("app-holiday-list, body").first.inner_text()[:1500])

    # Table headers in Arabic
    th = page.locator("th").all()
    print("\nArabic Table Headers:", [h.inner_text().strip() for h in th if h.inner_text().strip()])

    # Table rows in Arabic
    tr = page.locator("tbody tr").all()
    print("Arabic Rows count:", len(tr))
    for i, r in enumerate(tr):
        print(f"Row {i}:", r.inner_text().strip().replace("\n", " | "))

    browser.close()
