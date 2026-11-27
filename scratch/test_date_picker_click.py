# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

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

    page.locator("button:has-text('Add Holidays')").last.click()
    page.wait_for_timeout(2000)

    modal = page.locator(".p-dialog").first

    # 1. Fill Name
    modal.locator("input[placeholder*='Holiday Name']").first.type("Saudi National Day", delay=30)

    # 2. Select Type
    modal.locator("p-dropdown").first.click()
    page.wait_for_timeout(500)
    page.locator(".p-dropdown-item:has-text('National Holiday')").first.click()
    page.wait_for_timeout(500)

    # 3. Date 0
    inps = modal.locator("p-calendar input").all()
    inps[0].click()
    page.wait_for_timeout(500)
    # Click 15th of the month
    day15 = page.locator(".p-datepicker:not(.p-hidden) td:not(.p-datepicker-other-month) > span:has-text('15')").first
    print("Found day 15:", day15.is_visible())
    day15.click()
    page.wait_for_timeout(500)
    print("Input 0 value:", inps[0].input_value())

    # 4. Date 1
    inps[1].click()
    page.wait_for_timeout(500)
    day16 = page.locator(".p-datepicker:not(.p-hidden) td:not(.p-datepicker-other-month) > span:has-text('16')").first
    print("Found day 16:", day16.is_visible())
    day16.click()
    page.wait_for_timeout(500)
    print("Input 1 value:", inps[1].input_value())

    # Listen to network for the submit
    req_captured = []
    page.on("request", lambda r: req_captured.append(r) if "/holiday" in r.url.lower() else None)

    # Click Submit
    print("Clicking Submit...")
    modal.locator("button:has-text('Submit')").first.click()
    page.wait_for_timeout(4000)

    print("Requests during submit:", [f"{r.method} {r.url}" for r in req_captured])
    page.screenshot(path="scratch/holiday_audit/after_actual_submit.png")
    print("Modal still open?:", modal.is_visible())

    browser.close()
