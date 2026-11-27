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
    
    # Toggle Monday
    page.locator("[data-test-id='aTableSwitch1'] .p-inputswitch-slider").first.click()
    page.wait_for_timeout(1500)
    
    # Inspect all elements in Monday row
    mon_cell = page.locator("[data-test-id='aTableSwitch1']").locator("xpath=ancestor::tr | ancestor::div[contains(@class, 'table') or contains(@class, 'grid') or contains(@class, 'row')]").first
    print("Monday row outerHTML:")
    print(mon_cell.evaluate("el => el.outerHTML"))
    
    # Check what inputs / components exist inside
    inner_inputs = mon_cell.locator("input, p-calendar, p-inputmask, p-dropdown, [class*='time'], [class*='picker']").all()
    print("Inner inputs in Monday row:", len(inner_inputs))
    for i, inp in enumerate(inner_inputs):
        info = inp.evaluate("""el => ({
            tagName: el.tagName,
            class: el.className,
            type: el.type || '',
            placeholder: el.placeholder || '',
            value: el.value || '',
            text: el.innerText || ''
        })""")
        print(f"[{i}] {info}")
        
    browser.close()
