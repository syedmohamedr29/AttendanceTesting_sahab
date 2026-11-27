# -*- coding: utf-8 -*-
import os
import json
from playwright.sync_api import sync_playwright

OUT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12"
os.makedirs(OUT_DIR, exist_ok=True)

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1600, "height": 950})
        
        print("Logging in...", flush=True)
        page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
        if page.locator("#AbpTenantSwitchLink").is_visible():
            page.locator("#AbpTenantSwitchLink").click()
            page.wait_for_timeout(1000)
            page.locator(".modal.show input").first.fill("Attendance")
            page.locator(".modal.show button[type='submit']").first.click()
            page.wait_for_timeout(2000)
            
        page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
        page.locator("#LoginInput_Password").fill("Admin@123")
        page.locator("button[type='submit']").click()
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(3000)
        
        # Check active company in UI
        print("Logged in. Checking company selector in navbar...", flush=True)
        # Look for company dropdown in navbar
        comp_dropdown = page.locator(".company-select, .company-dropdown, [data-test-id*='company'], .dropdown-toggle:has-text('Attendance')")
        print("Dropdown matches:", comp_dropdown.count())
        if comp_dropdown.count() > 0:
            print("Dropdown text:", comp_dropdown.first.inner_text())
            comp_dropdown.first.click()
            page.wait_for_timeout(1000)
            page.screenshot(path=os.path.join(OUT_DIR, "company_dropdown_open.png"))
            items = page.locator(".dropdown-menu.show a, .dropdown-menu.show button, .dropdown-item").all_inner_texts()
            print("Company dropdown items:", items)
            
            # Click Attendance 12
            att12 = page.locator(".dropdown-item:has-text('Attendance 12'), a:has-text('Attendance 12'), span:has-text('Attendance 12')").first
            if att12.is_visible():
                print("Clicking Attendance 12...", flush=True)
                att12.click()
                page.wait_for_timeout(3000)
                page.screenshot(path=os.path.join(OUT_DIR, "after_switched_to_att12.png"))
                print("Landed URL after switch:", page.url)
            else:
                print("Attendance 12 not found in dropdown items!")
        else:
            # Let's inspect all navbar dropdowns or buttons
            nav_buttons = [x.strip() for x in page.locator("header, nav, .navbar").locator("button, a").all_inner_texts() if x.strip()]
            print("Navbar buttons:", nav_buttons)
            
        browser.close()

if __name__ == "__main__":
    run()
