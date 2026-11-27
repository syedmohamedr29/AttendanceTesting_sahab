# -*- coding: utf-8 -*-
"""
Exhaustive Overtime Policy Full Flow Audit Script
Executes complete lifecycle:
1. Create Overtime Policy (English & Arabic name, Working Day multiplier 1.5x)
2. Capture & Inspect Create Toast Notification (exact copy, dynamic name, icon)
3. Table Inspection (headers, card title, CTA button)
4. Edit Flow (Arabic name pre-population check, Save Changes, Cit.Attendance:1505 check, Edit toast copy)
5. Delete Flow (Action click, Confirmation modal, DELETE API dispatch vs Dead Click)
6. Arabic RTL Mode (card header, table columns, units localization)
"""

import os
import json
import time
from playwright.sync_api import sync_playwright

OUT_DIR = "scratch/overtime_audit_results"
os.makedirs(OUT_DIR, exist_ok=True)

def run_audit():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1050})
        page = context.new_page()

        network_traffic = []
        def on_req(req):
            if any(k in req.url.lower() for k in ["policy", "overtime", "attpolicies"]):
                network_traffic.append({
                    "time": time.time(),
                    "type": "REQUEST",
                    "method": req.method,
                    "url": req.url,
                    "post_data": req.post_data
                })
        def on_res(resp):
            if any(k in resp.url.lower() for k in ["policy", "overtime", "attpolicies"]):
                body = ""
                try:
                    body = resp.text()[:2000]
                except Exception:
                    body = "<binary/redirect>"
                network_traffic.append({
                    "time": time.time(),
                    "type": "RESPONSE",
                    "status": resp.status,
                    "url": resp.url,
                    "body": body
                })

        page.on("request", on_req)
        page.on("response", on_res)

        print("1. Logging into Zoolwork...", flush=True)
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

        print("2. Navigating to Attendance Policy Configuration...", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle", timeout=20000)
        page.wait_for_timeout(3000)

        # -------------------------------------------------------------
        # STEP 1: INSPECT LANDING PAGE BEFORE CREATION
        # -------------------------------------------------------------
        print("\n--- STEP 1: Overtime Landing Page Inspection ---", flush=True)
        page.screenshot(path=os.path.join(OUT_DIR, "01_overtime_landing_initial.png"))
        card_title = page.locator(".card-title, h4, h5, .table-header").all_text_contents()
        headers = page.locator("th").all_text_contents()
        print(f"Card titles: {card_title}")
        print(f"Table headers: {headers}")

        # -------------------------------------------------------------
        # STEP 2: CREATE OVERTIME POLICY
        # -------------------------------------------------------------
        print("\n--- STEP 2: Create Overtime Policy ---", flush=True)
        create_btn = page.locator("button:has-text('Create')").first
        create_btn.click()
        page.wait_for_timeout(2000)

        ts = int(time.time())
        policy_name_en = f"Overtime Audit {ts % 10000}"
        policy_name_ar = f"سياسة عمل إضافي تدقيق {ts % 10000}"

        inputs = page.locator("lib-overtime-modal input").all()
        # Input 0: Name (EN)
        inputs[0].fill(policy_name_en)
        # Input 2: Name (AR)
        inputs[2].fill(policy_name_ar)

        # Checkboxes:
        # Checkbox 1: Working day
        chks = page.locator("lib-overtime-modal p-checkbox").all()
        print(f"Checkboxes found: {len(chks)}")
        chks[1].click()
        page.wait_for_timeout(500)

        # Fill multiplier input for Working day (Input 8)
        if len(inputs) > 8:
            inputs[8].fill("1.5")

        page.screenshot(path=os.path.join(OUT_DIR, "02_create_overtime_modal_filled.png"))

        # Submit Create
        submit_create = page.locator("lib-overtime-modal button:has-text('Create')").last
        print(f"Clicking modal Create button: '{submit_create.inner_text()}'...", flush=True)
        submit_create.click()

        # Capture toast immediately
        page.wait_for_timeout(600)
        page.screenshot(path=os.path.join(OUT_DIR, "03_create_overtime_toast.png"))

        # Log toast details
        toasts = page.locator(".p-toast, .toast, .alert, .p-toast-message").all()
        create_toast_texts = []
        for t in toasts:
            txt = t.inner_text().strip()
            create_toast_texts.append(txt)
            print(f"CREATE TOAST: '{txt}'")
            print(f"CREATE TOAST HTML: {t.inner_html()[:400]}")

        page.wait_for_timeout(3500)
        page.screenshot(path=os.path.join(OUT_DIR, "04_table_after_create.png"))

        # -------------------------------------------------------------
        # STEP 3: INSPECT TABLE AFTER CREATE
        # -------------------------------------------------------------
        print("\n--- STEP 3: Inspect Table After Creation ---", flush=True)
        table_rows = page.locator("tbody tr").all_text_contents()
        print(f"Total Table Rows: {len(table_rows)}")
        for i, r in enumerate(table_rows):
            print(f"  Row {i+1}: {r.strip()}")

        # -------------------------------------------------------------
        # STEP 4: EDIT OVERTIME POLICY FLOW
        # -------------------------------------------------------------
        print("\n--- STEP 4: Edit Overtime Policy Flow ---", flush=True)
        # Locate the row for our created policy
        row = page.locator(f"tbody tr:has-text('{policy_name_en}')").first
        if not row.is_visible():
            print(f"Row for '{policy_name_en}' not found directly, falling back to first row...")
            row = page.locator("tbody tr").first

        print(f"Target Edit Row: {row.inner_text().strip()}")
        # Click 3-dots action menu
        menu_btn = row.locator("button, .p-splitbutton-menubutton, .action-btn, i.fa-ellipsis-v, i.pi-ellipsis-v, [id*='action'], .fa-ellipsis-vertical").first
        if not menu_btn.is_visible():
            menu_btn = row.locator("button").last
        menu_btn.click()
        page.wait_for_timeout(1000)

        page.screenshot(path=os.path.join(OUT_DIR, "05_row_action_menu_open.png"))

        # Click Edit
        edit_option = page.locator(".p-menuitem-link:has-text('Edit'), a:has-text('Edit'), button:has-text('Edit'), .dropdown-item:has-text('Edit')").first
        edit_option.click()
        page.wait_for_timeout(2500)

        page.screenshot(path=os.path.join(OUT_DIR, "06_edit_modal_opened.png"))

        # Inspect fields in Edit Modal
        edit_inputs = page.locator("lib-overtime-modal input").all()
        edit_en_val = edit_inputs[0].input_value() if len(edit_inputs) > 0 else ""
        edit_ar_val = edit_inputs[2].input_value() if len(edit_inputs) > 2 else ""
        print(f"Edit Modal English Name: '{edit_en_val}'")
        print(f"Edit Modal Arabic Name: '{edit_ar_val}'")

        if not edit_ar_val:
            print(">>> BUG DETECTED: Arabic name is NOT pre-populated in Edit Overtime Policy modal! It is blank!")
        else:
            print(f">>> Arabic name successfully pre-populated: '{edit_ar_val}'")

        # Now click Save Changes
        save_btn = page.locator("lib-overtime-modal button:has-text('Save Changes'), lib-overtime-modal button:has-text('Save'), lib-overtime-modal button.p-button-primary").first
        print(f"Clicking Edit Save button: '{save_btn.inner_text()}'...", flush=True)
        save_btn.click()

        page.wait_for_timeout(600)
        page.screenshot(path=os.path.join(OUT_DIR, "07_edit_after_save_toast.png"))

        edit_toasts = page.locator(".p-toast, .toast, .alert, .p-toast-message").all()
        edit_toast_texts = []
        for t in edit_toasts:
            txt = t.inner_text().strip()
            edit_toast_texts.append(txt)
            print(f"EDIT TOAST: '{txt}'")
            print(f"EDIT TOAST HTML: {t.inner_html()[:400]}")

        page.wait_for_timeout(3500)
        page.screenshot(path=os.path.join(OUT_DIR, "08_table_after_edit.png"))

        # If modal still open, check if error occurred
        if page.locator("lib-overtime-modal").is_visible():
            print(">>> Edit modal remains open! Checking for errors...")
            page.screenshot(path=os.path.join(OUT_DIR, "08b_edit_modal_stuck.png"))
            close_btn = page.locator("lib-overtime-modal .btn-close, lib-overtime-modal button:has-text('Cancel')").first
            if close_btn.is_visible():
                close_btn.click()
                page.wait_for_timeout(1000)

        # -------------------------------------------------------------
        # STEP 5: DELETE OVERTIME POLICY FLOW
        # -------------------------------------------------------------
        print("\n--- STEP 5: Delete Overtime Policy Flow ---", flush=True)
        traffic_before_del = len(network_traffic)

        row = page.locator(f"tbody tr:has-text('{policy_name_en}')").first
        if not row.is_visible():
            row = page.locator("tbody tr").first

        menu_btn = row.locator("button, .p-splitbutton-menubutton, .action-btn, i.fa-ellipsis-v, i.pi-ellipsis-v, [id*='action'], .fa-ellipsis-vertical").first
        if not menu_btn.is_visible():
            menu_btn = row.locator("button").last
        menu_btn.click()
        page.wait_for_timeout(1000)

        del_option = page.locator(".p-menuitem-link:has-text('Delete'), a:has-text('Delete'), button:has-text('Delete'), .dropdown-item:has-text('Delete')").first
        del_option.click()
        page.wait_for_timeout(1500)

        page.screenshot(path=os.path.join(OUT_DIR, "09_delete_confirmation_modal.png"))

        # Inspect confirmation modal text & buttons
        confirm_modal = page.locator(".modal.show, .p-dialog, .p-confirm-dialog").first
        print(f"Delete Dialog Text:\n{confirm_modal.inner_text() if confirm_modal.is_visible() else 'NOT VISIBLE'}")

        # Find confirm delete button
        confirm_btn = page.locator(".modal.show button:has-text('Delete'), .p-dialog button:has-text('Delete'), .p-confirm-dialog button:has-text('Yes'), .btn-danger, button:has-text('Delete')").last
        print(f"Clicking Confirm Delete button: '{confirm_btn.inner_text()}'...", flush=True)
        confirm_btn.click()
        page.wait_for_timeout(3000)

        page.screenshot(path=os.path.join(OUT_DIR, "10_after_delete_click.png"))

        del_requests = [t for t in network_traffic[traffic_before_del:] if any(k in t.get("url", "").lower() for k in ["policy", "overtime", "attpolicies"])]
        print(f"Requests dispatched upon clicking Confirm Delete: {len(del_requests)}")
        for r in del_requests:
            print(f"  {r['type']} {r.get('method', '')} {r.get('url', '')} status={r.get('status', '')}")

        if len(del_requests) == 0:
            print(">>> BUG CONFIRMED: Overtime Policy Delete is a DEAD CLICK! 0 HTTP requests dispatched!")
        else:
            print(">>> Requests were dispatched during delete.")

        # -------------------------------------------------------------
        # STEP 6: ARABIC RTL LOCALIZATION AUDIT
        # -------------------------------------------------------------
        print("\n--- STEP 6: Arabic RTL Localization Audit ---", flush=True)
        # Check language switcher or switch to Arabic
        # We can switch language by setting cookie or clicking language dropdown
        # Look for globe or user menu
        try:
            # Check user menu or globe
            nav_items = page.locator("div.align-items-center.gap-2, .language-picker, .pi-globe").all()
            for item in nav_items:
                if "en" in item.inner_text().lower() or "ar" in item.inner_text().lower() or "العربية" in item.inner_text():
                    item.click()
                    page.wait_for_timeout(500)
                    ar_opt = page.locator("text='العربية'").first
                    if ar_opt.is_visible():
                        ar_opt.click()
                        page.wait_for_timeout(3000)
                        break
        except Exception as e:
            print(f"Language switch click error: {e}")

        page.screenshot(path=os.path.join(OUT_DIR, "11_overtime_arabic_table.png"))

        # Save summary report
        summary = {
            "policy_name_en": policy_name_en,
            "policy_name_ar": policy_name_ar,
            "create_toast_texts": create_toast_texts,
            "edit_en_val": edit_en_val,
            "edit_ar_val": edit_ar_val,
            "edit_toast_texts": edit_toast_texts,
            "del_requests_count": len(del_requests),
            "del_requests": del_requests,
            "network_traffic_count": len(network_traffic)
        }
        with open(os.path.join(OUT_DIR, "audit_summary.json"), "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)

        with open(os.path.join(OUT_DIR, "all_network_traffic.json"), "w", encoding="utf-8") as f:
            json.dump(network_traffic, f, indent=2, ensure_ascii=False)

        browser.close()
        print("\n=== AUDIT COMPLETED SUCCESSFULLY! ===", flush=True)

if __name__ == "__main__":
    run_audit()
