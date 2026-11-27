# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import json
import time

def inspect_all_3_modals():
    out_dir = "scratch/portal_policy"
    os.makedirs(out_dir, exist_ok=True)
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1000})
        page = context.new_page()

        print("1. Navigating and logging in...", flush=True)
        page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle", timeout=45000)

        # Tenant switch
        tenant_link = page.locator("#AbpTenantSwitchLink")
        if tenant_link.is_visible():
            tenant_link.click()
            page.wait_for_timeout(1000)
            modal_inputs = page.locator(".modal.show input, #AbpTenantSwitchModal input").all()
            if modal_inputs:
                modal_inputs[0].fill("Attendance")
                page.locator(".modal.show button[type='submit'], .modal.show button:has-text('Save')").first.click()
                page.wait_for_timeout(2000)

        # Login
        if page.locator("#LoginInput_UserNameOrEmailAddress").is_visible():
            page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
            page.locator("#LoginInput_Password").fill("Admin@123")
            page.locator("button[type='submit']:has-text('Login')").click()
            page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=30000)
            page.wait_for_timeout(5000)

        # Navigate to /attendance/Configuration/policy
        print("2. Navigating to /attendance/Configuration/policy...", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle", timeout=20000)
        page.wait_for_timeout(3000)

        results = {}

        # ==========================================
        # 1. OVERTIME POLICY MODAL
        # ==========================================
        print("\n=== [TAB 1] OVERTIME POLICY ===", flush=True)
        page.screenshot(path=os.path.join(out_dir, "actual_overtime_landing.png"))
        
        create_ot_btn = page.locator("button:has-text('Create')").first
        create_ot_btn.click()
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(out_dir, "actual_overtime_modal_open.png"))

        # Inspect Overtime Modal Content
        ot_modal = page.locator("lib-overtime-modal, .p-dialog").first
        ot_html = ot_modal.inner_html() if ot_modal.is_visible() else "NOT_FOUND"
        ot_text = ot_modal.inner_text() if ot_modal.is_visible() else ""
        print("Overtime Modal Text:\n", ot_text, flush=True)

        # Try submitting empty form to trigger validation
        ot_submit_btn = ot_modal.locator("button[type='submit'], button:has-text('Save'), button:has-text('Submit'), button:has-text('Create')").last
        if ot_submit_btn.is_visible():
            print("Clicking Overtime modal Submit to trigger validations...", flush=True)
            ot_submit_btn.click()
            page.wait_for_timeout(1000)
            page.screenshot(path=os.path.join(out_dir, "actual_overtime_modal_validation.png"))

        # Close Overtime Modal
        ot_close = ot_modal.locator(".p-dialog-header-close, button:has-text('Cancel')").first
        if ot_close.is_visible():
            ot_close.click()
            page.wait_for_timeout(1500)

        results["overtime"] = {"text": ot_text}

        # ==========================================
        # 2. GRACE PERIOD POLICY MODAL
        # ==========================================
        print("\n=== [TAB 2] GRACE PERIOD POLICY ===", flush=True)
        page.locator("text='Grace Period'").first.click()
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(out_dir, "actual_grace_landing.png"))

        create_gp_btn = page.locator("button:has-text('Create')").first
        create_gp_btn.click()
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(out_dir, "actual_grace_modal_open.png"))

        gp_modal = page.locator("lib-grace-period-modal, .p-dialog").first
        gp_text = gp_modal.inner_text() if gp_modal.is_visible() else ""
        print("Grace Period Modal Text:\n", gp_text, flush=True)

        # Trigger validations
        gp_submit_btn = gp_modal.locator("button[type='submit'], button:has-text('Save'), button:has-text('Submit'), button:has-text('Create')").last
        if gp_submit_btn.is_visible():
            print("Clicking Grace modal Submit to trigger validations...", flush=True)
            gp_submit_btn.click()
            page.wait_for_timeout(1000)
            page.screenshot(path=os.path.join(out_dir, "actual_grace_modal_validation.png"))

        # Close Grace Modal
        gp_close = gp_modal.locator(".p-dialog-header-close, button:has-text('Cancel')").first
        if gp_close.is_visible():
            gp_close.click()
            page.wait_for_timeout(1500)

        results["grace_period"] = {"text": gp_text}

        # ==========================================
        # 3. BREAK POLICY MODAL
        # ==========================================
        print("\n=== [TAB 3] BREAK POLICY ===", flush=True)
        page.locator("text='Break'").first.click()
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(out_dir, "actual_break_landing.png"))

        create_br_btn = page.locator("button:has-text('Create')").first
        create_br_btn.click()
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(out_dir, "actual_break_modal_open.png"))

        br_modal = page.locator("lib-break-modal, .p-dialog").first
        br_text = br_modal.inner_text() if br_modal.is_visible() else ""
        print("Break Modal Text:\n", br_text, flush=True)

        # Trigger validations
        br_submit_btn = br_modal.locator("button[type='submit'], button:has-text('Save'), button:has-text('Submit'), button:has-text('Create')").last
        if br_submit_btn.is_visible():
            print("Clicking Break modal Submit to trigger validations...", flush=True)
            br_submit_btn.click()
            page.wait_for_timeout(1000)
            page.screenshot(path=os.path.join(out_dir, "actual_break_modal_validation.png"))

        # Close Break Modal
        br_close = br_modal.locator(".p-dialog-header-close, button:has-text('Cancel')").first
        if br_close.is_visible():
            br_close.click()
            page.wait_for_timeout(1500)

        results["break"] = {"text": br_text}

        with open(os.path.join(out_dir, "all_3_modals_summary.json"), "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2)

        browser.close()
        print("\nSuccessfully inspected all 3 modals on live portal!", flush=True)

if __name__ == "__main__":
    inspect_all_3_modals()
