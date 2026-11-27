# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import json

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

    # Click Overtime tab
    page.locator("text='Overtime'").first.click()
    page.wait_for_timeout(1500)

    # Click Create
    page.locator("button:has-text('Create')").first.click()
    page.wait_for_timeout(2500)

    # Get innerHTML of lib-overtime-modal
    modal_html = page.locator("lib-overtime-modal").inner_html()
    with open("scratch/overtime_audit/modal_inner_html.html", "w", encoding="utf-8") as f:
        f.write(modal_html)

    # Extract all text, labels, classes, inputs
    details = page.evaluate("""() => {
        const modal = document.querySelector('lib-overtime-modal');
        if (!modal) return 'No modal';
        const rows = [];
        modal.querySelectorAll('div, p, label, input, button, span').forEach(el => {
            if (el.children.length === 0 && el.innerText.trim()) {
                rows.push({
                    tag: el.tagName,
                    class: el.className,
                    text: el.innerText.trim(),
                    type: el.getAttribute('type'),
                    name: el.getAttribute('name'),
                    formControlName: el.getAttribute('formcontrolname')
                });
            }
        });
        return rows;
    }""")

    with open("scratch/overtime_audit/modal_leaf_nodes.json", "w", encoding="utf-8") as f:
        json.dump(details, f, indent=2, ensure_ascii=False)

    print("Extracted modal HTML and leaf nodes successfully!")
    browser.close()
