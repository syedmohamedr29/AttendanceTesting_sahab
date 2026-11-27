# -*- coding: utf-8 -*-
import os
import sys
import json
import re
from playwright.sync_api import sync_playwright

SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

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
    print("Logged in successfully.", flush=True)

    # 1. Search main.js for all routes under attendance
    print("\n--- Extracting Attendance Routes from Angular Bundle ---", flush=True)
    scripts = page.locator("script[src*='main']").all()
    if scripts:
        main_src = scripts[0].get_attribute("src")
        print("Main bundle:", main_src, flush=True)
        # Fetch bundle content or evaluate router config
        try:
            routes = page.evaluate("""() => {
                // Try getting Angular router config if available
                const el = document.querySelector('app-root');
                if (window.ng && window.ng.getComponent) {
                    const comp = window.ng.getComponent(el);
                    // check router
                }
                return [];
            }""")
        except Exception as e:
            print("Router eval note:", e)

    # 2. Check ShiftsRotation Tabs
    print("\n--- Checking Shifts & Rotation -> Templates Tab ---", flush=True)
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=overview", wait_until="networkidle")
    page.wait_for_timeout(2000)
    
    # Click Templates tab
    tpl_tab = page.locator("text='Templates'").first
    if tpl_tab.is_visible():
        print("Clicking Templates tab in Shifts & Rotation...", flush=True)
        tpl_tab.click()
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "company_wt_shifts_templates.png"))
        print("Templates Tab Text:")
        print(page.locator("body").inner_text()[:600], flush=True)

    # 3. Check Scheduler Tabs
    print("\n--- Checking Scheduler -> Templates Tab ---", flush=True)
    page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=templates", wait_until="networkidle")
    page.wait_for_timeout(2500)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "company_wt_scheduler_templates.png"))
    print("Scheduler Templates Tab Text:")
    print(page.locator("body").inner_text()[:600], flush=True)

    # 4. Check for any link or text matching "Work Template" or "Company WT" across the DOM
    matches = page.locator("*:has-text('Work Template'), *:has-text('Work Schedule'), *:has-text('Company WT'), *:has-text('Company Schedule')").all()
    print(f"\nFound {len(matches)} elements matching WT/Schedule keywords:", flush=True)
    for m in matches[:10]:
        try:
            t = m.inner_text().strip().replace('\n', ' ')
            if len(t) < 100:
                print(f" - [{m.evaluate('e => e.tagName')}]: {repr(t)}")
        except:
            pass

    browser.close()
