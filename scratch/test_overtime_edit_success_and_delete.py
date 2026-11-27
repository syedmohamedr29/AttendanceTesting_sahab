# -*- coding: utf-8 -*-
import os
import json
import time
from playwright.sync_api import sync_playwright

OUT_DIR = "scratch/overtime_audit_results"
os.makedirs(OUT_DIR, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1050})

    network_traffic = []
    page.on("request", lambda req: network_traffic.append({
        "time": time.time(), "type": "REQUEST", "method": req.method, "url": req.url, "post_data": req.post_data
    }) if any(k in req.url.lower() for k in ["policy", "overtime", "attpolicies"]) else None)

    page.on("response", lambda resp: network_traffic.append({
        "time": time.time(), "type": "RESPONSE", "status": resp.status, "url": resp.url
    }) if any(k in resp.url.lower() for k in ["policy", "overtime", "attpolicies"]) else None)

    print("Logging into Zoolwork...", flush=True)
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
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

    page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle")
    page.wait_for_timeout(3000)

    # -------------------------------------------------------------
    # 1. EDIT FLOW WITH MODIFIED SETTING (Change Multiplier 1.5 -> 2.0)
    # -------------------------------------------------------------
    row = page.locator("tbody tr").first
    print(f"Target Row: {row.inner_text().strip()}")
    menu_btn = row.locator("button, .p-splitbutton-menubutton, .action-btn, i.fa-ellipsis-v, i.pi-ellipsis-v, [id*='action'], .fa-ellipsis-vertical").first
    if not menu_btn.is_visible():
        menu_btn = row.locator("button").last
    menu_btn.click()
    page.wait_for_timeout(1000)

    # Click Edit
    page.locator(".p-menuitem-link:has-text('Edit'), a:has-text('Edit'), button:has-text('Edit'), .dropdown-item:has-text('Edit')").first.click()
    page.wait_for_timeout(2000)

    # Change Multiplier from 1.5 to 2.0
    inputs = page.locator("lib-overtime-modal input").all()
    print(f"Inputs in Edit modal: {len(inputs)}")
    # Input 8 is the Working Day multiplier
    if len(inputs) > 8:
        inputs[8].fill("2.0")
        page.wait_for_timeout(500)

    page.screenshot(path=os.path.join(OUT_DIR, "step_edit_modified_setting.png"))

    # Click Save Changes
    save_btn = page.locator("lib-overtime-modal button:has-text('Save Changes'), lib-overtime-modal button:has-text('Save')").first
    print(f"Clicking Save Changes with modified multiplier 2.0...", flush=True)
    save_btn.click()

    page.wait_for_timeout(600)
    page.screenshot(path=os.path.join(OUT_DIR, "step_edit_success_toast.png"))

    toasts = page.locator(".p-toast, .toast, .alert, .p-toast-message").all()
    for t in toasts:
        print(f"EDIT SUCCESS TOAST TEXT:\n'{t.inner_text().strip()}'")
        print(f"EDIT SUCCESS TOAST HTML:\n{t.inner_html()[:400]}")

    page.wait_for_timeout(3500)
    page.screenshot(path=os.path.join(OUT_DIR, "step_table_after_edit_success.png"))

    # -------------------------------------------------------------
    # 2. DELETE OVERTIME POLICY
    # -------------------------------------------------------------
    traffic_before_del = len(network_traffic)
    row = page.locator("tbody tr").first
    print(f"Target Row for Delete: {row.inner_text().strip()}")
    menu_btn = row.locator("button, .p-splitbutton-menubutton, .action-btn, i.fa-ellipsis-v, i.pi-ellipsis-v, [id*='action'], .fa-ellipsis-vertical").first
    if not menu_btn.is_visible():
        menu_btn = row.locator("button").last
    menu_btn.click()
    page.wait_for_timeout(1000)

    page.locator(".p-menuitem-link:has-text('Delete'), a:has-text('Delete'), button:has-text('Delete'), .dropdown-item:has-text('Delete')").first.click()
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(OUT_DIR, "step_delete_modal.png"))

    # Confirm Delete
    confirm_btn = page.locator(".modal.show button:has-text('Delete'), .p-dialog button:has-text('Delete'), .p-confirm-dialog button:has-text('Yes'), .btn-danger, button:has-text('Delete')").last
    print(f"Clicking Confirm Delete button: '{confirm_btn.inner_text()}'...", flush=True)
    confirm_btn.click()
    page.wait_for_timeout(3000)

    page.screenshot(path=os.path.join(OUT_DIR, "step_after_delete_click.png"))

    del_requests = [t for t in network_traffic[traffic_before_del:] if any(k in t.get("url", "").lower() for k in ["policy", "overtime", "attpolicies"])]
    print(f"Network requests dispatched during delete: {len(del_requests)}")
    for r in del_requests:
        print(f"  {r['type']} {r.get('method', '')} {r.get('url', '')} status={r.get('status', '')}")

    if len(del_requests) == 0:
        print(">>> CONFIRMED: Overtime Policy Delete is a DEAD CLICK! 0 HTTP requests dispatched!")
    else:
        print(">>> Requests were dispatched during delete.")

    # -------------------------------------------------------------
    # 3. ARABIC RTL TABLE AUDIT
    # -------------------------------------------------------------
    # Navigate to Arabic version or switch language
    # Let's inspect the page in Arabic:
    page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle")
    page.wait_for_timeout(2000)
    # Switch language via JS or UI
    page.evaluate("() => { localStorage.setItem('lang', 'ar'); localStorage.setItem('currentLanguage', 'ar'); document.cookie = 'currentLanguage=ar; path=/'; }")
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(3000)
    page.screenshot(path=os.path.join(OUT_DIR, "step_arabic_mode.png"))

    ar_card_title = page.locator(".card-title, h4, h5, .table-header").all_text_contents()
    ar_headers = page.locator("th").all_text_contents()
    print(f"Arabic Card Titles: {ar_card_title}")
    print(f"Arabic Table Headers: {ar_headers}")

    browser.close()
    print("Done!")
