# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import json

def test_live_policy_click():
    os.makedirs("scratch/portal_policy", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1000})
        page = context.new_page()

        console_logs = []
        page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))
        
        failed_requests = []
        page.on("requestfailed", lambda req: failed_requests.append(f"FAILED: {req.method} {req.url} - {req.failure}"))
        page.on("response", lambda resp: failed_requests.append(f"HTTP {resp.status}: {resp.request.method} {resp.url}") if resp.status >= 400 else None)

        print("1. Navigating to portal...", flush=True)
        page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle", timeout=45000)

        # Tenant switch
        tenant_link = page.locator("#AbpTenantSwitchLink")
        if tenant_link.is_visible():
            tenant_link.click()
            page.wait_for_timeout(1000)
            modal_inputs = page.locator(".modal.show input, #AbpTenantSwitchModal input").all()
            if modal_inputs:
                modal_inputs[0].fill("Attendance")
                page.locator(".modal.show button[type='submit'], .modal.show button:has-text('Save')").first.click()
                page.wait_for_timeout(2000)

        # Login
        if page.locator("#LoginInput_UserNameOrEmailAddress").is_visible():
            page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
            page.locator("#LoginInput_Password").fill("Admin@123")
            page.locator("button[type='submit']:has-text('Login')").click()
            page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=30000)
            page.wait_for_timeout(5000)

        print("Logged in. Navigating directly to /attendance/Configuration...", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration", wait_until="networkidle", timeout=20000)
        page.wait_for_timeout(3000)
        page.screenshot(path="scratch/portal_policy/1_configuration_page.png")

        # Inspect the Policy card
        print("Locating Policy card on Configuration page...", flush=True)
        policy_card = page.locator("div:has-text('Set rules for breaks, overtime, grace periods')").last
        if not policy_card.is_visible():
            # fallback locator
            policy_card = page.locator("text='Policy'").first
        
        print("Policy card found. Inner HTML:", policy_card.inner_html()[:300], flush=True)
        
        # Click the card
        print("Clicking Policy card...", flush=True)
        policy_card.click()
        page.wait_for_timeout(5000)

        print("URL after clicking Policy card:", page.url, flush=True)
        print("Title after clicking Policy card:", page.title(), flush=True)
        page.screenshot(path="scratch/portal_policy/2_after_clicking_policy.png")

        # Also let's inspect the DOM of the resulting page
        body_text = page.locator("body").inner_text()
        print("Body text snippet (first 600 chars):", flush=True)
        print(body_text[:600], flush=True)

        with open("scratch/portal_policy/policy_click_logs.json", "w", encoding="utf-8") as f:
            json.dump({
                "landed_url": page.url,
                "title": page.title(),
                "console_logs": console_logs,
                "failed_requests": failed_requests,
                "body_snippet": body_text[:1000]
            }, f, indent=2)

        browser.close()

if __name__ == "__main__":
    test_live_policy_click()
