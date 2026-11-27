# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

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
    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=30000)
    page.wait_for_timeout(3000)

    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)

    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(2000)
    page.locator("text='Company Holiday List'").first.click()
    page.wait_for_timeout(4000)

    # Find the year dropdown element
    dropdowns = page.locator(".p-dropdown, [role='combobox']").all()
    print("Dropdowns found:", len(dropdowns))
    for i, d in enumerate(dropdowns):
        txt = d.inner_text().strip()
        print(f"Dropdown {i}: text='{txt}'")
        if "2026" in txt or "202" in txt:
            d.click()
            page.wait_for_timeout(1000)
            page.screenshot(path="scratch/year_dropdown_opened.png")
            opts = page.locator(".p-dropdown-item, [role='option']").all_inner_texts()
            print("Year options:", opts)

            # Let's see if 2027 is in options
            has_2027 = any("2027" in o for o in opts)
            print("Has 2027 in options?:", has_2027)
            if has_2027:
                # Click 2027
                page.locator(".p-dropdown-item").filter(has_text="2027").click()
                page.wait_for_timeout(3000)
                page.screenshot(path="scratch/year_2027_page.png")
                print("Switched to 2027. Checking Add Holiday button:")
                add_btn = page.locator("text='Add Holiday'")
                print("Add Holiday button count on 2027:", add_btn.count())
                for b in range(add_btn.count()):
                    print(f"Button {b}: visible={add_btn.nth(b).is_visible()}, text='{add_btn.nth(b).inner_text()}'")

    browser.close()
