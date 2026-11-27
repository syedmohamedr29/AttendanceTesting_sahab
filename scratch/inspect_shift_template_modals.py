# -*- coding: utf-8 -*-
import os
import json
from playwright.sync_api import sync_playwright

def inspect():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1600, "height": 950})
        
        # 1. Login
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
        
        # 2. Switch to Attendance 12
        page.locator("text='Attendance 1'").first.click()
        page.wait_for_timeout(1000)
        page.locator("text='Attendance 12'").first.click()
        page.wait_for_timeout(3000)
        page.reload(wait_until="networkidle")
        page.wait_for_timeout(3000)
        
        # 3. Test ShiftsRotation -> Templates
        print("\n--- Testing /attendance/ShiftsRotation -> Templates ---")
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation", wait_until="networkidle")
        page.wait_for_timeout(3000)
        
        # Find Templates tab
        tabs = page.locator("a[role='tab'], button[role='tab'], .p-tabview-nav-link, li[role='presentation']").all()
        for t in tabs:
            if "template" in t.inner_text().lower():
                print("Clicking tab:", t.inner_text().strip())
                t.click()
                page.wait_for_timeout(2000)
                break
                
        # Find "Add Regular Shift"
        add_btn = page.locator("button:has-text('Add Regular Shift'), button:has-text('Regular Shift')").first
        if add_btn.is_visible():
            print("Found Add Regular Shift button! Clicking it...")
            add_btn.click()
            page.wait_for_timeout(3000)
            page.screenshot(path="d:/Code/Attendance Testing/scratch/shifts_rotation_add_shift_dialog.png")
            print("Screenshot saved to shifts_rotation_add_shift_dialog.png")
            
            # Inspect dialog DOM
            dialog = page.locator(".modal.show, p-dialog, .p-dialog, [role='dialog'], form")
            print("Dialog visible:", dialog.count())
            if dialog.count() > 0:
                print("Dialog HTML / text snippet:")
                print(dialog.first.inner_text()[:1000])
        else:
            print("Add Regular Shift button not visible!")
            
        # 4. Test /organization/company-schedule/work-schedule
        print("\n--- Testing /organization/company-schedule/work-schedule ---")
        page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule", wait_until="networkidle")
        page.wait_for_timeout(3000)
        page.screenshot(path="d:/Code/Attendance Testing/scratch/company_ws_page.png")
        
        # Check Add Shift button
        org_add_btn = page.locator("button:has-text('Add Shift'), button:has-text('Create')").first
        if org_add_btn.is_visible():
            print(f"Found button on Company WS: '{org_add_btn.inner_text().strip()}', clicking...")
            org_add_btn.click()
            page.wait_for_timeout(3000)
            page.screenshot(path="d:/Code/Attendance Testing/scratch/company_ws_add_shift_dialog.png")
            print("Screenshot saved to company_ws_add_shift_dialog.png")
            org_dialog = page.locator(".modal.show, p-dialog, .p-dialog, [role='dialog'], form")
            print("Dialog count on Company WS:", org_dialog.count())
            if org_dialog.count() > 0:
                print("Dialog text snippet:")
                print(org_dialog.first.inner_text()[:1000])
        else:
            print("No Add Shift button found on Company WS")
            
        browser.close()

if __name__ == "__main__":
    inspect()
