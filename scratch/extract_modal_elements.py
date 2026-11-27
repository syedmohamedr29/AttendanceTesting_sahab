# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

def main():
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
        
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(2000)
        
        btn = page.locator("button:has-text('Create Work Plan')").first
        if btn.is_visible():
            btn.click()
            page.wait_for_timeout(2000)
            
            modal = page.locator(".modal.show, .offcanvas.show, div[role='dialog']").first
            if modal.is_visible():
                print("Modal Header:", modal.locator("h1, h2, h3, h4, h5, .modal-title").all_inner_texts())
                print("Modal Labels:", [x.strip() for x in modal.locator("label").all_inner_texts() if x.strip()])
                print("Modal Inputs:", [x.get_attribute("placeholder") for x in modal.locator("input").all()])
                print("Modal Buttons:", [x.inner_text().strip() for x in modal.locator("button").all() if x.inner_text().strip()])
                
                # Check for policy dropdowns / selectors
                dropdowns = modal.locator("select, .ng-select, .ant-select, .dx-selectbox")
                print("Dropdown count:", dropdowns.count())
                for i in range(dropdowns.count()):
                    print(f"Dropdown {i}:", dropdowns.nth(i).inner_text().strip())
                    
        browser.close()

if __name__ == "__main__":
    main()
