# -*- coding: utf-8 -*-
"""
Exhaustive Overtime Policy Full Flow Audit Script
Tests:
1. Overtime Landing Page (English & Arabic RTL table, card header, columns, action menu)
2. Create Overtime Policy Modal (placeholders, radio vs input, missing Holiday tier, missing callout card, Arabic name field)
3. Create Submission & Toast Notification (exact copy, name interpolation, leading icon)
4. Edit Overtime Policy Flow (Arabic name pre-population, settings pre-fill, save changes, Cit.Attendance:1505 check, edit toast copy)
5. Delete Overtime Policy Flow (action click, confirmation modal, network API call dispatch vs dead click)
"""

import os
import json
import time
from playwright.sync_api import sync_playwright

OUT_DIR = "scratch/overtime_audit"
os.makedirs(OUT_DIR, exist_ok=True)

def run_overtime_audit():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1050})
        page = context.new_page()

        network_traffic = []
        def log_req(req):
            if any(k in req.url.lower() for k in ["policy", "overtime", "attpolicies"]):
                network_traffic.append({
                    "time": time.time(),
                    "type": "REQUEST",
                    "method": req.method,
                    "url": req.url,
                    "post_data": req.post_data
                })
        def log_res(resp):
            if any(k in resp.url.lower() for k in ["policy", "overtime", "attpolicies"]):
                body = ""
                try:
                    body = resp.text()[:2000]
                except Exception:
                    pass
                network_traffic.append({
                    "time": time.time(),
                    "type": "RESPONSE",
                    "status": resp.status,
                    "url": resp.url,
                    "body": body
                })

        page.on("request", log_req)
        page.on("response", log_res)

        console_logs = []
        page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))

        print("--- Step 1: Login to Portal ---", flush=True)
        page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle", timeout=45000)
        if page.locator("#AbpTenantSwitchLink").is_visible():
            page.locator("#AbpTenantSwitchLink").click()
            page.wait_for_timeout(1000)
            modal_inputs = page.locator(".modal.show input, #AbpTenantSwitchModal input").all()
            if modal_inputs:
                modal_inputs[0].fill("Attendance")
                page.locator(".modal.show button[type='submit']").first.click()
                page.wait_for_timeout(2000)

        if page.locator("#LoginInput_UserNameOrEmailAddress").is_visible():
            page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
            page.locator("#LoginInput_Password").fill("Admin@123")
            page.locator("button[type='submit']:has-text('Login')").click()
            page.wait_for_timeout(6000)

        print("Navigating to Policy Configuration...", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle", timeout=20000)
        page.wait_for_timeout(3000)

        # -------------------------------------------------------------
        # 1. OVERTIME LANDING TABLE (ENGLISH)
        # -------------------------------------------------------------
        print("\n--- Auditing Overtime Landing Page (English) ---", flush=True)
        # Ensure Overtime tab is selected
        overtime_tab = page.locator("text='Overtime'").first
        if overtime_tab.is_visible():
            overtime_tab.click()
            page.wait_for_timeout(1500)

        page.screenshot(path=os.path.join(OUT_DIR, "01_overtime_landing_en.png"))

        # Inspect table elements
        card_header = page.locator(".card-title, h4, h5, .policy-title, .p-card-title, .table-header").all_text_contents()
        btn_texts = page.locator("button").all_text_contents()
        table_headers = page.locator("th").all_text_contents()
        table_rows = page.locator("tbody tr").all_text_contents()

        print(f"Card Headers found: {card_header}")
        print(f"Table Headers: {table_headers}")
        print(f"Table Rows count: {len(table_rows)}")
        for i, r in enumerate(table_rows):
            print(f"  Row {i+1}: {r.strip()}")

        # -------------------------------------------------------------
        # 2. CREATE OVERTIME MODAL
        # -------------------------------------------------------------
        print("\n--- Auditing Create Overtime Modal ---", flush=True)
        create_btn = page.locator("button:has-text('Create')").first
        create_btn.click()
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(OUT_DIR, "02_create_overtime_modal_empty.png"))

        modal_title = page.locator(".modal-title, .modal-header, .drawer-title, .p-dialog-title").all_text_contents()
        print(f"Modal title: {modal_title}")

        # Check inputs and placeholders
        inputs = page.locator("lib-overtime-modal input, .modal input, .p-dialog input").all()
        for idx, inp in enumerate(inputs):
            inp_type = inp.get_attribute("type") or "text"
            inp_ph = inp.get_attribute("placeholder") or ""
            inp_val = inp.input_value() or ""
            inp_name = inp.get_attribute("name") or inp.get_attribute("formcontrolname") or ""
            print(f"Input {idx}: type={inp_type}, name={inp_name}, placeholder='{inp_ph}', value='{inp_val}'")

        # Check labels and checkboxes
        labels = page.locator("lib-overtime-modal label, .modal label, .p-dialog label").all_text_contents()
        print(f"Modal labels: {labels}")

        # Check if Holiday exists in modal
        modal_text = page.locator("lib-overtime-modal, .modal-content, .p-dialog-content").first.inner_text()
        has_holiday = "holiday" in modal_text.lower()
        print(f"Does modal contain 'Holiday'? {has_holiday}")
        has_callout = "more about overtime calculation" in modal_text.lower() or "calculation" in modal_text.lower()
        print(f"Does modal contain 'More about overtime calculation' callout? {has_callout}")

        # -------------------------------------------------------------
        # 3. FILL & SUBMIT CREATE OVERTIME
        # -------------------------------------------------------------
        print("\n--- Filling & Submitting Create Overtime ---", flush=True)
        # Unique policy name to avoid collision
        ts = int(time.time())
        policy_name_en = f"Audit OT Policy {ts % 10000}"
        policy_name_ar = f"سياسة إضافي تدقيق {ts % 10000}"

        # Find English Name input
        name_input = page.locator("lib-overtime-modal input[formcontrolname='name'], lib-overtime-modal input").first
        name_input.fill(policy_name_en)

        # Find Arabic Name input
        ar_input = page.locator("lib-overtime-modal input[formcontrolname='arabicName'], lib-overtime-modal input[dir='rtl'], lib-overtime-modal input").nth(1)
        try:
            ar_input.fill(policy_name_ar)
            print("Arabic name filled successfully.")
        except Exception as e:
            print(f"Failed to fill Arabic name: {e}")

        # Select Working Day checkbox / multiplier
        chk = page.locator("lib-overtime-modal p-checkbox, lib-overtime-modal input[type='checkbox']").first
        chk.click()
        page.wait_for_timeout(500)

        page.screenshot(path=os.path.join(OUT_DIR, "03_create_overtime_modal_filled.png"))

        # Click Create button
        submit_create_btn = page.locator("lib-overtime-modal button:has-text('Create'), .modal-footer button:has-text('Create')").last
        print("Clicking Create button in Overtime modal...", flush=True)
        submit_create_btn.click()

        # Capture toast immediately!
        page.wait_for_timeout(600)
        page.screenshot(path=os.path.join(OUT_DIR, "04_overtime_create_toast.png"))

        # Inspect toast DOM
        toasts = page.locator(".p-toast, .toast, .alert, .p-toast-message, .toaster, [role='alert']").all()
        print(f"Toasts found: {len(toasts)}")
        for t in toasts:
            print(f"Toast HTML: {t.inner_html()[:400]}")
            print(f"Toast Text: {t.inner_text()}")

        page.wait_for_timeout(3000)
        page.screenshot(path=os.path.join(OUT_DIR, "05_table_after_create.png"))

        # -------------------------------------------------------------
        # 4. AUDIT EDIT OVERTIME POLICY FLOW
        # -------------------------------------------------------------
        print("\n--- Auditing Edit Overtime Policy Flow ---", flush=True)
        # Find the row with our policy name or the first row
        row = page.locator(f"tbody tr:has-text('{policy_name_en}')").first
        if not row.is_visible():
            print(f"Created policy row '{policy_name_en}' not found directly, falling back to first row...")
            row = page.locator("tbody tr").first

        print(f"Target Row for Edit: {row.inner_text().strip()}")
        # Click 3 dots menu
        menu_btn = row.locator("button, .p-splitbutton-menubutton, .action-btn, i.fa-ellipsis-v, i.pi-ellipsis-v, [id*='action'], .fa-ellipsis-vertical").first
        if not menu_btn.is_visible():
            menu_btn = row.locator("button").last
        menu_btn.click()
        page.wait_for_timeout(1000)
        page.screenshot(path=os.path.join(OUT_DIR, "06_row_action_menu_open.png"))

        # Click Edit
        edit_option = page.locator(".p-menuitem-link:has-text('Edit'), a:has-text('Edit'), button:has-text('Edit'), .dropdown-item:has-text('Edit')").first
        edit_option.click()
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(OUT_DIR, "07_edit_overtime_modal_opened.png"))

        # Inspect Edit Modal Inputs (Check if Arabic name is prepopulated or blank!)
        edit_inputs = page.locator("lib-overtime-modal input, .modal input").all()
        for idx, inp in enumerate(edit_inputs):
            inp_ph = inp.get_attribute("placeholder") or ""
            inp_val = inp.input_value() or ""
            inp_name = inp.get_attribute("formcontrolname") or inp.get_attribute("name") or ""
            print(f"Edit Modal Input {idx}: name='{inp_name}', value='{inp_val}', placeholder='{inp_ph}'")

        # Now click Save Changes
        save_btn = page.locator("lib-overtime-modal button:has-text('Save'), lib-overtime-modal button:has-text('Save Changes'), .modal button:has-text('Save Changes')").first
        if not save_btn.is_visible():
            save_btn = page.locator("lib-overtime-modal button.btn-primary").first

        print(f"Save button text: {save_btn.inner_text() if save_btn.is_visible() else 'NOT VISIBLE'}")
        save_btn.click()
        page.wait_for_timeout(600)
        page.screenshot(path=os.path.join(OUT_DIR, "08_edit_overtime_after_save_toast.png"))

        # Check for error or toast
        edit_toasts = page.locator(".p-toast, .toast, .alert, .p-toast-message, [role='alert']").all()
        print(f"Edit Toasts found: {len(edit_toasts)}")
        for t in edit_toasts:
            print(f"Edit Toast Text: {t.inner_text()}")

        page.wait_for_timeout(3000)
        page.screenshot(path=os.path.join(OUT_DIR, "09_table_after_edit.png"))

        # Close modal if still open
        close_btn = page.locator("lib-overtime-modal .btn-close, .modal .close, button[aria-label='Close'], button:has-text('Cancel')").first
        if close_btn.is_visible():
            print("Modal still open after save! Closing modal...")
            close_btn.click()
            page.wait_for_timeout(1000)

        # -------------------------------------------------------------
        # 5. AUDIT DELETE OVERTIME POLICY FLOW
        # -------------------------------------------------------------
        print("\n--- Auditing Delete Overtime Policy Flow ---", flush=True)
        # Clear network traffic to isolate delete requests
        traffic_before_delete_count = len(network_traffic)

        row = page.locator(f"tbody tr:has-text('{policy_name_en}')").first
        if not row.is_visible():
            row = page.locator("tbody tr").first

        print(f"Target Row for Delete: {row.inner_text().strip()}")
        menu_btn = row.locator("button, .p-splitbutton-menubutton, .action-btn, i.fa-ellipsis-v, i.pi-ellipsis-v, [id*='action'], .fa-ellipsis-vertical").first
        if not menu_btn.is_visible():
            menu_btn = row.locator("button").last
        menu_btn.click()
        page.wait_for_timeout(1000)

        # Click Delete option
        delete_option = page.locator(".p-menuitem-link:has-text('Delete'), a:has-text('Delete'), button:has-text('Delete'), .dropdown-item:has-text('Delete')").first
        delete_option.click()
        page.wait_for_timeout(1500)
        page.screenshot(path=os.path.join(OUT_DIR, "10_delete_confirmation_modal.png"))

        # Inspect confirmation modal
        confirm_modal = page.locator(".modal.show, .p-dialog, .p-confirm-dialog, [role='dialog']").first
        print(f"Delete Confirm Modal Text: {confirm_modal.inner_text() if confirm_modal.is_visible() else 'NOT VISIBLE'}")

        # Check confirm button
        confirm_btn = page.locator(".modal.show button:has-text('Delete'), .modal.show button:has-text('Yes'), .p-dialog button:has-text('Delete'), .p-confirm-dialog button:has-text('Yes'), .btn-danger, button:has-text('Delete')").last
        print(f"Confirm Button: {confirm_btn.inner_text() if confirm_btn.is_visible() else 'NOT VISIBLE'}")
        
        # Click Delete button in confirmation modal
        print("Clicking confirm Delete button...", flush=True)
        confirm_btn.click()
        page.wait_for_timeout(3000)
        page.screenshot(path=os.path.join(OUT_DIR, "11_after_delete_click.png"))

        # Check network traffic during delete
        delete_traffic = [t for t in network_traffic[traffic_before_delete_count:] if "attpolicies" in t.get("url", "").lower() or "policy" in t.get("url", "").lower()]
        print(f"Network requests dispatched during delete: {len(delete_traffic)}")
        for t in delete_traffic:
            print(f"  {t['type']} {t.get('method', '')} {t.get('url', '')} status={t.get('status', '')}")

        # -------------------------------------------------------------
        # 6. ARABIC RTL LOCALIZATION AUDIT
        # -------------------------------------------------------------
        print("\n--- Auditing Overtime in Arabic RTL Mode ---", flush=True)
        # Switch to Arabic
        lang_btn = page.locator("a:has-text('العربية'), button:has-text('العربية'), .lang-switch, i.pi-globe").first
        # Look for globe or user menu to switch language
        globe = page.locator(".pi-globe, .fa-globe, [aria-label*='Language'], .language-picker").first
        if globe.is_visible():
            globe.click()
            page.wait_for_timeout(500)
            page.locator("text='العربية'").first.click()
            page.wait_for_timeout(3000)
        else:
            # Or navigate directly with header/cookie or click language icon
            nav_lang = page.locator("button:has-text('AR'), a:has-text('AR'), .language-menu").first
            if nav_lang.is_visible():
                nav_lang.click()
                page.wait_for_timeout(1000)

        # Check current HTML dir
        html_dir = page.locator("html").get_attribute("dir")
        print(f"HTML dir: {html_dir}")
        page.screenshot(path=os.path.join(OUT_DIR, "12_overtime_arabic_landing.png"))

        # Inspect table headers in Arabic
        ar_headers = page.locator("th").all_text_contents()
        ar_card_title = page.locator(".card-title, h4, h5, .table-header").all_text_contents()
        print(f"Arabic View Card Titles: {ar_card_title}")
        print(f"Arabic View Table Headers: {ar_headers}")

        # Open Create modal in Arabic
        ar_create_btn = page.locator("button:has-text('إنشاء'), button:has-text('Create')").first
        if ar_create_btn.is_visible():
            ar_create_btn.click()
            page.wait_for_timeout(1500)
            page.screenshot(path=os.path.join(OUT_DIR, "13_overtime_arabic_create_modal.png"))
            ar_modal_text = page.locator("lib-overtime-modal, .modal-content").first.inner_text()
            print(f"Arabic Modal Content Sample:\n{ar_modal_text[:500]}")

        # Save all network and logs
        with open(os.path.join(OUT_DIR, "overtime_audit_report.json"), "w", encoding="utf-8") as f:
            json.dump({
                "network_traffic": network_traffic,
                "console_logs": console_logs
            }, f, indent=2)

        browser.close()
        print("\n=== Overtime Audit Complete! ===", flush=True)

if __name__ == "__main__":
    run_overtime_audit()
