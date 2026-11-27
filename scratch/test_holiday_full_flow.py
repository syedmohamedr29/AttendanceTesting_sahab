# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time
import os

os.makedirs("scratch/holiday_audit", exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    # Listen to console and network
    page.on("console", lambda msg: print(f"[CONSOLE]: {msg.text}"))
    page.on("request", lambda req: print(f"[REQ {req.method}]: {req.url}") if "/holiday" in req.url.lower() else None)
    page.on("response", lambda resp: print(f"[RESP {resp.status}]: {resp.url}") if "/holiday" in resp.url.lower() else None)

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
    try:
        page.locator("text='Attendance 1'").first.click()
        page.wait_for_timeout(1000)
        page.locator("text='Attendance 12'").first.click()
        page.wait_for_timeout(3000)
    except Exception as e:
        print("Company switch note:", e)

    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(2000)
    page.locator("text='Company Holiday List'").first.click()
    page.wait_for_timeout(4000)

    print("=== Step 3: Landing Page Empty State ===", flush=True)
    page.screenshot(path="scratch/holiday_audit/01_landing_empty_state.png")

    # Check top action bar and empty state buttons
    buttons = page.locator("button, a.btn, [role='button']").all()
    btn_texts = [b.inner_text().strip() for b in buttons if b.inner_text().strip()]
    print("All buttons on page:", btn_texts)

    # Click Add Holidays
    add_btn = [b for b in buttons if b.inner_text().strip() == "Add Holidays"][0]
    add_btn.click()
    page.wait_for_timeout(2000)
    page.screenshot(path="scratch/holiday_audit/02_add_modal_initial.png")

    print("=== Step 4: Test Empty Submission Validation ===", flush=True)
    submit_btn = page.locator(".modal.show button:has-text('Submit')").first
    submit_btn.click()
    page.wait_for_timeout(1500)
    page.screenshot(path="scratch/holiday_audit/03_add_modal_validation_errors.png")

    # Check error classes or text
    errors = page.locator(".modal.show .text-danger, .modal.show .invalid-feedback, .modal.show [class*='error']").all()
    print("Validation error count:", len(errors))
    for e in errors:
        txt = e.inner_text().strip()
        if txt:
            print("  Error:", txt)

    print("=== Step 5: Inspect Holiday Type Options ===", flush=True)
    # Check what type element is
    type_el = page.locator(".modal.show .ant-select, .modal.show select, .modal.show [role='combobox'], .modal.show .dropdown-toggle").first
    if type_el.is_visible():
        type_el.click()
        page.wait_for_timeout(1000)
        page.screenshot(path="scratch/holiday_audit/04_holiday_types_opened.png")
        dropdown_menu = page.locator(".dropdown-menu.show, .ant-select-dropdown, [role='listbox']").first
        if dropdown_menu.is_visible():
            print("Holiday Types options:\n", dropdown_menu.inner_text())

    print("=== Step 6: Fill Valid Holiday & Submit ===", flush=True)
    # Fill Name
    name_input = page.locator(".modal.show input[placeholder*='Holiday Name']").first
    name_input.fill("National Day")

    # Select first type option if available
    type_item = page.locator(".dropdown-menu.show .dropdown-item, .ant-select-item-option, [role='option']").first
    if type_item.is_visible():
        print("Selecting type:", type_item.inner_text().strip())
        type_item.click()
        page.wait_for_timeout(500)

    # Fill Start Date and End Date
    date_inputs = page.locator(".modal.show input[placeholder*='DD / MM / YYYY']").all()
    print("Date inputs found:", len(date_inputs))
    if len(date_inputs) >= 2:
        date_inputs[0].fill("23/09/2026")
        page.wait_for_timeout(500)
        date_inputs[1].fill("23/09/2026")
        page.wait_for_timeout(500)

    page.screenshot(path="scratch/holiday_audit/05_add_modal_filled.png")

    print("Submitting modal...")
    submit_btn.click()
    page.wait_for_timeout(4000)

    page.screenshot(path="scratch/holiday_audit/06_after_submission_table.png")

    # Inspect table
    table = page.locator("table, .table, [role='table']").first
    if table.is_visible():
        print("TABLE IS VISIBLE!", flush=True)
        print("Table text:\n", table.inner_text(), flush=True)
    else:
        print("Table not visible. Page text snippet:\n", page.locator("body").inner_text()[:800], flush=True)

    # Check for Publish button now
    pub_btn = page.locator("button:has-text('Publish'), a:has-text('Publish')")
    print("Is Publish button visible now?:", pub_btn.is_visible())

    # Check for kebab menu in table
    kebab = page.locator("table [class*='dropdown'], table button, table .dropdown-toggle, table [class*='more'], table [class*='kebab']").all()
    print("Action elements in table:", len(kebab))

    browser.close()
    print("=== Flow audit complete ===", flush=True)
