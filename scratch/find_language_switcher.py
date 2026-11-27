# -*- coding: utf-8 -*-
import os
import sys
import time
from playwright.sync_api import sync_playwright

SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    # Login
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
    tenant_link = page.locator("#AbpTenantSwitchLink")
    if tenant_link.is_visible():
        tenant_link.click()
        page.wait_for_timeout(1000)
        page.locator(".modal.show input, #AbpTenantSwitchModal input").first.fill("Attendance")
        page.locator(".modal.show button[type='submit'], .modal.show button:has-text('Save')").first.click()
        page.wait_for_timeout(2000)

    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    page.locator("#LoginInput_Password").fill("Admin@123")
    page.locator("button[type='submit']:has-text('Login')").click()

    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=25000)
    page.wait_for_timeout(5000)
    print("Logged in successfully. Inspecting header and language options...", flush=True)

    # Inspect all elements in header
    header_elements = page.locator("header *, nav *").all()
    print(f"Header elements: {len(header_elements)}", flush=True)

    # Look for language indicators: 'EN', 'English', 'العربية', 'AR', globe icon, or user dropdown
    lang_triggers = page.locator("text='EN', text='English', text='العربية', text='ar', [class*='lang'], [id*='lang'], [class*='globe'], [class*='translate']").all()
    print(f"Found {len(lang_triggers)} language trigger candidates:", flush=True)
    for lt in lang_triggers:
        try:
            print("Tag:", lt.evaluate("e => e.tagName"), "Text:", repr(lt.inner_text().strip()), "Outer:", lt.evaluate("e => e.outerHTML.substring(0, 150)"))
        except:
            pass

    # Also check user profile avatar/dropdown
    profile_btn = page.locator(".user-profile, .avatar, [class*='profile'], [class*='avatar'], [class*='user-menu']").all()
    print(f"Found {len(profile_btn)} profile buttons:", flush=True)
    for pb in profile_btn:
        try:
            print("Profile btn:", pb.evaluate("e => e.outerHTML.substring(0, 150)"))
        except:
            pass

    # Let's inspect the entire top bar HTML
    topbar = page.locator("header, .layout-topbar, .topbar").first
    if topbar.is_visible():
        print("\nTopbar HTML (first 1000 chars):", flush=True)
        print(topbar.evaluate("e => e.outerHTML.substring(0, 1000)"))

    browser.close()
