# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time

print("Starting tenant switch and login test...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(viewport={"width": 1440, "height": 900})
    page = context.new_page()

    url = "https://sp.dev.zoolwork.com"
    page.goto(url, wait_until="networkidle", timeout=30000)
    print("Reached:", page.url)

    # Find the tenant input
    # In ABP, it's often an input with placeholder 'Your Organisation Name' or similar
    tenant_input = page.locator("input[placeholder*='Organisation'], input[placeholder*='Organization'], input[placeholder*='Tenant']").first
    if not tenant_input.is_visible():
        # Check all text inputs
        for inp in page.locator("input[type='text']").all():
            ph = inp.get_attribute("placeholder") or ""
            print("Found text input with placeholder:", ph)
            if "Organisation" in ph or "Organization" in ph or "Tenant" in ph:
                tenant_input = inp
                break

    if tenant_input.is_visible():
        print("Found tenant input! Filling 'Attendance'...")
        tenant_input.fill("Attendance")
        # Click enter button or press Enter
        enter_btn = page.locator("button:has-text('Enter'), a:has-text('Enter'), span:has-text('Enter')").first
        if enter_btn.is_visible():
            print("Clicking Enter button...")
            enter_btn.click()
        else:
            print("Pressing Enter key...")
            tenant_input.press("Enter")
        page.wait_for_timeout(2000)
        page.screenshot(path="scratch/ui_tenant_entered.png")
    else:
        print("Tenant input not found directly, checking DOM...")

    # Fill username & password
    print("Filling username...")
    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    print("Filling password...")
    page.locator("#LoginInput_Password").fill("Admin@123")

    page.screenshot(path="scratch/ui_credentials_filled.png")

    print("Clicking Login button...")
    page.locator("button[type='submit']:has-text('Login')").click()

    # Wait for navigation or network idle
    try:
        page.wait_for_url(lambda u: "Account/Login" not in u, timeout=20000)
        print("Login navigation succeeded! New URL:", page.url)
    except Exception as e:
        print("Wait for URL error or stayed on page:", e)
        print("Current URL:", page.url)

    page.wait_for_timeout(5000)
    page.screenshot(path="scratch/ui_after_login.png")
    print("Saved post-login screenshot to scratch/ui_after_login.png")

    print("Page title:", page.title())

    browser.close()
