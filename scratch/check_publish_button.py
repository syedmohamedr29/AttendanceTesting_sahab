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

    pub_btns = page.locator("button:has-text('Publish')").all()
    print("Total Publish buttons found:", len(pub_btns))
    for i, b in enumerate(pub_btns):
        txt = b.inner_text().strip()
        vis = b.is_visible()
        box = b.bounding_box()
        cls = b.get_attribute("class")
        pcls = b.evaluate("el => el.parentElement.className")
        print(f"Button {i}: text='{txt}', visible={vis}, box={box}, class='{cls}', parent='{pcls}'")

    print("\nPage text snippet:")
    print(page.locator("app-holiday-list, body").first.inner_text()[:600])

    browser.close()
