# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import re

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    bundle_code = {}
    def on_resp(resp):
        if "8485." in resp.url:
            bundle_code["code"] = resp.text()

    page.on("response", on_resp)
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

    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(2000)
    page.locator("text='Company Holiday List'").first.click()
    page.wait_for_timeout(4000)

    code = bundle_code.get("code", "")
    print("Bundle 8485 length:", len(code))

    # Search for why menu is disabled
    # Find popupMenu or EtIcon in bundle
    snippets = re.findall(r'.{0,150}(?:isDisable|disable|popupMenu|menuList|menuItems|kebab).{0,150}', code)
    print("Found snippets mentioning disable/menu:", len(snippets))
    for s in snippets[:15]:
        print("  ->", s.strip())

    # Find the holiday table columns definition
    col_snippets = re.findall(r'.{0,100}(?:columns|tableData|holidayList|tableHeader).{0,100}', code)
    print("\nColumn snippets:")
    for s in col_snippets[:10]:
        print("  ->", s.strip())

    browser.close()
