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
    
    # Inspect the container holding the name fields and Arabic badge
    name_row_info = page.evaluate("""() => {
        const enInput = document.querySelector("input[placeholder*='General Shift']");
        if (!enInput) return "enInput not found";
        
        // Find parent container holding both English and Arabic inputs
        let container = enInput.closest(".row, .grid, .flex, div:has(input[placeholder*='الإسكان'])");
        
        // Find the Arabic badge
        const badges = Array.from(document.querySelectorAll("*")).filter(el => el.innerText && el.innerText.trim() === 'Arabic');
        const badgeEl = badges[0];
        
        const arInput = document.querySelector("input[placeholder*='الإسكان']");
        
        return {
            containerHTML: container ? container.outerHTML.slice(0, 1500) : "no container",
            badgeHTML: badgeEl ? badgeEl.outerHTML : "no badge",
            badgeComputedStyle: badgeEl ? {
                display: window.getComputedStyle(badgeEl).display,
                margin: window.getComputedStyle(badgeEl).margin,
                padding: window.getComputedStyle(badgeEl).padding,
                width: window.getComputedStyle(badgeEl).width
            } : null,
            arInputParentHTML: arInput ? arInput.parentElement.outerHTML.slice(0, 500) : "no arInput",
            arInputComputedStyle: arInput ? {
                margin: window.getComputedStyle(arInput).margin,
                padding: window.getComputedStyle(arInput).padding,
                width: window.getComputedStyle(arInput).width
            } : null,
            distanceBetweenBadgeAndInput: (badgeEl && arInput) ? {
                badgeRect: badgeEl.getBoundingClientRect(),
                arInputRect: arInput.getBoundingClientRect(),
                horizontalGap: arInput.getBoundingClientRect().left - badgeEl.getBoundingClientRect().right
            } : null
        };
    }""")
    
    print("Name Row & Spacing Analysis:")
    print(json.dumps(name_row_info, indent=2))
    
    # Capture zoomed screenshot of this exact header section
    page.locator("input[placeholder*='General Shift']").first.locator("xpath=ancestor::div[contains(@class, 'flex') or contains(@class, 'row') or contains(@class, 'grid')][2]").screenshot(path="d:/Code/Attendance Testing/scratch/name_inputs_zoomed.png")
    
    browser.close()
