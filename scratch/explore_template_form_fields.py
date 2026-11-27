# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1200})
    
    # 1. Login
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
    
    # 2. Switch to Attendance 12
    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    print("--- 1. Testing Default (Fixed) Form Fields ---")
    inputs = page.locator("input, p-dropdown, p-calendar, p-inputmask, p-checkbox, .p-selectbutton").all()
    for i, inp in enumerate(inputs):
        info = inp.evaluate("""el => ({
            tagName: el.tagName,
            id: el.id,
            name: el.name,
            placeholder: el.placeholder || '',
            className: el.className,
            type: el.type || '',
            value: el.value || '',
            text: (el.innerText || '').slice(0, 50)
        })""")
        print(f"[{i}] {info['tagName']} id='{info['id']}' placeholder='{info['placeholder']}' class='{info['className'][:40]}' text='{info['text']}'")
        
    # Check days cards / toggles
    print("\n--- Day Cards / Toggles ---")
    days = page.locator(".day-card, [class*='day'], .weekly-off, p-checkbox").all()
    print("Day elements count:", len(days))
    for d in days[:14]:
        txt = d.inner_text().strip().replace('\n', ' ')
        if txt:
            print("Day element:", txt)
            
    # Check location dropdown
    print("\n--- Location Selection ---")
    loc_el = page.locator("p-multiselect, p-dropdown, [placeholder*='Location']").all()
    print("Location elements:", len(loc_el))
    for l in loc_el:
        print("Location element:", l.evaluate("el => ({tagName: el.tagName, class: el.className, text: el.innerText})"))
        
    # Switch to Flexible Shift
    print("\n--- 2. Switching to Flexible Shift ---")
    flex_btn = page.locator("button:has-text('Flexible')").first
    flex_btn.click()
    page.wait_for_timeout(1000)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/template_create_flexible.png", full_page=True)
    print("Flexible section text snippet:")
    print(page.locator("main, app-root").first.inner_text()[400:1200])
    
    # Switch to Split Shift
    print("\n--- 3. Switching to Split Shift ---")
    split_btn = page.locator("button:has-text('Split Shift')").first
    split_btn.click()
    page.wait_for_timeout(1000)
    page.screenshot(path="d:/Code/Attendance Testing/scratch/template_create_split.png", full_page=True)
    print("Split Shift section text snippet:")
    print(page.locator("main, app-root").first.inner_text()[400:1200])
    
    browser.close()
