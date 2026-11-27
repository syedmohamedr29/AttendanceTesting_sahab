# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time
import os

os.makedirs("scratch/holiday_audit", exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    # Listen to console and network errors
    page.on("console", lambda msg: print(f"[CONSOLE {msg.type}]: {msg.text}"))
    page.on("response", lambda resp: print(f"[API {resp.status}]: {resp.url}") if "/holiday" in resp.url.lower() or "/calendar" in resp.url.lower() else None)

    print("--- 1. Login & Navigate ---", flush=True)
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

    # Switch company to Attendance 12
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

    print("--- 2. Inspect Landing & Empty State ---", flush=True)
    page.screenshot(path="scratch/holiday_audit/step1_landing_empty.png")

    # Check for Copy Previous Year button
    copy_prev = page.locator("button:has-text('Copy Previous Year'), a:has-text('Copy Previous Year')")
    print("Is 'Copy Previous Year' button present on landing?:", copy_prev.is_visible())

    # Check for Publish button
    publish_btn = page.locator("button:has-text('Publish'), a:has-text('Publish')")
    print("Is 'Publish' button present on landing?:", publish_btn.is_visible())

    # Click Add Holidays
    add_btn = page.locator("button:has-text('Add Holidays'), a:has-text('Add Holidays')").first
    print("Add Holidays button text:", add_btn.inner_text().strip())
    add_btn.click()
    page.wait_for_timeout(2000)

    print("--- 3. Modal Validation: Submit Empty ---", flush=True)
    # Click Submit on empty modal to test required validation
    submit_btn = page.locator(".modal.show button:has-text('Submit')").first
    submit_btn.click()
    page.wait_for_timeout(1500)
    page.screenshot(path="scratch/holiday_audit/step2_modal_empty_submit_validation.png")
    
    validation_errors = page.locator(".modal.show .invalid-feedback, .modal.show .error, .modal.show .text-danger, .modal.show [class*='error']").all()
    print("Validation error elements found on empty submit:", len(validation_errors))
    for v in validation_errors:
        print("  Validation error:", v.inner_text().strip())

    print("--- 4. Inspect Dropdown Options for Holiday Type ---", flush=True)
    # Inspect type selector
    type_dropdown = page.locator(".modal.show select, .modal.show .ant-select, .modal.show [role='combobox'], .modal.show .dropdown-toggle").first
    if type_dropdown.is_visible():
        print("Type dropdown tag:", type_dropdown.evaluate("el => el.tagName"))
        if type_dropdown.evaluate("el => el.tagName") == "SELECT":
            options = type_dropdown.locator("option").all()
            print("Dropdown options:", [o.inner_text().strip() for o in options])
        else:
            type_dropdown.click()
            page.wait_for_timeout(1000)
            opt_elements = page.locator(".dropdown-menu.show, .ant-select-dropdown, [role='listbox']").first
            print("Dropdown items visible:\n", opt_elements.inner_text() if opt_elements.is_visible() else "Not visible")
            page.screenshot(path="scratch/holiday_audit/step3_holiday_type_dropdown.png")

    print("--- 5. Add Another Row via '+ Add Holiday' ---", flush=True)
    add_row_btn = page.locator(".modal.show button:has-text('Add Holiday')").first
    if add_row_btn.is_visible():
        print("Clicking '+ Add Holiday' in modal...")
        add_row_btn.click()
        page.wait_for_timeout(1000)
        page.screenshot(path="scratch/holiday_audit/step4_modal_multiple_rows.png")
        rows_inputs = page.locator(".modal.show input").all()
        print("Total inputs after adding row:", len(rows_inputs))

    browser.close()
    print("--- Test finished ---", flush=True)
