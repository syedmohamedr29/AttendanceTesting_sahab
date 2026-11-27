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

    page.screenshot(path="scratch/holiday_audit/12_published_page_table.png")

    # Inspect the action elements inside the row
    row = page.locator("tbody tr").first
    print("Row HTML snippet:\n", row.evaluate("el => el.innerHTML"))

    # Find buttons or icons inside row
    row_btns = row.locator("button, a, i, svg").all()
    print("Row elements count:", len(row_btns))
    for i, el in enumerate(row_btns):
        tag = el.evaluate("el => el.tagName")
        cls = el.get_attribute("class") or ""
        dis = el.is_disabled() if tag == "BUTTON" else "N/A"
        vis = el.is_visible()
        print(f"Element {i}: tag={tag}, class='{cls}', disabled={dis}, visible={vis}")

    # Check if there is an Edit or Delete button
    # Try clicking the button if enabled
    kebab_btn = row.locator("button").first
    if kebab_btn.is_visible():
        print("Kebab button is_disabled:", kebab_btn.is_disabled())
        if not kebab_btn.is_disabled():
            kebab_btn.click()
            page.wait_for_timeout(1000)
            page.screenshot(path="scratch/holiday_audit/13_kebab_menu_opened.png")
            menu = page.locator(".p-menu, .dropdown-menu.show, [role='menu']").first
            print("Menu visible?:", menu.is_visible())
            if menu.is_visible():
                print("Menu items:\n" + menu.inner_text())

    browser.close()
