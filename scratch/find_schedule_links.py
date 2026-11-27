# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    # Login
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
    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=25000)
    page.wait_for_timeout(3000)

    # Click My Company
    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(3000)
    print("My Company URL:", page.url, flush=True)
    
    # List links
    links = page.locator("a:visible").all()
    print("Visible links on My Company:", flush=True)
    for a in links:
        txt = a.inner_text().strip().replace('\n', ' ')
        href = a.get_attribute("href") or ""
        if any(w in txt.lower() or w in href.lower() for w in ['schedule', 'shift', 'work', 'calendar']):
            print(f"  - '{txt}' -> href: {href}", flush=True)

    browser.close()
