# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import json
import time

def inspect_policy_dom():
    os.makedirs("scratch/portal_policy", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1000})
        page = context.new_page()

        console_logs = []
        page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))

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

        print("2. Navigating to Policy page...", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle", timeout=20000)
        page.wait_for_timeout(3000)

        # Inspect Overtime tab elements in detail
        print("Inspecting Overtime tab empty state...", flush=True)
        btn = page.locator("button:has-text('Create')").first
        print("Create Button Tag:", btn.evaluate("e => e.tagName"), flush=True)
        print("Create Button Attributes:", btn.evaluate("""e => {
            const attrs = {};
            for (let a of e.attributes) { attrs[a.name] = a.value; }
            return attrs;
        }"""), flush=True)
        print("Create Button parent HTML:", btn.evaluate("e => e.parentElement.outerHTML"), flush=True)

        # Check all event listeners or click action
        print("Clicking Create button and checking for DOM changes or modals...", flush=True)
        # Snapshot DOM before
        dom_before = page.content()
        btn.click()
        page.wait_for_timeout(3000)
        dom_after = page.content()

        print("DOM length before click:", len(dom_before), "| after click:", len(dom_after), flush=True)
        if dom_before == dom_after:
            print("CRITICAL FINDING: DOM did not change at all after clicking Create button! (Dead Click)", flush=True)
        else:
            print("DOM changed! Checking differences...", flush=True)

        # Check if any dialog, modal, slideover or form appeared
        modals = page.locator(".modal, [role='dialog'], form, app-overtime, app-policy-form, .p-dialog, .drawer, .slideover").all()
        print(f"Found {len(modals)} candidate dialog/form elements.", flush=True)
        for m in modals:
            print("Modal element:", m.evaluate("e => e.className"), "visible:", m.is_visible(), flush=True)

        # Check Grace Period tab
        print("\nSwitching to Grace Period tab...", flush=True)
        page.locator("text='Grace Period'").first.click()
        page.wait_for_timeout(2000)
        btn_grace = page.locator("button:has-text('Create')").first
        print("Grace Create Button Attributes:", btn_grace.evaluate("""e => {
            const attrs = {};
            for (let a of e.attributes) { attrs[a.name] = a.value; }
            return attrs;
        }"""), flush=True)
        dom_before_g = page.content()
        btn_grace.click()
        page.wait_for_timeout(3000)
        dom_after_g = page.content()
        print("Grace DOM length before:", len(dom_before_g), "| after:", len(dom_after_g), flush=True)

        # Check Break tab
        print("\nSwitching to Break tab...", flush=True)
        page.locator("text='Break'").first.click()
        page.wait_for_timeout(2000)
        btn_break = page.locator("button:has-text('Create')").first
        print("Break Create Button Attributes:", btn_break.evaluate("""e => {
            const attrs = {};
            for (let a of e.attributes) { attrs[a.name] = a.value; }
            return attrs;
        }"""), flush=True)
        dom_before_b = page.content()
        btn_break.click()
        page.wait_for_timeout(3000)
        dom_after_b = page.content()
        print("Break DOM length before:", len(dom_before_b), "| after:", len(dom_after_b), flush=True)

        with open("scratch/portal_policy/dom_inspection.json", "w", encoding="utf-8") as f:
            json.dump({
                "console_logs": console_logs
            }, f, indent=2)

        browser.close()

if __name__ == "__main__":
    inspect_policy_dom()
