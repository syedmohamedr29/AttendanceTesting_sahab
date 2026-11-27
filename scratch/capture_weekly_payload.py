# -*- coding: utf-8 -*-
import json
import time
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 900})
        page = context.new_page()

        requests_log = []
        responses_log = []

        def handle_request(req):
            if req.method == "POST" or req.method == "PUT" or req.method == "PATCH":
                print(f"\n>>> [HTTP {req.method}] {req.url}")
                try:
                    pd = req.post_data
                    print(f"    Payload: {pd}")
                    requests_log.append({
                        "url": req.url,
                        "method": req.method,
                        "headers": req.headers,
                        "post_data": pd
                    })
                except Exception as e:
                    print(f"    Error reading post_data: {e}")

        def handle_response(res):
            if res.request.method in ("POST", "PUT", "PATCH") or "worktemplate" in res.url.lower():
                print(f"\n<<< [STATUS {res.status}] {res.url}")
                try:
                    text = res.text()
                    print(f"    Body: {text[:500]}")
                    responses_log.append({
                        "url": res.url,
                        "status": res.status,
                        "body": text
                    })
                except Exception as e:
                    print(f"    Error reading response text: {e}")

        page.on("request", handle_request)
        page.on("response", handle_response)

        print("Navigating to https://sp.dev.zoolwork.com ...")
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
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(3000)

        # Ensure we are on company Attendance 12 or current company
        print("Navigating to create template page...")
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
        page.wait_for_timeout(3000)

        # Fill English Name and Short Code
        name_input = page.locator("input[placeholder*='General Shift'], input[formcontrolname='name'], input[formcontrolname*='Name']").first
        if name_input.is_visible():
            name_input.fill("Flexi 168 Weekly Test")
        
        code_input = page.locator("input[placeholder*='GENSH'], input[formcontrolname='shortCode']").first
        if code_input.is_visible():
            code_input.fill("FLX168W")

        # Select Shift Type: Flexible
        print("Clicking Flexible shift type...")
        page.locator(".shift-type-card:has-text('Flexible')").first.click()
        page.wait_for_timeout(1500)

        # Select "Per week"
        print("Selecting 'Per week' toggle...")
        page.locator("button:has-text('Per week'), span:has-text('Per week')").first.click()
        page.wait_for_timeout(1000)

        # Find the "Hours per week" input
        print("Finding Hours per week input...")
        hours_input = page.locator("input[type='number']").first
        print(f"Current hours input value before typing: '{hours_input.input_value()}'")
        
        # Fill 167.98 (as shown in user screenshot)
        hours_input.fill("167.98")
        hours_input.evaluate("e => e.dispatchEvent(new Event('input', { bubbles: true }))")
        hours_input.evaluate("e => e.dispatchEvent(new Event('change', { bubbles: true }))")
        hours_input.evaluate("e => e.dispatchEvent(new Event('blur', { bubbles: true }))")
        page.wait_for_timeout(1000)
        print(f"Hours input value after typing 167.98: '{hours_input.input_value()}'")

        # Check toggles Mon..Sun, toggle them ON if not ON
        switches = page.locator("p-inputswitch").all()
        print(f"Found {len(switches)} switches.")
        for idx, sw in enumerate(switches):
            # Check if active or click to toggle
            sw.click()
            page.wait_for_timeout(200)

        page.wait_for_timeout(1000)
        page.screenshot(path="scratch/per_week_167_98_ready.png")

        # Click "Add Shift"
        print("Clicking 'Add Shift' button...")
        add_btn = page.locator("button:has-text('Add Shift')").first
        print("Add Shift button enabled:", add_btn.is_enabled())
        add_btn.click()
        page.wait_for_timeout(4000)

        page.screenshot(path="scratch/per_week_167_98_submitted.png")
        print("Screenshot saved to scratch/per_week_167_98_submitted.png")

        # Check toasts
        toasts = page.locator(".p-toast, .p-toast-message, [class*='toast']").all_inner_texts()
        print("Visible toasts:", [t.strip() for t in toasts if t.strip()])

        with open("scratch/weekly_payload_debug.json", "w", encoding="utf-8") as f:
            json.dump({
                "requests": requests_log,
                "responses": responses_log,
                "toasts": toasts
            }, f, indent=2, ensure_ascii=False)

        browser.close()

if __name__ == "__main__":
    run()
