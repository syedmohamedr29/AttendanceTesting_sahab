# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time
import json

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

    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(2000)
    page.locator("text='Company Holiday List'").first.click()
    page.wait_for_timeout(4000)

    page.screenshot(path="scratch/holiday_audit/08_holiday_table_populated.png")

    print("=== Page Text Snippet ===")
    print(page.locator("app-holiday-list, body").first.inner_text()[:1500])

    print("\n=== Table Columns and Headers ===")
    headers = page.locator("th").all()
    print("Table headers:", [h.inner_text().strip() for h in headers if h.inner_text().strip()])

    print("\n=== Table Rows ===")
    rows = page.locator("tbody tr").all()
    print("Row count:", len(rows))
    for i, r in enumerate(rows):
        print(f"Row {i}:", r.inner_text().strip().replace("\n", " | "))

    print("\n=== Top Action Bar Buttons ===")
    top_btns = page.locator("button, a.btn").all()
    print("All buttons on page:", [b.inner_text().strip() for b in top_btns if b.is_visible() and b.inner_text().strip()])

    # Check for Kebab Menu in row
    kebab_btns = page.locator("tbody tr [class*='kebab'], tbody tr button, tbody tr [class*='dropdown'], tbody tr [class*='menu'], tbody tr i.pi-ellipsis-v, tbody tr i.pi-ellipsis-h").all()
    print("Kebab menu elements in row:", len(kebab_btns))
    if kebab_btns:
        kebab_btns[0].click()
        page.wait_for_timeout(1000)
        page.screenshot(path="scratch/holiday_audit/09_row_kebab_menu_opened.png")
        menu_items = page.locator(".dropdown-menu.show, .p-menu, [role='menu']").first
        if menu_items.is_visible():
            print("Kebab menu options:\n", menu_items.inner_text())

    browser.close()
