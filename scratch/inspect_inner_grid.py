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
    
    # Collapse sidebar if expandable
    collapse_btn = page.locator("button[aria-label*='collapse'], [data-test-id*='collapse'], .sidebar-toggle, .p-sidebar-close").all()
    
    inner_grid = page.evaluate("""() => {
        const root = document.querySelector("lib-work-template-create");
        if (!root) return "no root";
        
        const children = Array.from(root.querySelectorAll("*")).map(el => ({
            tag: el.tagName,
            cls: el.className,
            width: window.getComputedStyle(el).width,
            maxWidth: window.getComputedStyle(el).maxWidth,
            padding: window.getComputedStyle(el).padding,
            margin: window.getComputedStyle(el).margin,
            rect: el.getBoundingClientRect()
        })).filter(x => x.rect.width > 200);
        
        return children.slice(0, 15);
    }""")
    
    print("Inner grid elements:")
    print(json.dumps(inner_grid, indent=2))
    
    browser.close()
