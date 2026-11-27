# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})

    # Login
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
    tenant_link = page.locator("#AbpTenantSwitchLink")
    if tenant_link.is_visible():
        tenant_link.click()
        page.wait_for_timeout(1000)
        page.locator(".modal.show input, #AbpTenantSwitchModal input").first.fill("Attendance")
        page.locator(".modal.show button[type='submit'], .modal.show button:has-text('Save')").first.click()
        page.wait_for_timeout(2000)

    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    page.locator("#LoginInput_Password").fill("Admin@123")
    page.locator("button[type='submit']:has-text('Login')").click()

    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=25000)
    page.wait_for_timeout(5000)

    # Dump all child tags under app-root
    children = page.locator("app-root > *").all()
    print(f"app-root children ({len(children)}):")
    for c in children:
        print(c.evaluate("e => e.tagName + ' ' + (e.className || '')"))

    # Also look for any language icon or text across the entire page
    imgs = page.locator("img, svg, i").all()
    print(f"Total icons/images/svgs: {len(imgs)}")
    for icon in imgs[:30]:
        cls = icon.get_attribute("class") or ""
        src = icon.get_attribute("src") or ""
        parent_text = icon.locator("xpath=..").inner_text().strip().replace('\n', ' ')
        if any(w in (cls + src + parent_text).lower() for w in ["en", "ar", "lang", "globe", "flag", "user", "profile"]):
            print(f"Candidate: Tag: {icon.evaluate('e => e.tagName')} | class: '{cls}' | src: '{src}' | ParentText: '{parent_text}'")

    browser.close()
