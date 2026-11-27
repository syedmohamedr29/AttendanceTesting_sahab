# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time
import os

os.makedirs("scratch/holiday_audit", exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(viewport={"width": 1600, "height": 950})
    page = context.new_page()

    print("Navigating to sp.dev.zoolwork.com...", flush=True)
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")

    # Check tenant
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

    # Switch to Attendance 12
    try:
        page.locator("text='Attendance 1'").first.click()
        page.wait_for_timeout(1000)
        page.locator("text='Attendance 12'").first.click()
        page.wait_for_timeout(3000)
        print("Switched to Attendance 12", flush=True)
    except Exception as e:
        print("Company switch note:", e, flush=True)

    # Click My Company
    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(2000)

    # Click 'Company Holiday List'
    print("Clicking 'Company Holiday List'...", flush=True)
    page.locator("text='Company Holiday List'").first.click()
    page.wait_for_timeout(3000)
    print("Holiday List page URL:", page.url, flush=True)
    page.screenshot(path="scratch/holiday_audit/02_company_holiday_list_landing.png")

    # Print page title, buttons, texts
    h1 = page.locator("h1, h2, h3").all()
    print("Headings:", [h.inner_text().strip() for h in h1 if h.is_visible()], flush=True)

    buttons = page.locator("button, a").all()
    print("All visible buttons/links:", [b.inner_text().strip() for b in buttons if b.is_visible() and b.inner_text().strip()], flush=True)

    # Try clicking '+ Add Holiday'
    add_btn = page.locator("button:has-text('Add Holiday'), a:has-text('Add Holiday'), text='Add Holiday'").first
    if add_btn.is_visible():
        print("Found '+ Add Holiday' button. Clicking it...", flush=True)
        add_btn.click()
        page.wait_for_timeout(2000)
        page.screenshot(path="scratch/holiday_audit/03_add_holiday_modal.png")
        print("Add Holiday modal screenshot saved.", flush=True)

        # Inspect modal
        labels = page.locator(".modal.show label, .modal.show .form-label").all()
        print("Modal labels:", [l.inner_text().strip() for l in labels if l.inner_text().strip()], flush=True)

        inputs = page.locator(".modal.show input, .modal.show select, .modal.show textarea").all()
        print("Modal inputs count:", len(inputs), flush=True)
        modal_btns = page.locator(".modal.show button").all()
        print("Modal buttons:", [b.inner_text().strip() for b in modal_btns if b.is_visible() and b.inner_text().strip()], flush=True)

    browser.close()
    print("Holiday audit completed.", flush=True)
