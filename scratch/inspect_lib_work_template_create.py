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
    
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Inspect __ngContext__ on lib-work-template-create
    comp_state = page.evaluate("""() => {
        const el = document.querySelector('lib-work-template-create');
        if (!el || !el.__ngContext__) return { error: "no __ngContext__" };
        
        const ctx = el.__ngContext__;
        // Search through the context array for the component instance
        let comp = null;
        for (let i = 0; i < ctx.length; i++) {
            const item = ctx[i];
            if (item && typeof item === 'object') {
                // Check if it has methods or properties typical of work template create
                const keys = Object.keys(item);
                if (keys.some(k => k.includes('shift') || k.includes('template') || k.includes('form') || k.includes('save') || k.includes('create'))) {
                    comp = item;
                    break;
                }
            }
        }
        
        if (!comp) return { error: "component instance not found in __ngContext__", length: ctx.length };
        
        let dump = {};
        for (const k of Object.keys(comp)) {
            const val = comp[k];
            if (val === null || val === undefined) {
                dump[k] = val;
            } else if (typeof val === 'function') {
                dump[k] = '[Function]';
            } else if (typeof val === 'object') {
                if (val.controls) { // It's a FormGroup!
                    dump[k] = {
                        isFormGroup: true,
                        valid: val.valid,
                        status: val.status,
                        errors: val.errors,
                        value: val.value,
                        controls: Object.keys(val.controls).map(cName => ({
                            name: cName,
                            valid: val.controls[cName].valid,
                            status: val.controls[cName].status,
                            errors: val.controls[cName].errors,
                            value: val.controls[cName].value
                        }))
                    };
                } else {
                    try {
                        dump[k] = JSON.parse(JSON.stringify(val));
                    } catch (e) {
                        dump[k] = '[Complex Object: ' + Object.keys(val).join(', ') + ']';
                    }
                }
            } else {
                dump[k] = val;
            }
        }
        return dump;
    }""")
    
    print("Component State:\n", json.dumps(comp_state, indent=2))
    browser.close()
