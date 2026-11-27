# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})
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

    # Click Add Holidays
    btn = page.locator("button:has-text('Add Holidays')").last
    print("Clicking Add Holidays button:", btn.inner_text().strip())
    btn.click()
    page.wait_for_timeout(2000)

    # Inspect all visible modals or overlays
    modals = page.locator("[role='dialog'], .modal, .modal-dialog, app-holiday-list, nz-modal-container").all()
    print("Modals found:", len(modals))
    for i, m in enumerate(modals):
        if m.is_visible():
            print(f"Modal {i}: tag={m.evaluate('el => el.tagName')}, class={m.get_attribute('class')}")
            print(f"Buttons inside Modal {i}:", [b.inner_text().strip() for b in m.locator("button").all() if b.inner_text().strip()])

    # Check Submit button globally
    submits = page.locator("button:has-text('Submit')").all()
    print("Submit buttons on page:", len(submits))
    for s in submits:
        print("Submit button visible?:", s.is_visible(), "class:", s.get_attribute("class"), "parent:", s.evaluate("el => el.parentElement.className"))

    browser.close()
