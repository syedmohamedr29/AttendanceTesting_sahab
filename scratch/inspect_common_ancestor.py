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
    
    # Go to templates/create
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    row_info = page.evaluate("""() => {
        const arInp = document.querySelector("input[placeholder*='الإسكان']");
        const enInp = document.querySelector("input[placeholder*='General Shift']");
        
        // Find common ancestor
        let ancestor = arInp;
        while (ancestor && !ancestor.contains(enInp)) {
            ancestor = ancestor.parentElement;
        }
        
        return {
            ancestorHTML: ancestor ? ancestor.outerHTML : "no common ancestor"
        };
    }""")
    print("Common Ancestor HTML:\n", row_info["ancestorHTML"][:3000])
    
    browser.close()
