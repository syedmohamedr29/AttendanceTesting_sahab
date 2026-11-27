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
    page.wait_for_timeout(4000)

    # Go to Shifts & Rotation -> Templates
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=overview", wait_until="networkidle")
    page.wait_for_timeout(2000)
    page.locator("text='Templates'").first.click()
    page.wait_for_timeout(2500)

    # Click 'Company Default WT' card/button
    co_wt = page.locator("text='Company Default WT'").first
    print("Found Company Default WT element:", co_wt.is_visible())
    if co_wt.is_visible():
        print("Clicking Company Default WT...", flush=True)
        co_wt.click()
        page.wait_for_timeout(3000)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "v2_company_wt_detail_en.png"))
        print("Detail Page URL:", page.url, flush=True)
        print("Company WT Detail Text (first 800 chars):")
        print(page.locator("body").inner_text()[:800], flush=True)

    browser.close()
