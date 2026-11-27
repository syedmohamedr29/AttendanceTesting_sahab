# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(viewport={"width": 1600, "height": 950})
    page = context.new_page()

    # Login
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
    tenant_link = page.locator("#AbpTenantSwitchLink")
    if tenant_link.is_visible():
        tenant_link.click()
        page.wait_for_timeout(1000)
        page.locator(".modal.show input, #AbpTenantSwitchModal input").first.fill("Attendance")
        page.locator(".modal.show button[type='submit'], .modal.show button:has-text('Save')").first.click()
        page.wait_for_timeout(2000)

    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    page.locator("#LoginInput_Password").fill("Admin@123")
    page.locator("button[type='submit']:has-text('Login')").click()

    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=25000)
    page.wait_for_timeout(4000)
    print("Initial HTML dir:", page.locator("html").get_attribute("dir"))
    print("Initial HTML lang:", page.locator("html").get_attribute("lang"))

    # Check cookies
    cookies = context.cookies()
    print(f"Current Cookies ({len(cookies)}):")
    for c in cookies:
        if "culture" in c["name"].lower() or "lang" in c["name"].lower():
            print("Cookie:", c["name"], c["value"])

    # Now set the cookie for Arabic culture
    print("\nSetting .AspNetCore.Culture cookie to c=ar|uic=ar...")
    context.add_cookies([{
        "name": ".AspNetCore.Culture",
        "value": "c=ar|uic=ar",
        "domain": "sp.dev.zoolwork.com",
        "path": "/"
    }])

    # Also set in auth8 domain
    context.add_cookies([{
        "name": ".AspNetCore.Culture",
        "value": "c=ar|uic=ar",
        "domain": "auth8.dev.zoolwork.com",
        "path": "/"
    }])

    # Reload page
    print("Reloading page with Arabic cookie...")
    page.goto("https://sp.dev.zoolwork.com/dashboard", wait_until="networkidle")
    page.wait_for_timeout(4000)

    print("Post-reload HTML dir:", page.locator("html").get_attribute("dir"))
    print("Post-reload HTML lang:", page.locator("html").get_attribute("lang"))
    page.screenshot(path="UI Defects/screenshots/arabic_dashboard_cookie.png")

    # Let's see if there is any language selector in the UI
    # In many apps, clicking on the user profile or settings has language
    # Let's check text on page
    body_text = page.locator("body").inner_text()
    print("Page snippet:")
    print(body_text[:400])

    # Check if Arabic characters exist in body_text
    has_arabic = any('\u0600' <= char <= '\u06FF' for char in body_text)
    print("Contains Arabic characters:", has_arabic)

    browser.close()
