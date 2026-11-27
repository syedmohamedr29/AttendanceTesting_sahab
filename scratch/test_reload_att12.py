# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

def test():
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
        page.wait_for_timeout(3000)
        
        # Click Attendance 12
        page.locator("text='Attendance 1'").first.click()
        page.wait_for_timeout(1000)
        page.locator("text='Attendance 12'").first.click()
        page.wait_for_timeout(3000)
        
        # Now reload!
        print("Reloading page after crash...")
        page.reload(wait_until="networkidle")
        page.wait_for_timeout(3000)
        
        header_text = page.locator("text='Attendance 12'").count()
        print("After reload, is Attendance 12 active?", header_text > 0)
        print("Body text length:", len(page.locator("body").inner_text().strip()))
        page.screenshot(path=r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\post_reload_att12.png")
        
        # Check Attendance 12 modules!
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path=r"D:\Code\Attendance Testing\UI Defects\screenshots\attendance_12\att12_regular_templates.png")
        print("Regular templates inner text:", page.locator("body").inner_text()[:200].replace('\n', ' '))
        
        browser.close()

if __name__ == "__main__":
    test()
