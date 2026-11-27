# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import json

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
    
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule/create-work-schedule", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    data = page.evaluate("""() => {
        // Find summary card
        const summaryHeaders = Array.from(document.querySelectorAll('*')).filter(el => el.textContent && el.textContent.trim() === 'Summary' && el.children.length === 0);
        let summaryEl = null;
        if (summaryHeaders.length > 0) {
            summaryEl = summaryHeaders[0].closest('.card, .zw-card, div[class*="summary"], div[class*="card"]');
        }
        
        const summaryCard = summaryEl || document.querySelector('.summary-card, [class*="summary"]');
        if (!summaryCard) return { error: "Summary card not found" };
        
        const cs = window.getComputedStyle(summaryCard);
        const rect = summaryCard.getBoundingClientRect();
        
        // Also get parent layout
        const parent = summaryCard.parentElement;
        const parentCs = window.getComputedStyle(parent);
        
        // Also get all text and rows inside summary card
        return {
            html: summaryCard.outerHTML.substring(0, 1500),
            computed: {
                width: cs.width,
                height: cs.height,
                padding: cs.padding,
                margin: cs.margin,
                borderRadius: cs.borderRadius,
                boxShadow: cs.boxShadow,
                position: cs.position,
                top: cs.top,
                background: cs.backgroundColor
            },
            rect: {
                top: rect.top,
                left: rect.left,
                width: rect.width,
                height: rect.height,
                bottom: rect.bottom
            },
            parent: {
                tagName: parent.tagName,
                className: parent.className,
                display: parentCs.display,
                gridTemplateColumns: parentCs.gridTemplateColumns,
                flexDirection: parentCs.flexDirection
            }
        };
    }""")
    
    print(json.dumps(data, indent=2))
    browser.close()
