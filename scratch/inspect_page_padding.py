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
    
    # Switch to Attendance 12
    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Check /organization/company-schedule/work-schedule/create-work-schedule
    page.goto("https://sp.dev.zoolwork.com/organization", wait_until="networkidle")
    page.wait_for_timeout(2000)
    page.locator("button:has-text('Configure Calendar')").first.click()
    page.wait_for_timeout(3000)
    page.locator("button:has-text('Add Shift')").first.click()
    page.wait_for_timeout(3000)
    
    # Inspect computed padding & margins
    padding_analysis = page.evaluate("""() => {
        const sidebar = document.querySelector("app-zw-secondary-sidenav, .sidebar, [class*='sidenav']");
        const sidebarWidth = sidebar ? sidebar.getBoundingClientRect().width : 0;
        
        const mainContent = document.querySelector(".zw-app-main-content-v1, main, .ws-page");
        const pageContainer = document.querySelector(".ws-page");
        const cardContainer = document.querySelector(".ws-page > div, .card, div:has(> .col-9, > div > input)");
        
        const firstCard = document.querySelector("div:has(> app-zw-text-box), div:has(> div > input[placeholder*='General Shift'])");
        const summaryCard = Array.from(document.querySelectorAll("div")).find(d => d.innerText && d.innerText.includes("Summary") && d.className.includes("card"));
        
        const viewportWidth = window.innerWidth;
        
        return {
            viewportWidth,
            sidebarWidth,
            mainContent: mainContent ? {
                className: mainContent.className,
                padding: window.getComputedStyle(mainContent).padding,
                margin: window.getComputedStyle(mainContent).margin,
                rect: mainContent.getBoundingClientRect()
            } : null,
            pageContainer: pageContainer ? {
                className: pageContainer.className,
                padding: window.getComputedStyle(pageContainer).padding,
                margin: window.getComputedStyle(pageContainer).margin,
                rect: pageContainer.getBoundingClientRect()
            } : null,
            firstCardRect: firstCard ? firstCard.getBoundingClientRect() : null,
            summaryCardRect: summaryCard ? summaryCard.getBoundingClientRect() : null,
            leftGutter: firstCard ? (firstCard.getBoundingClientRect().left - sidebarWidth) : null,
            rightGutter: summaryCard ? (viewportWidth - summaryCard.getBoundingClientRect().right) : null
        };
    }""")
    
    print("Page Padding & Gutter Analysis:")
    print(json.dumps(padding_analysis, indent=2))
    
    browser.close()
