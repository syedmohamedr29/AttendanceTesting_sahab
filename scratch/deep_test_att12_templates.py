# -*- coding: utf-8 -*-
import os
import json
import time
from playwright.sync_api import sync_playwright

OUT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots\att12_template_testing"
os.makedirs(OUT_DIR, exist_ok=True)

def test_templates():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1600, "height": 950})
        
        # Capture console and network
        page.on("console", lambda m: print(f"[CONSOLE] {m.type}: {m.text[:150]}", flush=True))
        page.on("response", lambda r: print(f"[API {r.status}] {r.url[:100]}", flush=True) if "/api/" in r.url and r.status >= 400 else None)
        
        print("=== Step 1: Login & Switch to Attendance 12 ===", flush=True)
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
        
        # Switch to Attendance 12
        page.locator("text='Attendance 1'").first.click()
        page.wait_for_timeout(1000)
        page.locator("text='Attendance 12'").first.click()
        page.wait_for_timeout(3000)
        page.reload(wait_until="networkidle")
        page.wait_for_timeout(3000)
        print("Switched to Attendance 12. URL:", page.url, flush=True)
        
        # Navigate to Templates tab
        print("\n=== Step 2: Navigate to Regular Templates ===", flush=True)
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(3000)
        page.screenshot(path=os.path.join(OUT_DIR, "01_regular_templates_tab_landing.png"))
        
        # Find Create button
        create_btn = page.locator("button:has-text('Create Work Plan'), button:has-text('Create Template'), button:has-text('Add')").first
        print("Create button text:", create_btn.inner_text(), flush=True)
        create_btn.click()
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(OUT_DIR, "02_template_creation_modal_empty.png"))
        
        modal = page.locator(".modal.show, .offcanvas.show, div[role='dialog']").first
        print("Modal visible:", modal.is_visible(), flush=True)
        
        # Inspect modal title, labels, inputs, selects, radios
        print("\n--- Inspecting Modal Fields ---", flush=True)
        labels = [l.strip() for l in modal.locator("label").all_inner_texts() if l.strip()]
        print("Labels found:", labels, flush=True)
        
        inputs = modal.locator("input").all()
        for i, inp in enumerate(inputs):
            print(f"Input {i}: type={inp.get_attribute('type')}, placeholder={inp.get_attribute('placeholder')}, name={inp.get_attribute('name')}, id={inp.get_attribute('id')}")
            
        selects = modal.locator("select, .ng-select, .ant-select, [role='combobox']").all()
        for i, s in enumerate(selects):
            print(f"Select {i}: text={s.inner_text().strip()[:60]}")
            
        radios = modal.locator("input[type='radio'], .form-check-input").all()
        for i, r in enumerate(radios):
            print(f"Radio {i}: value={r.get_attribute('value')}, checked={r.is_checked()}")
            
        buttons = [b.inner_text().strip() for b in modal.locator("button").all() if b.inner_text().strip()]
        print("Modal buttons:", buttons, flush=True)
        
        # Step 3: Test Negative Validation (Click Save/Submit empty)
        print("\n=== Step 3: Test Negative Validation (Submit Empty) ===", flush=True)
        save_btn = modal.locator("button:has-text('Save'), button:has-text('Create'), button[type='submit']").last
        if save_btn.is_visible():
            print("Clicking Save button with empty form...", flush=True)
            save_btn.click()
            page.wait_for_timeout(2000)
            page.screenshot(path=os.path.join(OUT_DIR, "03_negative_empty_form_validation.png"))
            
            # Check validation error messages
            errors = page.locator(".invalid-feedback, .text-danger, .error-message, .alert-danger, [role='alert']").all_inner_texts()
            print("Validation errors displayed:", [e.strip() for e in errors if e.strip()], flush=True)
            
        browser.close()
        print("\nInitial template modal inspection completed!", flush=True)

if __name__ == "__main__":
    test_templates()
