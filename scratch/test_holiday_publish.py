# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time
import os

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    page.on("console", lambda msg: print(f"[CONSOLE]: {msg.text}"))
    page.on("request", lambda r: print(f"[REQ {r.method}]: {r.url}") if "/holiday" in r.url.lower() else None)
    page.on("response", lambda r: print(f"[RESP {r.status}]: {r.url}") if "/holiday" in r.url.lower() else None)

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

    page.screenshot(path="scratch/holiday_audit/publish_step1_before_click.png")

    # Find and click Publish button
    pub_btn = page.locator("button:has-text('Publish')").first
    print("Publish button visible?:", pub_btn.is_visible())
    print("Publish button text:", pub_btn.inner_text().strip())
    pub_btn.click()
    page.wait_for_timeout(2000)

    page.screenshot(path="scratch/holiday_audit/publish_step2_modal_or_result.png")

    # Check for confirmation modal
    conf_modal = page.locator(".p-dialog, [role='dialog'], .swal2-modal, .ant-modal, .modal.show").first
    if conf_modal.is_visible():
        print("PUBLISH CONFIRMATION MODAL VISIBLE!", flush=True)
        print("Modal Text:\n" + conf_modal.inner_text(), flush=True)
        m_btns = conf_modal.locator("button").all()
        print("Modal buttons:", [b.inner_text().strip() for b in m_btns if b.inner_text().strip()])

        # Click confirm button if present (e.g. Publish / Confirm / Yes)
        conf_btn = [b for b in m_btns if any(k in b.inner_text().lower() for k in ["publish", "confirm", "yes"])]
        if conf_btn:
            print("Clicking confirm in modal:", conf_btn[0].inner_text().strip())
            conf_btn[0].click()
            page.wait_for_timeout(4000)
            page.screenshot(path="scratch/holiday_audit/publish_step3_after_confirm.png")
            print("After publish page state:\n" + page.locator("app-holiday-list, body").first.inner_text()[:1000])

    browser.close()
