# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import time

def inspect_live_portal():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1000})
        page = context.new_page()

        print("1. Navigating to portal...")
        page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle", timeout=45000)
        
        # Switch tenant if needed
        tenant_link = page.locator("#AbpTenantSwitchLink")
        if tenant_link.is_visible():
            print("Switching tenant to Attendance...")
            tenant_link.click()
            page.wait_for_timeout(1000)
            modal_inputs = page.locator(".modal.show input, #AbpTenantSwitchModal input").all()
            if modal_inputs:
                modal_inputs[0].fill("Attendance")
                page.locator(".modal.show button[type='submit'], .modal.show button:has-text('Save')").first.click()
                page.wait_for_timeout(2000)

        # Login
        print("Logging in...")
        if page.locator("#LoginInput_UserNameOrEmailAddress").is_visible():
            page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
            page.locator("#LoginInput_Password").fill("Admin@123")
            page.locator("button[type='submit']:has-text('Login')").click()
            page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=30000)
            page.wait_for_timeout(5000)

        print("Logged in. Current URL:", page.url)
        os.makedirs("scratch/portal_policy", exist_ok=True)
        page.screenshot(path="scratch/portal_policy/dashboard.png")

        # Let's inspect all sidebar navigation links
        links = page.locator("a, button, [role='button']").all()
        print(f"Found {len(links)} links/buttons.")
        nav_texts = []
        for l in links:
            t = l.inner_text().strip()
            href = l.get_attribute("href") or ""
            if t or href:
                nav_texts.append(f"{t} -> {href}")
        with open("scratch/portal_policy/all_links.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(nav_texts))

        # Check Configuration menu
        config_menu = page.locator("text='Configuration'").first
        if config_menu.is_visible():
            print("Clicking Configuration menu...")
            config_menu.click()
            page.wait_for_timeout(2000)
            page.screenshot(path="scratch/portal_policy/configuration_expanded.png")

        # Look specifically for Policy, Attendance Policy, Overtime, Grace, Break
        for keyword in ["Policy", "Policies", "Attendance Policy", "Overtime", "Grace", "Break", "Rules"]:
            elem = page.locator(f"text='{keyword}'").first
            print(f"Checking '{keyword}': visible={elem.is_visible()}")

        # Let's check direct URLs
        direct_urls = [
            "https://sp.dev.zoolwork.com/attendance/Configuration/policy",
            "https://sp.dev.zoolwork.com/attendance/Configuration/policies",
            "https://sp.dev.zoolwork.com/attendance/Configuration/attendance-policy",
            "https://sp.dev.zoolwork.com/attendance/Policies",
            "https://sp.dev.zoolwork.com/attendance/Policy",
            "https://sp.dev.zoolwork.com/attendance/AttendancePolicy",
            "https://sp.dev.zoolwork.com/attendance/Configuration"
        ]
        for du in direct_urls:
            print(f"Navigating to {du}...")
            page.goto(du, wait_until="networkidle", timeout=15000)
            page.wait_for_timeout(2000)
            print(f"Landed on: {page.url} | Title: {page.title()}")
            clean_name = du.split("/")[-1]
            page.screenshot(path=f"scratch/portal_policy/{clean_name}.png")

        browser.close()

if __name__ == "__main__":
    inspect_live_portal()
