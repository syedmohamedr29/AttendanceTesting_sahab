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
    
    # Get all custom element tag names
    tags = page.evaluate("""() => {
        const allElements = document.querySelectorAll('*');
        const customTags = new Set();
        for (const el of allElements) {
            if (el.tagName.toLowerCase().startsWith('app-')) {
                customTags.add(el.tagName.toLowerCase());
            }
        }
        return Array.from(customTags);
    }""")
    print("Custom app- tags on page:", tags)
    
    # Also find what component hosts the 'Add Shift' button
    btn_hierarchy = page.evaluate("""() => {
        const addBtn = Array.from(document.querySelectorAll("button")).find(b => b.innerText.includes("Add Shift"));
        if (!addBtn) return null;
        let path = [];
        let curr = addBtn;
        while (curr && curr.tagName !== 'BODY') {
            path.push({
                tag: curr.tagName.toLowerCase(),
                id: curr.id,
                className: curr.className
            });
            curr = curr.parentElement;
        }
        return path;
    }""")
    print("Add Shift button parent path:")
    for p in btn_hierarchy:
        print("  ", p)
        
    browser.close()
