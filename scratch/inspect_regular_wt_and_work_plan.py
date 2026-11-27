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

    # -------------------------------------------------------------
    # 1. Inspect Shifts & Rotation -> Templates -> Shift
    # -------------------------------------------------------------
    print("\n--- Inspecting Shifts & Rotation -> Templates ---", flush=True)
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=overview", wait_until="networkidle")
    page.wait_for_timeout(2000)
    page.locator("text='Templates'").first.click()
    page.wait_for_timeout(2500)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "v2_01_templates_tab_en.png"))

    # Look for Add / Create Shift button
    add_btn = page.locator("button:has-text('Add'), button:has-text('Create'), button:has-text('New')").all()
    print(f"Found {len(add_btn)} action buttons on Templates tab:", flush=True)
    target_btn = None
    for b in add_btn:
        if b.is_visible():
            txt = b.inner_text().strip()
            print(f" - Action button: '{txt}'", flush=True)
            if any(k in txt.lower() for k in ["shift", "template", "add", "create"]):
                target_btn = b

    if target_btn and target_btn.is_visible():
        print(f"Clicking action button: '{target_btn.inner_text().strip()}'...", flush=True)
        target_btn.click()
        page.wait_for_timeout(2500)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "v2_02_create_shift_modal_en.png"))
        
        # Inspect modal inputs
        inputs = page.locator(".p-dialog input, .modal input, .p-dialog select, .p-dialog textarea").all()
        print(f"Modal inputs found: {len(inputs)}", flush=True)
        for inp in inputs[:10]:
            try:
                name = inp.get_attribute("name") or inp.get_attribute("id") or inp.get_attribute("placeholder") or ""
                print(f"   Input: '{name}' | tag: {inp.evaluate('e => e.tagName')}")
            except:
                pass

        # Close modal
        close_btn = page.locator(".p-dialog-header-close, button:has-text('Cancel')").first
        if close_btn.is_visible():
            close_btn.click()
            page.wait_for_timeout(1000)

    # -------------------------------------------------------------
    # 2. Inspect Shifts & Rotation -> Schedules (Work Plan)
    # -------------------------------------------------------------
    print("\n--- Inspecting Shifts & Rotation -> Schedules ---", flush=True)
    sched_tab = page.locator("text='Schedules'").first
    if sched_tab.is_visible():
        sched_tab.click()
        page.wait_for_timeout(3000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "v2_03_schedules_tab_en.png"))
        print("Schedules Tab text:")
        print(page.locator("body").inner_text()[:500], flush=True)

    # -------------------------------------------------------------
    # 3. Inspect Scheduler -> Boards (Roster WT & Work Plan)
    # -------------------------------------------------------------
    print("\n--- Inspecting Scheduler -> Boards ---", flush=True)
    page.goto("https://sp.dev.zoolwork.com/attendance/Scheduler?tab=boards", wait_until="networkidle")
    page.wait_for_timeout(3000)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "v2_04_scheduler_boards_en.png"))
    print("Scheduler Boards text:")
    print(page.locator("body").inner_text()[:500], flush=True)

    # -------------------------------------------------------------
    # 4. Inspect Holiday - Company & Location
    # -------------------------------------------------------------
    print("\n--- Inspecting Holiday - Company & Location ---", flush=True)
    page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/holidays", wait_until="networkidle")
    page.wait_for_timeout(3000)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "v2_05_holidays_en.png"))
    print("Holiday page text:")
    print(page.locator("body").inner_text()[:500], flush=True)

    browser.close()
    print("=== Inspection of 4 Target Modules Complete ===", flush=True)
