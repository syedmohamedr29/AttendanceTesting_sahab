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

    # Click Kebab on row 1 (New Year Eve)
    row = page.locator("tbody tr").nth(1)
    btn = row.locator("button").first
    btn.click()
    page.wait_for_timeout(1000)

    # Click Delete
    del_item = page.locator(".p-menu, [role='menu']").locator("text='Delete'").first
    print("Delete item visible:", del_item.is_visible())
    del_item.click()
    page.wait_for_timeout(2000)

    page.screenshot(path="scratch/holiday_audit/17_delete_confirmation_modal.png")

    # Inspect modal
    del_modal = page.locator(".p-dialog:visible, [role='dialog']:visible").first
    if del_modal.is_visible():
        print("DELETE MODAL TEXT:\n" + del_modal.inner_text())
        btns = del_modal.locator("button").all()
        print("Delete modal buttons:", [b.inner_text().strip() for b in btns if b.inner_text().strip()])

    browser.close()
