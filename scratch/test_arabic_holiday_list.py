# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time
import os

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
    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=30000)
    page.wait_for_timeout(3000)

    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)

    # Switch to Arabic via language switcher icon
    lang_btn = page.locator("i.pi-globe, .language-switcher, [class*='lang']").first
    print("Language switcher visible:", lang_btn.is_visible())
    if lang_btn.is_visible():
        lang_btn.click()
        page.wait_for_timeout(1000)
        ar_opt = page.locator("text='العربية'").first
        if ar_opt.is_visible():
            ar_opt.click()
            page.wait_for_timeout(3000)
            print("Switched language to Arabic.")

    # Navigate to Company Holiday List
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/holiday-list", wait_until="networkidle")
    page.wait_for_timeout(4000)

    page.screenshot(path="scratch/holiday_audit/18_arabic_holiday_landing.png")

    print("=== Arabic Page Text Snippet ===")
    print(page.locator("app-holiday-list, body").first.inner_text()[:1500])

    # Check modal in Arabic
    add_btn = page.locator("button:has-text('إضافة عطلة'), button:has-text('إضافة'), button:has-text('Add')").first
    print("Add button visible in Arabic?:", add_btn.is_visible(), "text:", add_btn.inner_text() if add_btn.is_visible() else "None")
    if add_btn.is_visible():
        add_btn.click()
        page.wait_for_timeout(2000)
        page.screenshot(path="scratch/holiday_audit/19_arabic_add_modal.png")
        modal = page.locator(".p-dialog:visible").first
        if modal.is_visible():
            print("\n=== Arabic Modal Text ===")
            print(modal.inner_text())

    browser.close()
