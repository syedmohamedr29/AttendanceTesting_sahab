# -*- coding: utf-8 -*-
import sys
import time
from playwright.sync_api import sync_playwright

print("=== Starting Playwright UI Login Test ===")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(viewport={"width": 1440, "height": 900})
    page = context.new_page()

    try:
        url = "https://sp.dev.zoolwork.com"
        print(f"1. Navigating to {url}...")
        page.goto(url, wait_until="networkidle", timeout=30000)
        print("Initial URL:", page.url)

        # Step 2: Check for tenant switch link
        tenant_link = page.locator("#AbpTenantSwitchLink")
        if tenant_link.is_visible():
            print("Found #AbpTenantSwitchLink, clicking it...")
            tenant_link.click()
            page.wait_for_timeout(1000)

            # Dump visible inputs or modal content
            print("Looking for tenant modal inputs...")
            modal_inputs = page.locator(".modal.show input, #AbpTenantSwitchModal input, input[name*='Tenant'], input[id*='Tenant'], input[id*='Input_Name']").all()
            print(f"Found {len(modal_inputs)} modal input candidates.")
            
            tenant_input = None
            if modal_inputs:
                tenant_input = modal_inputs[0]
            else:
                # search for any newly visible text input
                for inp in page.locator("input[type='text']:visible").all():
                    val = inp.get_attribute("id") or inp.get_attribute("name") or ""
                    print("Visible text input:", val)
                    if "tenant" in val.lower() or "name" in val.lower():
                        tenant_input = inp
                        break

            if tenant_input:
                print("Filling tenant input with 'Attendance'...")
                tenant_input.fill("Attendance")
                
                # Find Save / Submit button in modal
                save_btn = page.locator(".modal.show button[type='submit'], .modal.show button:has-text('Save'), button:has-text('Save')").first
                if save_btn.is_visible():
                    print("Clicking modal Save button...")
                    save_btn.click()
                else:
                    print("Pressing Enter in tenant input...")
                    tenant_input.press("Enter")
                
                page.wait_for_timeout(2000)
                print("Tenant set. Current page URL:", page.url)
            else:
                print("WARNING: Could not find specific tenant input inside modal!")
                # Take screenshot of the open modal
                page.screenshot(path="scratch/ui_modal_state.png")

        # Step 3: Fill credentials
        print("Filling credentials...")
        page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
        page.locator("#LoginInput_Password").fill("Admin@123")

        page.screenshot(path="scratch/ui_ready_to_login.png")
        print("Saved scratch/ui_ready_to_login.png")

        # Step 4: Click Login
        print("Submitting login form...")
        page.locator("button[type='submit']:has-text('Login')").click()

        # Step 5: Wait for navigation away from auth server
        print("Waiting for redirection back to sp.dev.zoolwork.com...")
        try:
            page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=25000)
            print("Successfully redirected! New URL:", page.url)
        except Exception as ex:
            print("Wait for URL timed out or failed:", ex)
            print("Current URL:", page.url)

        # Wait for page to settle
        page.wait_for_timeout(5000)
        page.screenshot(path="scratch/ui_dashboard_post_login.png")
        print("Saved scratch/ui_dashboard_post_login.png")

        print("Final Title:", page.title())
        print("Final URL:", page.url)

        # Check for company selector or menu items
        print("Inspecting page contents...")
        body_text = page.locator("body").inner_text()
        print("Page text snippet (first 500 chars):")
        print(body_text[:500])

    except Exception as e:
        print("ERROR during script execution:", e)
        page.screenshot(path="scratch/ui_error.png")
    finally:
        browser.close()
        print("Browser closed.")
