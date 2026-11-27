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
    
    styles = page.evaluate("""() => {
        const getStyles = (el) => {
            if (!el) return null;
            const cs = window.getComputedStyle(el);
            const rect = el.getBoundingClientRect();
            return {
                tagName: el.tagName,
                className: el.className,
                paddingLeft: cs.paddingLeft,
                paddingRight: cs.paddingRight,
                marginLeft: cs.marginLeft,
                marginRight: cs.marginRight,
                width: cs.width,
                maxWidth: cs.maxWidth,
                rectLeft: rect.left,
                rectRight: rect.right,
                rectWidth: rect.width
            };
        };
        
        const sidebar = document.querySelector("app-zw-secondary-sidenav, .sidebar, app-zw-sidenav-content-v1");
        const mainContent = document.querySelector(".zw-app-main-content-v1");
        const wsPage = document.querySelector(".ws-page");
        const templateCreate = document.querySelector("lib-work-template-create");
        const formCard = document.querySelector("lib-work-template-create .grid, lib-work-template-create > div");
        
        return {
            windowWidth: window.innerWidth,
            sidebar: getStyles(sidebar),
            mainContent: getStyles(mainContent),
            wsPage: getStyles(wsPage),
            templateCreate: getStyles(templateCreate),
            formCard: getStyles(formCard)
        };
    }""")
    
    print("Exact Padding & Margin Styles:")
    print(json.dumps(styles, indent=2))
    
    browser.close()
