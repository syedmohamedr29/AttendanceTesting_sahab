# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    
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
    
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Click Flexible card
    flex_card = page.locator(".shift-type-card:has-text('Flexible')").first
    flex_card.click()
    page.wait_for_timeout(2000)
    
    # Inspect switches/toggles in schedule card
    switches = page.locator(".work-schedule, .ws-form, .card, form").locator(".form-check-input, input[type='checkbox'], p-inputswitch, .switch").all()
    print(f"Found {len(switches)} switches inside schedule form:", flush=True)
    for i, sw in enumerate(switches):
        print(f"  Switch {i}: tag='{sw.evaluate('el => el.tagName')}', visible={sw.is_visible()}", flush=True)
        
    # Let's also look for buttons with role or switch class
    all_sw = page.locator("input[type='checkbox'], p-inputswitch, [role='switch'], .form-check-input").all()
    print(f"Found {len(all_sw)} switches page-wide:", flush=True)
    for i, sw in enumerate(all_sw):
        print(f"  AllSwitch {i}: tag='{sw.evaluate('el => el.tagName')}', class='{sw.get_attribute('class')}', visible={sw.is_visible()}", flush=True)
        
    # Toggle Monday switch
    if len(all_sw) > 0:
        print("Clicking first day toggle...", flush=True)
        all_sw[0].click()
        page.wait_for_timeout(1500)
        
        # Check visible inputs now
        inps = page.locator("input:visible").all()
        print(f"Visible inputs after toggle: {len(inps)}", flush=True)
        for i, inp in enumerate(inps):
            print(f"  Input {i}: val='{inp.input_value()}', ph='{inp.get_attribute('placeholder')}'", flush=True)
            
        page.screenshot(path="scratch/mon_toggled_on.png", full_page=True)
        print("Saved scratch/mon_toggled_on.png", flush=True)

    browser.close()
