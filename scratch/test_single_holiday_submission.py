# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time
import json
import os

os.makedirs("scratch/holiday_audit", exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    # Intercept requests and responses
    api_calls = []
    def log_req(req):
        if any(k in req.url.lower() for k in ["holiday", "calendar", "company"]):
            api_calls.append({"type": "REQ", "method": req.method, "url": req.url, "post_data": req.post_data})
            print(f"[REQ {req.method}]: {req.url}")
            if req.post_data:
                print(f"  Payload: {req.post_data}")

    def log_resp(resp):
        if any(k in resp.url.lower() for k in ["holiday", "calendar", "company"]):
            try:
                body = resp.text()[:500]
            except Exception:
                body = ""
            api_calls.append({"type": "RESP", "status": resp.status, "url": resp.url, "body": body})
            print(f"[RESP {resp.status}]: {resp.url} -> {body[:200]}")

    page.on("request", log_req)
    page.on("response", log_resp)

    print("=== Step 1: Login ===", flush=True)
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

    print("=== Step 2: Switch to Attendance 12 ===", flush=True)
    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)

    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(2000)
    page.locator("text='Company Holiday List'").first.click()
    page.wait_for_timeout(4000)

    print("=== Step 3: Open Modal ===", flush=True)
    page.locator("button:has-text('Add Holidays')").last.click()
    page.wait_for_timeout(2000)

    modal = page.locator(".p-dialog").first
    print("Modal is visible:", modal.is_visible())

    print("=== Step 4: Fill Single Holiday ===", flush=True)
    # Name
    name_inp = modal.locator("input[placeholder*='Holiday Name']").first
    name_inp.fill("Saudi National Day")
    page.wait_for_timeout(500)

    # Type Dropdown
    type_dropdown = modal.locator("p-dropdown").first
    type_dropdown.click()
    page.wait_for_timeout(1000)

    # Select 'National Holiday'
    national_opt = page.locator(".p-dropdown-item:has-text('National Holiday')").first
    if national_opt.is_visible():
        national_opt.click()
        print("Selected National Holiday")
    else:
        page.locator(".p-dropdown-item").first.click()
        print("Selected first holiday type")
    page.wait_for_timeout(500)

    # Date pickers
    date_inputs = modal.locator("p-calendar input").all()
    print("Calendar inputs count:", len(date_inputs))
    if len(date_inputs) >= 2:
        date_inputs[0].fill("23/09/2026")
        page.wait_for_timeout(500)
        date_inputs[1].fill("23/09/2026")
        page.wait_for_timeout(500)

    page.screenshot(path="scratch/holiday_audit/modal_single_row_filled.png")

    print("=== Step 5: Submit Modal ===", flush=True)
    submit_btn = modal.locator("button:has-text('Submit')").first
    submit_btn.click()
    page.wait_for_timeout(5000)

    page.screenshot(path="scratch/holiday_audit/after_single_submission.png")

    # Check if toaster or error appeared
    toast = page.locator(".p-toast, .toast, [class*='toast'], [class*='notification'], [class*='alert']").all()
    print("Toasts found:", len(toast))
    for t in toast:
        if t.is_visible():
            print("Toast text:", t.inner_text().strip())

    # Check page content now
    print("Holiday List page text:\n" + page.locator(".content, app-holiday-list, body").first.inner_text()[:1500])

    # Save API log
    with open("scratch/holiday_audit/api_calls.json", "w", encoding="utf-8") as f:
        json.dump(api_calls, f, indent=2)

    browser.close()
    print("=== Test finished ===", flush=True)
