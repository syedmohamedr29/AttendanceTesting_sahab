# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time
import json

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    api_events = []
    page.on("request", lambda r: api_events.append({"type": "REQ", "method": r.method, "url": r.url, "body": r.post_data}) if any(k in r.url.lower() for k in ["holiday", "calendar", "company"]) else None)
    page.on("response", lambda r: api_events.append({"type": "RESP", "status": r.status, "url": r.url}) if any(k in r.url.lower() for k in ["holiday", "calendar", "company"]) else None)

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

    # Click the visible Publish button
    pub_btn = page.locator("button:has-text('Publish'):visible").first
    print("Found visible Publish button. Clicking it...")
    pub_btn.click()
    page.wait_for_timeout(2000)

    page.screenshot(path="scratch/holiday_audit/10_publish_confirmation_modal.png")

    # Inspect modal
    dialogs = page.locator(".p-dialog:visible, [role='dialog']:visible, .swal2-modal:visible, .modal.show:visible").all()
    print("Visible confirmation dialogs:", len(dialogs))
    if dialogs:
        dlg = dialogs[0]
        print("Dialog text:\n" + dlg.inner_text())
        btns = dlg.locator("button").all()
        print("Dialog buttons:", [b.inner_text().strip() for b in btns if b.inner_text().strip()])

        # Click the confirm button in the dialog
        confirm_btn = [b for b in btns if any(k in b.inner_text().lower() for k in ["publish", "confirm", "yes", "save"])]
        if confirm_btn:
            print("Clicking confirm button:", confirm_btn[0].inner_text().strip())
            confirm_btn[0].click()
            page.wait_for_timeout(4000)
            page.screenshot(path="scratch/holiday_audit/11_after_publish_confirmed.png")

            # Check if toast or banner appears
            print("\nPage text after publish confirmation:\n" + page.locator("app-holiday-list, body").first.inner_text()[:1200])

    with open("scratch/holiday_audit/publish_api_events.json", "w", encoding="utf-8") as f:
        json.dump(api_events, f, indent=2)

    browser.close()
    print("Test completed.")
