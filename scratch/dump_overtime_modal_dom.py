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

    # Click Overtime tab if needed
    overtime_tab = page.locator("text='Overtime'").first
    if overtime_tab.is_visible():
        overtime_tab.click()
        page.wait_for_timeout(1500)

    # Dump landing page DOM
    with open("scratch/overtime_audit/landing_page_dom.html", "w", encoding="utf-8") as f:
        f.write(page.content())

    # Click Create
    page.locator("button:has-text('Create')").first.click()
    page.wait_for_timeout(2000)

    # Dump modal DOM
    modal_elem = page.locator("lib-overtime-modal, .modal-content, [role='dialog']").first
    if modal_elem.is_visible():
        with open("scratch/overtime_audit/create_modal_dom.html", "w", encoding="utf-8") as f:
            f.write(modal_elem.inner_html())

    # Also list all form controls, labels, inputs inside modal
    controls = []
    for el in page.locator("lib-overtime-modal *").all():
        tag = el.evaluate("e => e.tagName.toLowerCase()")
        fcn = el.get_attribute("formcontrolname")
        cls = el.get_attribute("class")
        txt = el.inner_text().strip() if tag in ["label", "span", "p", "button", "h1", "h2", "h3", "h4", "h5", "h6"] else ""
        if fcn or tag in ["input", "button", "p-dropdown", "p-checkbox", "p-radiobutton", "label"]:
            controls.append({
                "tag": tag,
                "formcontrolname": fcn,
                "class": cls,
                "text": txt[:100],
                "type": el.get_attribute("type"),
                "placeholder": el.get_attribute("placeholder"),
                "value": el.input_value() if tag == "input" else None
            })

    with open("scratch/overtime_audit/modal_controls.json", "w", encoding="utf-8") as f:
        json.dump(controls, f, indent=2)

    browser.close()
    print("Dumped modal DOM and controls successfully!")
