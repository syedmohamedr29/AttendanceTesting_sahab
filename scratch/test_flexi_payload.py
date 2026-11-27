# -*- coding: utf-8 -*-
import json
import time
from playwright.sync_api import sync_playwright

def test_flexible_per_week():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 900})
        page = context.new_page()

        captured_requests = []
        captured_responses = []

        def on_request(request):
            if "worktemplate" in request.url.lower() or "template" in request.url.lower():
                print(f"[REQUEST] {request.method} {request.url}")
                try:
                    post_data = request.post_data
                    print(f"  Post Data: {post_data}")
                    captured_requests.append({
                        "url": request.url,
                        "method": request.method,
                        "data": post_data
                    })
                except Exception as e:
                    print("  Error reading post data:", e)

        def on_response(response):
            if "worktemplate" in response.url.lower() or "template" in response.url.lower():
                print(f"[RESPONSE] {response.status} {response.url}")
                try:
                    body = response.text()
                    print(f"  Response Body: {body[:300]}")
                    captured_responses.append({
                        "url": response.url,
                        "status": response.status,
                        "body": body
                    })
                except Exception as e:
                    print("  Error reading response text:", e)

        page.on("request", on_request)
        page.on("response", on_response)

        # 1. Login
        print("Logging in to sp.dev.zoolwork.com...")
        page.goto("https://sp.dev.zoolwork.com/login", wait_until="networkidle")
        page.fill('input[type="email"], input[name="username"], input[name="email"]', "syed.mohamed@comm-it.in")
        page.fill('input[type="password"]', "Admin@123")
        page.click('button[type="submit"]')
        page.wait_for_timeout(4000)

        # 2. Navigate to template create
        print("Navigating to create work schedule...")
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
        page.wait_for_timeout(3000)

        # 3. Fill English Name & Code
        print("Filling Form headers...")
        # Name input
        name_input = page.locator('input[placeholder*="Name"], input[formcontrolname="name"], input[formcontrolname*="Name"]').first
        if name_input.is_visible():
            name_input.fill("Flexi Weekly Test")
        else:
            # Try finding text input
            page.locator('input[type="text"]').first.fill("Flexi Weekly Test")

        code_input = page.locator('input[placeholder*="GENSH"], input[formcontrolname="shortCode"], input[formcontrolname*="code"]').first
        if code_input.is_visible():
            code_input.fill("FLXW168")
        else:
            # 2nd text input
            page.locator('input[type="text"]').nth(1).fill("FLXW168")

        # 4. Select Flexible
        print("Selecting Flexible Shift type...")
        flex_card = page.locator(".shift-type-card:has-text('Flexible'), div:has-text('Flexible')").filter(has_text="Employee start at any time").first
        if not flex_card.is_visible():
            flex_card = page.locator("text='Flexible'").first
        flex_card.click()
        page.wait_for_timeout(1000)

        # 5. Click "Per week"
        print("Clicking 'Per week' toggle...")
        per_week_btn = page.locator("button:has-text('Per week'), span:has-text('Per week')").first
        per_week_btn.click()
        page.wait_for_timeout(1000)

        # 6. Enter 167.98 or 168 hours
        print("Entering 167.98 in Hours per week...")
        hours_input = page.locator("input[type='number']").first
        hours_input.fill("167.98")
        hours_input.evaluate("e => e.dispatchEvent(new Event('input', { bubbles: true }))")
        hours_input.evaluate("e => e.dispatchEvent(new Event('change', { bubbles: true }))")
        hours_input.evaluate("e => e.dispatchEvent(new Event('blur', { bubbles: true }))")
        page.wait_for_timeout(1000)

        # 7. Take screenshot before click
        page.screenshot(path="scratch/flexi_per_week_before_submit.png")
        print("Saved screenshot before submit.")

        # 8. Click "Add Shift"
        print("Clicking 'Add Shift'...")
        add_btn = page.locator("button:has-text('Add Shift'), button:has-text('Create')").first
        add_btn.click()
        page.wait_for_timeout(3000)

        # 9. Take screenshot after click
        page.screenshot(path="scratch/flexi_per_week_after_submit.png")
        print("Saved screenshot after submit.")

        with open("scratch/flexi_captured.json", "w", encoding="utf-8") as f:
            json.dump({"requests": captured_requests, "responses": captured_responses}, f, indent=2)

        browser.close()

if __name__ == "__main__":
    test_flexible_per_week()
