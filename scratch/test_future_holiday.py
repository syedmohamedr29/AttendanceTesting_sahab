# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time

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

    # Click Add Holiday
    print("Clicking Add Holiday for Future date...")
    page.locator("button:has-text('Add Holiday')").last.click()
    page.wait_for_timeout(2000)

    modal = page.locator(".p-dialog").first
    modal.locator("input[placeholder*='Holiday Name']").first.type("New Year Eve", delay=30)

    # Type
    modal.locator("p-dropdown").first.click()
    page.wait_for_timeout(500)
    page.locator(".p-dropdown-item:has-text('Public Holiday')").first.click()
    page.wait_for_timeout(500)

    # Dates: Pick 30 Nov 2026 (or next month)
    inps = modal.locator("p-calendar input").all()
    inps[0].click()
    page.wait_for_timeout(500)
    day30 = page.locator(".p-datepicker:not(.p-hidden) td:not(.p-datepicker-other-month) > span:has-text('30')").first
    day30.click()
    page.wait_for_timeout(500)

    inps[1].click()
    page.wait_for_timeout(500)
    day30_b = page.locator(".p-datepicker:not(.p-hidden) td:not(.p-datepicker-other-month) > span:has-text('30')").first
    day30_b.click()
    page.wait_for_timeout(500)

    # Submit
    modal.locator("button:has-text('Submit')").first.click()
    page.wait_for_timeout(4000)

    page.screenshot(path="scratch/holiday_audit/14_two_holidays_table.png")

    # Check rows now
    rows = page.locator("tbody tr").all()
    print("Total rows:", len(rows))
    for i, r in enumerate(rows):
        txt = r.inner_text().strip().replace("\n", " | ")
        btn = r.locator("button").first
        dis = btn.is_disabled() if btn.is_visible() else "N/A"
        print(f"Row {i}: {txt} -> Kebab disabled: {dis}")

        # If enabled, click it!
        if not dis and btn.is_visible():
            print(f"Clicking Kebab for Row {i}...")
            btn.click()
            page.wait_for_timeout(1000)
            page.screenshot(path="scratch/holiday_audit/15_future_kebab_menu.png")
            menu = page.locator(".p-menu, [role='menu']").first
            print("Menu text:\n", menu.inner_text())

            # Test clicking Edit
            edit_item = menu.locator("text='Edit'").first
            if edit_item.is_visible():
                print("Clicking Edit in kebab menu...")
                edit_item.click()
                page.wait_for_timeout(2000)
                page.screenshot(path="scratch/holiday_audit/16_edit_holiday_modal.png")
                edit_modal = page.locator(".p-dialog:visible").first
                print("Edit modal text:\n", edit_modal.inner_text() if edit_modal.is_visible() else "No modal")

    browser.close()
