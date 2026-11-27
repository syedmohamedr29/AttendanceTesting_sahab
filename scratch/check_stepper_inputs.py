# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    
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

    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)

    # Click Flexible
    page.locator(".shift-type-card:has-text('Flexible')").first.click()
    page.wait_for_timeout(1500)

    # Inspect all number inputs
    inputs = page.locator("input[type='number']").all()
    print(f"Found {len(inputs)} number inputs:")
    for idx, inp in enumerate(inputs):
        attrs = inp.evaluate("""el => ({
            tag: el.tagName,
            type: el.type,
            min: el.getAttribute('min'),
            max: el.getAttribute('max'),
            step: el.getAttribute('step'),
            val: el.value,
            outerHTML: el.outerHTML
        })""")
        print(f"  Input {idx}:", attrs)

    browser.close()
