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
    # Click Add Holiday to add row
    modal.locator("button:has-text('Add Holiday')").first.click()
    page.wait_for_timeout(1000)

    print("Modal table rows:")
    rows = modal.locator("tr").all()
    for i, r in enumerate(rows):
        print(f"Row {i}:", r.inner_text().strip().replace("\n", " | "))
        icons = r.locator("i, svg, button").all()
        print(f"  Icons/buttons in row {i}:", [f"tag={ic.evaluate('el => el.tagName')}, class={ic.get_attribute('class')}" for ic in icons])

    browser.close()
