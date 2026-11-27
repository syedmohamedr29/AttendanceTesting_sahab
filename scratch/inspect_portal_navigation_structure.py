# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

def inspect():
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
        
        # Expand sidebar menu
        page.wait_for_timeout(2000)
        nav_items = page.locator("nav, .sidebar, .menu, aside").locator("a, button, li")
        print("Navigation items count:", nav_items.count())
        menu_texts = [x.strip() for x in nav_items.all_inner_texts() if x.strip()]
        # Dedup preserving order
        seen = set()
        dedup_menu = []
        for m in menu_texts:
            for line in m.split("\n"):
                line = line.strip()
                if line and line not in seen:
                    seen.add(line)
                    dedup_menu.append(line)
        print("Sidebar menu items:", dedup_menu)
        
        # Check Attendance submenu
        att_menu = page.locator("a:has-text('Attendance'), button:has-text('Attendance')").first
        if att_menu.is_visible():
            att_menu.click()
            page.wait_for_timeout(1000)
            sub_items = [x.strip() for x in page.locator(".dropdown-menu, .submenu, .nav-item").all_inner_texts() if x.strip()]
            print("Attendance sub-items:", sub_items)
            
        browser.close()

if __name__ == "__main__":
    inspect()
