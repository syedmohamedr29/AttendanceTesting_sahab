# -*- coding: utf-8 -*-
import os
import json
import time
from playwright.sync_api import sync_playwright

OUT_DIR = "scratch/overtime_audit_results"
os.makedirs(OUT_DIR, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1050})

    print("Logging into Zoolwork...", flush=True)
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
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

    page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle")
    page.wait_for_timeout(3000)

    # 1. Edit Flow Toast Verification
    row = page.locator("tbody tr").first
    print(f"Row for Edit Toast Check: {row.inner_text().strip()}")
    menu_btn = row.locator("button, .p-splitbutton-menubutton, .action-btn, i.fa-ellipsis-v, i.pi-ellipsis-v, [id*='action'], .fa-ellipsis-vertical").first
    if not menu_btn.is_visible():
        menu_btn = row.locator("button").last
    menu_btn.click()
    page.wait_for_timeout(1000)

    page.locator(".p-menuitem-link:has-text('Edit'), a:has-text('Edit'), button:has-text('Edit'), .dropdown-item:has-text('Edit')").first.click()
    page.wait_for_timeout(2000)

    # Modify multiplier: read current and toggle between 1.5 and 2.5
    inputs = page.locator("lib-overtime-modal input").all()
    # Input 8 is Working day multiplier
    val = inputs[8].input_value()
    new_val = "2.5" if val != "2.5" else "1.75"
    inputs[8].fill(new_val)
    page.wait_for_timeout(500)

    # Click Save Changes
    save_btn = page.locator("lib-overtime-modal button:has-text('Save Changes'), lib-overtime-modal button:has-text('Save')").first
    save_btn.click()

    # Capture toast
    page.wait_for_timeout(500)
    toasts = page.locator(".p-toast, .toast, .alert, .p-toast-message").all()
    print(f"EDIT TOASTS COUNT: {len(toasts)}")
    for t in toasts:
        print(f"EDIT TOAST TEXT: '{t.inner_text().strip()}'")
        print(f"EDIT TOAST HTML: {t.inner_html()[:400]}")
    page.screenshot(path=os.path.join(OUT_DIR, "verified_edit_success_toast.png"))

    # 2. Inspect Arabic RTL Overtime Table & Card Header
    print("\nChecking Arabic RTL Overtime Page...", flush=True)
    # Switch language to Arabic
    page.evaluate("() => { localStorage.setItem('lang', 'ar'); localStorage.setItem('currentLanguage', 'ar'); document.cookie = 'currentLanguage=ar; path=/'; }")
    page.goto("https://sp.dev.zoolwork.com/attendance/Configuration/policy", wait_until="networkidle")
    page.wait_for_timeout(3000)

    # Overtime tab in Arabic
    ar_tab = page.locator("a:has-text('العمل الإضافي')").first
    if ar_tab.is_visible():
        ar_tab.click()
        page.wait_for_timeout(1500)

    page.screenshot(path=os.path.join(OUT_DIR, "verified_overtime_arabic_table.png"))

    # Check card title in Arabic
    card_title_elements = page.locator(".card-title, h4, h5, .table-header, .p-card-title").all_text_contents()
    print(f"Arabic View Card Titles: {card_title_elements}")

    # Check table cells in Arabic
    ar_rows = page.locator("tbody tr").all_text_contents()
    for i, r in enumerate(ar_rows):
        print(f"Arabic Table Row {i+1}: {r.strip()}")

    # Check Create button in Arabic
    ar_btn = page.locator("button:has-text('إنشاء'), button:has-text('Create')").first
    print(f"Arabic Button Text: '{ar_btn.inner_text() if ar_btn.is_visible() else 'NOT VISIBLE'}'")

    browser.close()
    print("\nDone verification!")
