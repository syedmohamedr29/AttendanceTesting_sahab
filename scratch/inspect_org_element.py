# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")

    # Find the specific element containing "Your Organisation Name"
    target = page.locator("text='Your Organisation Name'").first
    print("Is visible:", target.is_visible())
    print("Tag:", target.evaluate("e => e.tagName"))
    print("HTML:", target.evaluate("e => e.outerHTML"))
    print("Parent HTML:", target.evaluate("e => e.parentElement.outerHTML"))
    print("Grandparent HTML:", target.evaluate("e => e.parentElement.parentElement.outerHTML"))

    # Also check if clicking it opens a modal or reveals an input!
    print("Clicking target...")
    target.click()
    page.wait_for_timeout(1000)
    page.screenshot(path="scratch/ui_after_clicking_org.png")
    print("Screenshot saved to scratch/ui_after_clicking_org.png")

    # Check inputs now
    inputs = page.locator("input").all()
    print(f"Inputs after click ({len(inputs)}):")
    for i, inp in enumerate(inputs):
        try:
            print(f"[{i}]: {inp.evaluate('e => e.outerHTML')}")
        except:
            pass

    browser.close()
