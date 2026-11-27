# -*- coding: utf-8 -*-
import os
import sys
import time
from playwright.sync_api import sync_playwright

SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(viewport={"width": 1600, "height": 950})
    page = context.new_page()

    # Pre-seed cookies for Arabic
    context.add_cookies([
        {"name": ".AspNetCore.Culture", "value": "c%3Dar%7Cuic%3Dar", "domain": ".dev.zoolwork.com", "path": "/"},
        {"name": "currentLanguage", "value": "ar", "domain": ".dev.zoolwork.com", "path": "/"},
        {"name": ".AspNetCore.Culture", "value": "c%3Dar%7Cuic%3Dar", "domain": "sp.dev.zoolwork.com", "path": "/"},
        {"name": "currentLanguage", "value": "ar", "domain": "sp.dev.zoolwork.com", "path": "/"},
        {"name": ".AspNetCore.Culture", "value": "c%3Dar%7Cuic%3Dar", "domain": "auth8.dev.zoolwork.com", "path": "/"},
        {"name": "currentLanguage", "value": "ar", "domain": "auth8.dev.zoolwork.com", "path": "/"}
    ])

    print("Navigating to auth page with Arabic cookies...", flush=True)
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
    print("Reached:", page.url, flush=True)

    # If redirected with culture=en in query string, replace it with culture=ar
    if "culture=en" in page.url:
        ar_url = page.url.replace("culture=en", "culture=ar").replace("ui-culture=en", "ui-culture=ar")
        print("Navigating to Arabic auth URL:", ar_url, flush=True)
        page.goto(ar_url, wait_until="networkidle")

    # Take screenshot of login screen in Arabic
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "arabic_01_login_screen.png"))
    print("Login screen dir:", page.locator("html").get_attribute("dir"), flush=True)

    # Tenant switch
    tenant_link = page.locator("#AbpTenantSwitchLink")
    if tenant_link.is_visible():
        tenant_link.click()
        page.wait_for_timeout(1000)
        page.locator(".modal.show input, #AbpTenantSwitchModal input").first.fill("Attendance")
        page.locator(".modal.show button[type='submit'], .modal.show button:has-text('Save'), .modal.show button:has-text('حفظ')").first.click()
        page.wait_for_timeout(2000)

    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    page.locator("#LoginInput_Password").fill("Admin@123")
    page.locator("button[type='submit']").click()

    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=25000)
    page.wait_for_timeout(5000)
    print("Redirected to app. Final URL:", page.url, flush=True)

    # Re-verify HTML attributes
    html_dir = page.locator("html").get_attribute("dir")
    html_lang = page.locator("html").get_attribute("lang")
    print(f"App HTML dir: '{html_dir}', lang: '{html_lang}'", flush=True)

    # Capture Arabic Dashboard
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "arabic_02_dashboard.png"))

    # Also check if there is an explicit Arabic query param or localStorage setting
    # In Angular, check localStorage
    ls_dump = page.evaluate("() => JSON.stringify(localStorage)")
    print("LocalStorage dump:", ls_dump[:300], flush=True)

    # Let's inspect sidebar in current state
    print("\n--- Inspecting Navigation Menu Text in App ---", flush=True)
    body_text = page.locator("body").inner_text()
    print("Page text snippet (first 600 chars):", flush=True)
    print(body_text[:600], flush=True)

    # Check Attendance menu in Arabic
    att_menu = page.locator("[data-test-id='Dn_1_Attendance']").first
    if att_menu.is_visible():
        print("Clicking Dn_1_Attendance...", flush=True)
        att_menu.click()
        page.wait_for_timeout(1500)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "arabic_03_attendance_menu.png"))

    # Navigate to Configuration
    page.goto("https://sp.dev.zoolwork.com/attendance/Configuration", wait_until="networkidle")
    page.wait_for_timeout(3000)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "arabic_04_configuration.png"))
    print("\nConfiguration in Arabic state:", flush=True)
    print(page.locator("body").inner_text()[:400], flush=True)

    # Navigate to Holidays
    page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/holidays", wait_until="networkidle")
    page.wait_for_timeout(3000)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "arabic_05_holidays.png"))

    # Navigate to Shifts & Rotation
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=overview", wait_until="networkidle")
    page.wait_for_timeout(3000)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "arabic_06_shifts.png"))

    # Navigate to Scheduler
    page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=overview", wait_until="networkidle")
    page.wait_for_timeout(3000)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "arabic_07_scheduler.png"))

    browser.close()
    print("=== Arabic UI Evaluation Complete ===", flush=True)
