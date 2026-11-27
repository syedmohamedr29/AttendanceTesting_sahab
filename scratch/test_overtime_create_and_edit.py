# -*- coding: utf-8 -*-
"""
Audits:
1. Create Overtime Policy:
   - Check Working Day (1.5x)
   - Verify Toast message (Success vs Overtime Created Successfully, copy, icon, policy name)
2. Edit Overtime Policy:
   - Verify if Arabic name pre-populates or is empty
   - Click Save Changes
   - Check if Cit.Attendance:1505 error is triggered or if it succeeds
   - Check Edit Toast message (Overtime policy created vs Overtime Edited Successfully)
3. Delete Overtime Policy:
   - Click Delete in row menu
   - Confirm in Delete dialog
   - Check whether DELETE API is dispatched or if it is a dead click
4. Arabic RTL Mode:
   - Inspect table headers, card header, units in Arabic
"""

import os
import json
import time
from playwright.sync_api import sync_playwright

OUT_DIR = "scratch/overtime_audit"
os.makedirs(OUT_DIR, exist_ok=True)

def audit_overtime():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1050})
        page = context.new_page()

        network_traffic = []
        page.on("request", lambda req: network_traffic.append({
            "time": time.time(), "type": "REQUEST", "method": req.method, "url": req.url, "post_data": req.post_data
        }) if any(k in req.url.lower() for k in ["policy", "overtime", "attpolicies"]) else None)

        page.on("response", lambda resp: network_traffic.append({
            "time": time.time(), "type": "RESPONSE", "status": resp.status, "url": resp.url,
            "body": (resp.text()[:1500] if any(k in resp.url.lower() for k in ["policy", "overtime", "attpolicies"]) else "")
        }) if any(k in resp.url.lower() for k in ["policy", "overtime", "attpolicies"]) else None)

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

        # Select Overtime tab
        print("Selecting Overtime tab...", flush=True)
        page.locator("text='Overtime'").first.click()
        page.wait_for_timeout(1500)

        # Capture initial table
        page.screenshot(path=os.path.join(OUT_DIR, "step1_overtime_table_init.png"))
        init_rows = page.locator("tbody tr").all_text_contents()
        print(f"Initial Overtime Rows ({len(init_rows)}): {init_rows}")

        # -------------------------------------------------------------
        # TEST CREATE OVERTIME
        # -------------------------------------------------------------
        print("\n3. Testing Create Overtime Policy...", flush=True)
        page.locator("button:has-text('Create')").first.click()
        page.wait_for_timeout(2000)

        # Unique name
        ts = int(time.time())
        policy_name_en = f"Overtime Audit {ts % 10000}"
        policy_name_ar = f"سياسة إضافي تدقيق {ts % 10000}"

        # In modal:
        # Input 0: Name (en)
        # Input 1: disabled label "Arabic"
        # Input 2: Name (ar)
        inputs = page.locator("lib-overtime-modal input").all()
        print(f"Total inputs in modal: {len(inputs)}")
        inputs[0].fill(policy_name_en)
        if len(inputs) > 2:
            inputs[2].fill(policy_name_ar)

        # Check Working Day checkbox
        # Let's find checkbox by label "Working day"
        working_day_row = page.locator("lib-overtime-modal div:has-text('Working day')").last
        working_day_chk = page.locator("lib-overtime-modal p-checkbox:has-text('Working day'), lib-overtime-modal app-zw-checkbox:has-text('Working day')").first
        if not working_day_chk.is_visible():
            # Find checkbox immediately preceding or inside Working day row
            all_chks = page.locator("lib-overtime-modal p-checkbox").all()
            print(f"Checkboxes in modal: {len(all_chks)}")
            # First is buffer, second is Working day!
            if len(all_chks) > 1:
                all_chks[1].click()
        else:
            working_day_chk.click()
        page.wait_for_timeout(500)

        page.screenshot(path=os.path.join(OUT_DIR, "step2_create_modal_ready_to_submit.png"))

        # Click Create
        print("Submitting Create Overtime...", flush=True)
        create_btn = page.locator("lib-overtime-modal button:has-text('Create')").first
        create_btn.click()

        # Capture toast immediately
        page.wait_for_timeout(600)
        page.screenshot(path=os.path.join(OUT_DIR, "step3_create_overtime_toast.png"))

        # Inspect Toast
        toasts = page.locator(".p-toast, .toast, .alert, .p-toast-message").all()
        for t in toasts:
            print(f"CREATE TOAST TEXT:\n{t.inner_text()}")
            print(f"CREATE TOAST HTML:\n{t.inner_html()[:400]}")

        page.wait_for_timeout(3000)
        page.screenshot(path=os.path.join(OUT_DIR, "step4_table_after_create.png"))

        # -------------------------------------------------------------
        # TEST EDIT OVERTIME
        # -------------------------------------------------------------
        print("\n4. Testing Edit Overtime Policy...", flush=True)
        row = page.locator(f"tbody tr:has-text('{policy_name_en}')").first
        if not row.is_visible():
            print(f"Row '{policy_name_en}' not found, using first row...")
            row = page.locator("tbody tr").first

        row_text = row.inner_text()
        print(f"Row for Edit: {row_text.strip()}")

        # Click 3 dots menu
        menu_btn = row.locator("button, .p-splitbutton-menubutton, .action-btn, i.fa-ellipsis-v, i.pi-ellipsis-v, [id*='action'], .fa-ellipsis-vertical").first
        if not menu_btn.is_visible():
            menu_btn = row.locator("button").last
        menu_btn.click()
        page.wait_for_timeout(1000)

        # Click Edit
        edit_link = page.locator(".p-menuitem-link:has-text('Edit'), a:has-text('Edit'), button:has-text('Edit'), .dropdown-item:has-text('Edit')").first
        edit_link.click()
        page.wait_for_timeout(2500)

        page.screenshot(path=os.path.join(OUT_DIR, "step5_edit_modal_opened.png"))

        # Inspect Arabic field in Edit modal
        edit_inputs = page.locator("lib-overtime-modal input").all()
        en_val = edit_inputs[0].input_value() if len(edit_inputs) > 0 else ""
        ar_val = edit_inputs[2].input_value() if len(edit_inputs) > 2 else ""
        print(f"Edit Modal English Name value: '{en_val}'")
        print(f"Edit Modal Arabic Name value: '{ar_val}'")
        if not ar_val:
            print(">>> BUG CONFIRMED: Arabic name is NOT pre-populated in Edit Overtime modal! (Empty string)")

        # Click Save Changes in Edit modal
        save_btn = page.locator("lib-overtime-modal button:has-text('Save Changes'), lib-overtime-modal button:has-text('Save'), lib-overtime-modal button.p-button-primary").first
        print(f"Clicking Edit Save button: '{save_btn.inner_text()}'...", flush=True)
        save_btn.click()

        page.wait_for_timeout(600)
        page.screenshot(path=os.path.join(OUT_DIR, "step6_edit_after_save_toast.png"))

        edit_toasts = page.locator(".p-toast, .toast, .alert, .p-toast-message").all()
        for t in edit_toasts:
            print(f"EDIT TOAST TEXT:\n{t.inner_text()}")

        page.wait_for_timeout(3000)
        page.screenshot(path=os.path.join(OUT_DIR, "step7_table_after_edit.png"))

        # Close modal if still open
        close_btn = page.locator("lib-overtime-modal .btn-close, lib-overtime-modal button:has-text('Cancel')").first
        if close_btn.is_visible():
            print("Edit modal still open! Closing it...")
            close_btn.click()
            page.wait_for_timeout(1000)

        # -------------------------------------------------------------
        # TEST DELETE OVERTIME
        # -------------------------------------------------------------
        print("\n5. Testing Delete Overtime Policy...", flush=True)
        traffic_before_del = len(network_traffic)

        row = page.locator(f"tbody tr:has-text('{policy_name_en}')").first
        if not row.is_visible():
            row = page.locator("tbody tr").first

        menu_btn = row.locator("button, .p-splitbutton-menubutton, .action-btn, i.fa-ellipsis-v, i.pi-ellipsis-v, [id*='action'], .fa-ellipsis-vertical").first
        if not menu_btn.is_visible():
            menu_btn = row.locator("button").last
        menu_btn.click()
        page.wait_for_timeout(1000)

        delete_link = page.locator(".p-menuitem-link:has-text('Delete'), a:has-text('Delete'), button:has-text('Delete'), .dropdown-item:has-text('Delete')").first
        delete_link.click()
        page.wait_for_timeout(1500)

        page.screenshot(path=os.path.join(OUT_DIR, "step8_delete_modal_opened.png"))

        # Confirm delete
        confirm_btn = page.locator(".modal.show button:has-text('Delete'), .p-dialog button:has-text('Delete'), .p-confirm-dialog button:has-text('Yes'), .btn-danger, button:has-text('Delete')").last
        print(f"Clicking confirm Delete button: '{confirm_btn.inner_text()}'...", flush=True)
        confirm_btn.click()
        page.wait_for_timeout(3000)

        page.screenshot(path=os.path.join(OUT_DIR, "step9_after_delete_click.png"))

        del_traffic = [t for t in network_traffic[traffic_before_del:] if "attpolicies" in t.get("url", "").lower() or "policy" in t.get("url", "").lower()]
        print(f"Network requests dispatched during delete: {len(del_traffic)}")
        for t in del_traffic:
            print(f"  {t['type']} {t.get('method', '')} {t.get('url', '')} status={t.get('status', '')}")

        if len(del_traffic) == 0:
            print(">>> BUG CONFIRMED: Overtime Delete button is a DEAD CLICK! 0 HTTP requests dispatched!")

        # -------------------------------------------------------------
        # TEST ARABIC RTL LOCALIZATION
        # -------------------------------------------------------------
        print("\n6. Testing Arabic RTL Localization...", flush=True)
        # Look for globe
        globe = page.locator(".pi-globe, .fa-globe, [aria-label*='Language'], .language-picker, a:has-text('EN')").first
        # Or let's inspect header elements to find the language switch
        lang_elements = page.locator("header *, nav *").all()
        for el in lang_elements:
            txt = el.inner_text().strip()
            if txt in ["EN", "AR", "العربية", "English"]:
                print(f"Found language switcher element: {txt} ({el.evaluate('e => e.tagName')})")
                try:
                    el.click()
                    page.wait_for_timeout(500)
                    ar_choice = page.locator("text='العربية'").first
                    if ar_choice.is_visible():
                        ar_choice.click()
                        page.wait_for_timeout(3000)
                        break
                except Exception:
                    pass

        page.screenshot(path=os.path.join(OUT_DIR, "step10_arabic_mode_table.png"))

        with open(os.path.join(OUT_DIR, "full_audit_network_log.json"), "w", encoding="utf-8") as f:
            json.dump(network_traffic, f, indent=2)

        browser.close()
        print("\n=== Audit Finished! ===", flush=True)

if __name__ == "__main__":
    audit_overtime()
