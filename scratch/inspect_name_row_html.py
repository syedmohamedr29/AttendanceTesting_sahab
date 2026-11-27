# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import json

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
    
    # Get HTML of the entire name input row
    html = page.evaluate("""() => {
        const arInp = document.querySelector("input[placeholder*='الإسكان']");
        if (!arInp) return "no arInp";
        let parent = arInp;
        while (parent && !parent.className.includes('col') && !parent.className.includes('row') && !parent.className.includes('grid') && parent.tagName !== 'FORM' && parent.tagName !== 'MAIN') {
            parent = parent.parentElement;
        }
        return parent ? parent.parentElement.outerHTML : "no parent";
    }""")
    print("Name Row Container HTML:\n", html[:2000])
    
    browser.close()
