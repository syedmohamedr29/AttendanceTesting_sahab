# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(viewport={"width": 1600, "height": 950})

    # Add Arabic cookies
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

    # Switch to Attendance 12
    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)

    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/holiday-list", wait_until="networkidle")
    page.wait_for_timeout(4000)

    page.screenshot(path="scratch/holiday_audit/arabic_holiday_list_landing.png")

    print("HTML dir:", page.locator("html").get_attribute("dir"))
    print("Arabic page text:\n" + page.locator("app-holiday-list, body").first.inner_text()[:1500])

    # Open Add Holiday modal in Arabic
    add_btn = page.locator("button:has-text('إضافة عطلة'), button:has-text('إضافة'), button:has-text('Add')").first
    if add_btn.is_visible():
        print("Clicking Add in Arabic:", add_btn.inner_text())
        add_btn.click()
        page.wait_for_timeout(2000)
        page.screenshot(path="scratch/holiday_audit/arabic_add_modal.png")
        modal = page.locator(".p-dialog:visible").first
        if modal.is_visible():
            print("\nArabic Modal Text:\n" + modal.inner_text())

    browser.close()
