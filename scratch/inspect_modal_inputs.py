# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1050})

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

    # Click Create on empty state or header
    page.locator("button:has-text('Create')").first.click()
    page.wait_for_timeout(2000)

    # Inspect all checkboxes
    chks = page.locator("lib-overtime-modal p-checkbox").all()
    print(f"Total p-checkbox found: {len(chks)}")
    for i, c in enumerate(chks):
        parent_text = c.locator("..").inner_text().strip()
        print(f"Checkbox {i}: parent_text='{parent_text}'")

    # Inspect all inputs
    inps = page.locator("lib-overtime-modal input").all()
    print(f"Total inputs found: {len(inps)}")
    for i, inp in enumerate(inps):
        t = inp.get_attribute("type")
        ph = inp.get_attribute("placeholder")
        val = inp.input_value()
        p_text = inp.locator("..").inner_text().strip()
        print(f"Input {i}: type={t}, ph='{ph}', val='{val}', parent_text='{p_text}'")

    browser.close()
