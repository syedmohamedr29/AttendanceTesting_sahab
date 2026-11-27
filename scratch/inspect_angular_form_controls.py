# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import json
import time

def inspect_form_controls():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1000})
        page = context.new_page()

        print("1. Logging in...", flush=True)
        page.goto("https://sp.dev.zoolwork.com")
        if page.locator("#AbpTenantSwitchLink").is_visible():
            page.locator("#AbpTenantSwitchLink").click()
            page.wait_for_timeout(1000)
            modal_inputs = page.locator(".modal.show input, #AbpTenantSwitchModal input").all()
            if modal_inputs:
                modal_inputs[0].fill("Attendance")
                page.locator(".modal.show button[type='submit']").first.click()
                page.wait_for_timeout(2000)

        page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
        page.locator("#LoginInput_Password").fill("Admin@123")
        page.locator("button[type='submit']:has-text('Login')").click()
        page.wait_for_timeout(5000)

        page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle", timeout=20000)
        page.wait_for_timeout(3000)

        # Open Overtime modal
        page.locator("button:has-text('Create')").first.click()
        page.wait_for_timeout(2000)

        # Inspect all form controls in Overtime modal
        controls = page.evaluate("""() => {
            const form = document.querySelector('lib-overtime-modal form, lib-overtime-modal');
            const inputs = Array.from(document.querySelectorAll('lib-overtime-modal input, lib-overtime-modal select, lib-overtime-modal button'));
            return inputs.map(el => ({
                tag: el.tagName,
                type: el.type,
                name: el.name || el.getAttribute('formcontrolname') || el.id,
                value: el.value,
                className: el.className,
                required: el.required,
                disabled: el.disabled
            }));
        }""")
        print("Overtime Form Controls:", json.dumps(controls, indent=2), flush=True)

        browser.close()

if __name__ == "__main__":
    inspect_form_controls()
