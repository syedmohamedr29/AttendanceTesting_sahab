# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1200})
    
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
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(3000)
    
    # Switch to Attendance 12
    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Let's inspect Sun or Mon card HTML
    sun_card = page.locator("text=Sun").first.locator("xpath=ancestor::*[contains(@class, 'col') or contains(@class, 'card') or contains(@class, 'day') or contains(@class, 'p-')][1]")
    print("Sun card outerHTML:")
    print(sun_card.evaluate("el => el.outerHTML"))
    
    # Let's see what happens if we click on Sun or a checkbox inside Sun
    checkboxes = page.locator("p-checkbox, input[type='checkbox']").all()
    print("Found checkboxes:", len(checkboxes))
    for i, cb in enumerate(checkboxes):
        print(f"Checkbox {i}: visible={cb.is_visible()}, parent_text='{cb.evaluate('el => el.parentElement.innerText').strip().replace(chr(10), ' ')}'")
        
    # Let's click the first day checkbox (e.g. Mon or Sun)
    if len(checkboxes) > 0:
        print("Clicking first checkbox...")
        checkboxes[0].click()
        page.wait_for_timeout(1000)
        page.screenshot(path="d:/Code/Attendance Testing/scratch/day_clicked.png")
        print("Sun card outerHTML after click:")
        print(sun_card.evaluate("el => el.outerHTML"))
        
    # Let's also check what happens if we click "Add Shift" right now with empty inputs (Negative Scenario: Inline Validations)
    print("\n--- Testing Empty Submission (Negative Inline Validations) ---")
    add_shift_btn = page.locator("button:has-text('Add Shift')").first
    print("Is Add Shift enabled before filling?", add_shift_btn.is_enabled())
    add_shift_btn.click()
    page.wait_for_timeout(2000)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/empty_validation_errors.png", full_page=True)
    
    # Check error messages or invalid classes
    invalid_elements = page.locator(".ng-invalid, .p-invalid, .text-danger, .error, [class*='error']").all()
    print("Total invalid/error elements after empty click:", len(invalid_elements))
    for i, inv in enumerate(invalid_elements):
        txt = inv.inner_text().strip().replace('\n', ' ')
        tag = inv.evaluate("el => el.tagName")
        cls = inv.get_attribute("class")
        print(f"[{i}] {tag} class='{cls[:50]}' text='{txt[:80]}'")
        
    browser.close()
