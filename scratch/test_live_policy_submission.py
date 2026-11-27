# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import json
import time

def test_policy_submission():
    out_dir = "scratch/portal_policy"
    os.makedirs(out_dir, exist_ok=True)
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1000})
        page = context.new_page()

        network_traffic = []
        page.on("request", lambda req: network_traffic.append({
            "type": "REQUEST", "method": req.method, "url": req.url, "post_data": req.post_data
        }) if any(k in req.url.lower() for k in ["policy", "overtime", "grace", "break", "attpolicies"]) else None)

        page.on("response", lambda resp: network_traffic.append({
            "type": "RESPONSE", "status": resp.status, "url": resp.url
        }) if any(k in resp.url.lower() for k in ["policy", "overtime", "grace", "break", "attpolicies"]) else None)

        console_logs = []
        page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))

        print("1. Logging in...", flush=True)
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

        print("Logged in. Navigating directly to /attendance/Configuration/policy...", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle", timeout=20000)
        page.wait_for_timeout(3000)

        # ---------------------------------------------
        # TEST 1: SUBMIT OVERTIME POLICY
        # ---------------------------------------------
        print("\n--- Submitting Overtime Policy ---", flush=True)
        page.locator("button:has-text('Create')").first.click()
        page.wait_for_timeout(2000)

        # Fill Policy Name
        name_input = page.locator("lib-overtime-modal input").first
        name_input.fill("Standard Overtime Policy")

        # Select Working Day checkbox
        working_day_chk = page.locator("lib-overtime-modal p-checkbox, lib-overtime-modal input[type='checkbox']").first
        working_day_chk.click()
        page.wait_for_timeout(500)

        page.screenshot(path=os.path.join(out_dir, "overtime_filled_before_submit.png"))

        # Click Create/Submit in modal
        submit_btn = page.locator("lib-overtime-modal button:has-text('Create')").last
        print("Clicking Create button in Overtime modal...", flush=True)
        submit_btn.click()
        page.wait_for_timeout(4000)
        page.screenshot(path=os.path.join(out_dir, "overtime_after_submit.png"))

        with open(os.path.join(out_dir, "submission_network_traffic.json"), "w", encoding="utf-8") as f:
            json.dump({
                "network_traffic": network_traffic,
                "console_logs": console_logs
            }, f, indent=2)

        browser.close()
        print("Finished test_policy_submission!", flush=True)

if __name__ == "__main__":
    test_policy_submission()
