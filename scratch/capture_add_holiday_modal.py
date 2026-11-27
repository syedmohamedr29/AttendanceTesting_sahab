# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")

    # Tenant
    if page.locator("#AbpTenantSwitchLink").is_visible():
        page.locator("#AbpTenantSwitchLink").click()
        page.wait_for_timeout(1000)
        page.locator(".modal.show input").first.fill("Attendance")
        page.locator(".modal.show button[type='submit']").first.click()
        page.wait_for_timeout(2000)

    # Login
    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    page.locator("#LoginInput_Password").fill("Admin@123")
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=30000)
    page.wait_for_timeout(3000)

    # Go to Attendance 12 holiday list directly
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/holiday-list", wait_until="networkidle")
    page.wait_for_timeout(3000)

    # Click '+ Add Holidays'
    btn = page.locator("button:has-text('Add Holidays'), a:has-text('Add Holidays')").first
    print("Add Holidays button visible:", btn.is_visible())
    btn.click()
    page.wait_for_timeout(2000)

    page.screenshot(path="scratch/holiday_audit/03_add_holiday_modal.png")
    print("Modal captured!")

    # Inspect modal DOM
    modal = page.locator(".modal.show, [role='dialog'], .ant-modal, .modal-dialog").first
    if modal.is_visible():
        title = modal.locator(".modal-title, h1, h2, h3, h4, h5").first.inner_text()
        print("Modal Title:", title)
        labels = modal.locator("label, .form-label, .ant-form-item-label").all()
        print("Labels in modal:", [l.inner_text().strip() for l in labels if l.inner_text().strip()])
        inputs = modal.locator("input, select, textarea, .ant-select").all()
        print("Inputs count in modal:", len(inputs))
        buttons = modal.locator("button").all()
        print("Buttons in modal:", [b.inner_text().strip() for b in buttons if b.inner_text().strip()])

    browser.close()
