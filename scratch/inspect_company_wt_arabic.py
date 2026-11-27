# -*- coding: utf-8 -*-
import os
import sys
import time
from playwright.sync_api import sync_playwright

SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(viewport={"width": 1600, "height": 950})
    page = context.new_page()

    # Pre-seed Arabic cookies
    context.add_cookies([
        {"name": ".AspNetCore.Culture", "value": "c%3Dar%7Cuic%3Dar", "domain": ".dev.zoolwork.com", "path": "/"},
        {"name": "currentLanguage", "value": "ar", "domain": ".dev.zoolwork.com", "path": "/"},
        {"name": ".AspNetCore.Culture", "value": "c%3Dar%7Cuic%3Dar", "domain": "sp.dev.zoolwork.com", "path": "/"},
        {"name": "currentLanguage", "value": "ar", "domain": "sp.dev.zoolwork.com", "path": "/"},
        {"name": ".AspNetCore.Culture", "value": "c%3Dar%7Cuic%3Dar", "domain": "auth8.dev.zoolwork.com", "path": "/"},
        {"name": "currentLanguage", "value": "ar", "domain": "auth8.dev.zoolwork.com", "path": "/"}
    ])

    # Login
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
    tenant_link = page.locator("#AbpTenantSwitchLink")
    if tenant_link.is_visible():
        tenant_link.click()
        page.wait_for_timeout(1000)
        page.locator(".modal.show input, #AbpTenantSwitchModal input").first.fill("Attendance")
        page.locator(".modal.show button[type='submit'], .modal.show button:has-text('Save'), .modal.show button:has-text('حفظ')").first.click()
        page.wait_for_timeout(2000)

    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    page.locator("#LoginInput_Password").fill("Admin@123")
    page.locator("button[type='submit']").click()

    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=25000)
    page.wait_for_timeout(4000)

    # 1. Company WT / Regular WT in Arabic
    print("Navigating to Company WT / Regular Templates in Arabic...", flush=True)
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
    page.wait_for_timeout(3000)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "v2_company_wt_detail_ar.png"))
    print("Arabic Company WT Text:")
    print(page.locator("body").inner_text()[:600], flush=True)

    # 2. Check the "Apply Latest Company WT" button
    apply_btn = page.locator("button:has-text('Apply Latest Company WT'), button:has-text('تطبيق'), button:has-text('Company WT')").all()
    print(f"Apply buttons in Arabic: {len(apply_btn)}", flush=True)
    for b in apply_btn:
        print("Button text:", repr(b.inner_text().strip()))

    # 3. Check "Regular WT Creation" modal
    # Click 'Add' or 'Create'
    add_reg = page.locator("button:has-text('Create'), button:has-text('Add'), button:has-text('إنشاء'), button:has-text('إضافة')").all()
    print(f"Add/Create buttons visible: {len(add_reg)}")
    for b in add_reg:
        if b.is_visible():
            print("Visible create button:", repr(b.inner_text().strip()))
            b.click()
            page.wait_for_timeout(2000)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "v2_create_regular_wt_modal_ar.png"))
            break

    browser.close()
