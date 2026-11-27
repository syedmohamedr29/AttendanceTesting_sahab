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
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(3000)
    
    # Inspect all elements in header / top area
    print("Dashboard URL:", page.url)
    
    # Check localStorage keys
    ls = page.evaluate("() => Object.keys(localStorage)")
    print("LocalStorage keys:", ls)
    for k in ls:
        v = page.evaluate(f"k => localStorage.getItem(k)", k)
        if any(term in k.lower() or term in str(v).lower() for term in ['company', 'attendance', 'tenant', 'tenantid', 'currentcompany']):
            print(f"LS [{k}]: {str(v)[:150]}")
            
    # Check elements matching 'Attendance'
    els = page.locator(":has-text('Attendance')").all()
    print("Elements with 'Attendance':", len(els))
    for i in range(min(10, len(els))):
        try:
            txt = els[i].inner_text().strip().replace('\n', ' ')
            tag = els[i].evaluate("e => e.tagName")
            cls = els[i].get_attribute("class") or ""
            print(f"El {i}: <{tag} class='{cls[:30]}'> {txt[:60]}")
        except:
            pass
            
    browser.close()
