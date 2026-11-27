# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import json
import time

def inspect_all_policies_live():
    os.makedirs("scratch/portal_policy", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1000})
        page = context.new_page()

        console_logs = []
        page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))
        
        failed_requests = []
        page.on("requestfailed", lambda req: failed_requests.append(f"FAILED: {req.method} {req.url} - {req.failure}"))
        page.on("response", lambda resp: failed_requests.append(f"HTTP {resp.status}: {resp.request.method} {resp.url}") if resp.status >= 400 else None)

        print("1. Navigating to portal...", flush=True)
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
        print("2. Navigating to Policy page...", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle", timeout=20000)
        page.wait_for_timeout(3000)

        # ====== 1. OVERTIME TAB ======
        print("\n--- 1. OVERTIME TAB ---", flush=True)
        page.screenshot(path="scratch/portal_policy/tab1_overtime_landing.png")
        
        # Click Create button
        create_btn = page.locator("button:has-text('Create'), a:has-text('Create')").first
        if create_btn.is_visible():
            print("Clicking Create Overtime Policy button...", flush=True)
            create_btn.click()
            page.wait_for_timeout(3000)
            page.screenshot(path="scratch/portal_policy/tab1_overtime_create_view.png")
            print("Overtime Create URL:", page.url, flush=True)
            print("Overtime Create Title:", page.title(), flush=True)
            
            # Dump all visible inputs and buttons
            inputs = page.locator("input, select, textarea, [role='switch'], button").all()
            print(f"Found {len(inputs)} interactive elements in Overtime Create form:", flush=True)
            for idx, el in enumerate(inputs[:25]):
                try:
                    tag = el.evaluate("e => e.tagName")
                    t = el.inner_text().strip().replace("\n", " ") if tag == "BUTTON" else el.get_attribute("placeholder") or el.get_attribute("name") or el.get_attribute("id") or ""
                    print(f"  [{idx}] <{tag}> {t}", flush=True)
                except:
                    pass

        # Return to Policy page
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle", timeout=20000)
        page.wait_for_timeout(2000)

        # ====== 2. GRACE PERIOD TAB ======
        print("\n--- 2. GRACE PERIOD TAB ---", flush=True)
        grace_tab = page.locator("text='Grace Period'").first
        if grace_tab.is_visible():
            print("Clicking Grace Period tab...", flush=True)
            grace_tab.click()
            page.wait_for_timeout(2000)
            page.screenshot(path="scratch/portal_policy/tab2_grace_landing.png")

            create_grace_btn = page.locator("button:has-text('Create'), a:has-text('Create')").first
            if create_grace_btn.is_visible():
                print("Clicking Create Grace Period button...", flush=True)
                create_grace_btn.click()
                page.wait_for_timeout(3000)
                page.screenshot(path="scratch/portal_policy/tab2_grace_create_view.png")
                print("Grace Create URL:", page.url, flush=True)

                inputs_grace = page.locator("input, select, textarea, [role='switch'], button").all()
                print(f"Found {len(inputs_grace)} interactive elements in Grace Period Create form:", flush=True)
                for idx, el in enumerate(inputs_grace[:25]):
                    try:
                        tag = el.evaluate("e => e.tagName")
                        t = el.inner_text().strip().replace("\n", " ") if tag == "BUTTON" else el.get_attribute("placeholder") or el.get_attribute("name") or el.get_attribute("id") or ""
                        print(f"  [{idx}] <{tag}> {t}", flush=True)
                    except:
                        pass

        # Return to Policy page
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle", timeout=20000)
        page.wait_for_timeout(2000)

        # ====== 3. BREAK TAB ======
        print("\n--- 3. BREAK TAB ---", flush=True)
        break_tab = page.locator("text='Break'").first
        if break_tab.is_visible():
            print("Clicking Break tab...", flush=True)
            break_tab.click()
            page.wait_for_timeout(2000)
            page.screenshot(path="scratch/portal_policy/tab3_break_landing.png")

            create_break_btn = page.locator("button:has-text('Create'), a:has-text('Create')").first
            if create_break_btn.is_visible():
                print("Clicking Create Break button...", flush=True)
                create_break_btn.click()
                page.wait_for_timeout(3000)
                page.screenshot(path="scratch/portal_policy/tab3_break_create_view.png")
                print("Break Create URL:", page.url, flush=True)

                inputs_break = page.locator("input, select, textarea, [role='switch'], button").all()
                print(f"Found {len(inputs_break)} interactive elements in Break Create form:", flush=True)
                for idx, el in enumerate(inputs_break[:25]):
                    try:
                        tag = el.evaluate("e => e.tagName")
                        t = el.inner_text().strip().replace("\n", " ") if tag == "BUTTON" else el.get_attribute("placeholder") or el.get_attribute("name") or el.get_attribute("id") or ""
                        print(f"  [{idx}] <{tag}> {t}", flush=True)
                    except:
                        pass

        with open("scratch/portal_policy/all_policies_inspection.json", "w", encoding="utf-8") as f:
            json.dump({
                "console_logs": console_logs,
                "failed_requests": failed_requests
            }, f, indent=2)

        browser.close()
        print("\nFinished inspecting all 3 live policy tabs!", flush=True)

if __name__ == "__main__":
    inspect_all_policies_live()
