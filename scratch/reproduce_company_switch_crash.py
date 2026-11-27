# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

def test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1600, "height": 950})
        
        console_logs = []
        page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))
        
        page_errors = []
        page.on("pageerror", lambda err: page_errors.append(str(err)))
        
        failed_requests = []
        page.on("response", lambda res: failed_requests.append(f"{res.status} {res.url}") if res.status >= 400 else None)
        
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
        
        print("Logged in. Clicking Attendance 1...")
        page.locator("text='Attendance 1'").first.click()
        page.wait_for_timeout(1000)
        
        print("Clicking Attendance 12...")
        page.locator("text='Attendance 12'").first.click()
        page.wait_for_timeout(4000)
        
        print("Body inner text length:", len(page.locator("body").inner_text().strip()))
        print("Page URL:", page.url)
        print("\n--- Failed Network Requests (HTTP >= 400) ---")
        for req in failed_requests[-10:]:
            print(req)
            
        print("\n--- Page Errors ---")
        for err in page_errors:
            print(err)
            
        print("\n--- Console Logs ---")
        for log in console_logs[-15:]:
            print(log)
            
        browser.close()

if __name__ == "__main__":
    test()
