# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import re
import os

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    js_contents = []
    def on_resp(resp):
        if resp.url.endswith(".js") or ".js?" in resp.url:
            try:
                txt = resp.text()
                if "holiday" in txt.lower():
                    js_contents.append((resp.url, txt))
            except Exception:
                pass

    page.on("response", on_resp)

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
    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=30000)
    page.wait_for_timeout(3000)

    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)

    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(2000)
    page.locator("text='Company Holiday List'").first.click()
    page.wait_for_timeout(4000)

    print(f"Captured {len(js_contents)} JS bundles containing 'holiday'.")
    for url, code in js_contents:
        print(f"\nBundle: {url.split('/')[-1]}")
        # Search for holiday keywords
        for kw in ["copy", "previous", "delete", "edit", "publish", "disabled"]:
            found = re.findall(rf'[a-zA-Z0-9_$]{{0,25}}{kw}[a-zA-Z0-9_$]{{0,25}}holiday[a-zA-Z0-9_$]{{0,25}}', code, re.IGNORECASE)
            if found:
                print(f"  Matches for {kw}:", list(set(found))[:10])

        # Check why action button has disabled attribute
        # Look for the template snippet around holiday table actions
        matches = re.findall(r'.{0,100}EtIcon.{0,100}', code)
        if matches:
            print("  EtIcon snippet:", matches[:3])

    browser.close()
