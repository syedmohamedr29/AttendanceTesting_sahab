# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import json
import os

os.makedirs("scratch/holiday_audit", exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    print("Logging into Portal...", flush=True)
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

    # Ensure Attendance 12
    try:
        switcher = page.locator(".company-selector, .company-name, [class*='company']").first
        page.locator("text='Attendance 1'").first.click()
        page.wait_for_timeout(1000)
        page.locator("text='Attendance 12'").first.click()
        page.wait_for_timeout(3000)
        print("Switched company to Attendance 12", flush=True)
    except Exception as e:
        print("Company switch note:", e, flush=True)

    # Click 'My Company'
    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(2000)

    # Click 'Company Holiday List'
    print("Clicking Company Holiday List...", flush=True)
    page.locator("text='Company Holiday List'").first.click()
    page.wait_for_timeout(4000)

    print("Current URL:", page.url, flush=True)
    page.screenshot(path="scratch/holiday_audit/live_holiday_page.png")

    # Let's inspect all text and elements on this page
    text_content = page.locator("body").inner_text()
    print("PAGE TEXT DUMP:\n" + text_content[:1500], flush=True)

    # List all buttons
    btns = page.locator("button, a.btn, [role='button']").all()
    print("BUTTONS FOUND:", [b.inner_text().strip() for b in btns if b.inner_text().strip()], flush=True)

    # Look for Add Holiday / Add Holidays button
    add_btns = [b for b in btns if "add holiday" in b.inner_text().strip().lower()]
    print("MATCHING ADD HOLIDAY BUTTONS:", len(add_btns), flush=True)

    if add_btns:
        target_btn = add_btns[0]
        print("Clicking:", target_btn.inner_text().strip(), flush=True)
        target_btn.click()
        page.wait_for_timeout(2000)
        page.screenshot(path="scratch/holiday_audit/live_add_holiday_modal.png")

        # Modal details
        modal = page.locator(".modal.show, [role='dialog'], .ant-modal, .modal-dialog").first
        if modal.is_visible():
            print("MODAL VISIBLE!", flush=True)
            print("Modal Text:\n" + modal.inner_text(), flush=True)
            m_inputs = modal.locator("input, select, textarea").all()
            print("Modal inputs:", len(m_inputs))
            for i, inp in enumerate(m_inputs):
                tag = inp.evaluate("el => el.tagName")
                typ = inp.get_attribute("type") or ""
                ph = inp.get_attribute("placeholder") or ""
                val = inp.input_value() if tag == "INPUT" else ""
                print(f"  Input {i}: tag={tag}, type={typ}, placeholder={ph}, val={val}")
            m_btns = modal.locator("button").all()
            print("Modal buttons:", [b.inner_text().strip() for b in m_btns if b.inner_text().strip()])

    browser.close()
