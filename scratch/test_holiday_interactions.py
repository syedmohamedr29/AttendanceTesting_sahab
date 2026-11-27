# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time
import os

os.makedirs("scratch/holiday_audit", exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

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
    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)

    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(2000)
    page.locator("text='Company Holiday List'").first.click()
    page.wait_for_timeout(4000)

    print("=== Step 3: Open Modal ===", flush=True)
    page.locator("button:has-text('Add Holidays')").last.click()
    page.wait_for_timeout(2000)

    modal = page.locator(".p-dialog").first
    print("Modal is visible:", modal.is_visible())

    print("=== Step 4: Click Submit on Empty Modal ===", flush=True)
    submit_btn = modal.locator("button:has-text('Submit')").first
    submit_btn.click()
    page.wait_for_timeout(1500)
    page.screenshot(path="scratch/holiday_audit/03_empty_submit_validation.png")

    # Check validation errors
    val_texts = modal.locator(".text-danger, .invalid-feedback, .ng-invalid.ng-touched, [class*='error']").all()
    print("Validation elements after empty submit:", len(val_texts))
    for v in val_texts:
        t = v.inner_text().strip()
        if t:
            print("  Validation error text:", t)

    print("=== Step 5: Inspect Holiday Type Dropdown ===", flush=True)
    # Click the holiday type selector
    type_dropdown = modal.locator("p-dropdown, .p-dropdown, select, [role='combobox']").first
    print("Dropdown locator tag:", type_dropdown.evaluate("el => el.tagName") if type_dropdown.is_visible() else "None")
    if type_dropdown.is_visible():
        type_dropdown.click()
        page.wait_for_timeout(1000)
        page.screenshot(path="scratch/holiday_audit/04_type_dropdown_options.png")
        # Read dropdown options
        options = page.locator(".p-dropdown-panel li, .p-dropdown-item, [role='option']").all()
        print("Holiday Type options:", [o.inner_text().strip() for o in options if o.inner_text().strip()])

        # Click first option
        if options:
            options[0].click()
            page.wait_for_timeout(500)

    print("=== Step 6: Fill Holiday Name and Dates ===", flush=True)
    name_inp = modal.locator("input[placeholder*='Holiday Name'], input[type='text']").first
    name_inp.fill("Saudi National Day")

    # Dates
    date_inputs = modal.locator("p-calendar input, input[placeholder*='DD / MM / YYYY']").all()
    print("Date inputs count:", len(date_inputs))
    if len(date_inputs) >= 2:
        date_inputs[0].fill("23/09/2026")
        page.wait_for_timeout(500)
        date_inputs[1].fill("23/09/2026")
        page.wait_for_timeout(500)

    page.screenshot(path="scratch/holiday_audit/05_modal_filled_valid.png")

    print("=== Step 7: Click '+ Add Holiday' inside modal to test multi-row UX ===", flush=True)
    add_row = modal.locator("button:has-text('Add Holiday')").first
    add_row.click()
    page.wait_for_timeout(1000)
    page.screenshot(path="scratch/holiday_audit/06_modal_multiple_rows.png")

    # Count rows
    rows = modal.locator("tr, .row, [class*='row']").all()
    print("Total row-like elements in modal:", len(rows))

    # Check delete icon on second row
    trash_icons = modal.locator("i.pi-trash, [class*='delete'], [class*='trash']").all()
    print("Trash / remove row icons found:", len(trash_icons))
    if trash_icons:
        # Remove second row so we can submit cleanly
        trash_icons[-1].click()
        page.wait_for_timeout(500)

    print("=== Step 8: Submit Holiday ===", flush=True)
    submit_btn.click()
    page.wait_for_timeout(4000)

    page.screenshot(path="scratch/holiday_audit/07_after_submit_table.png")

    # Inspect page table
    table = page.locator("p-table, table").first
    if table.is_visible():
        print("TABLE FOUND AFTER SUBMIT!", flush=True)
        print("Table Content:\n" + table.inner_text(), flush=True)
    else:
        print("No table found after submit! Checking body text:\n" + page.locator("body").inner_text()[:600], flush=True)

    # Check Publish button
    pub = page.locator("button:has-text('Publish')").all()
    print("Publish buttons found on page:", len(pub))
    for p_btn in pub:
        print("  Publish button text:", p_btn.inner_text().strip(), "visible:", p_btn.is_visible())

    browser.close()
    print("=== Test complete ===", flush=True)
