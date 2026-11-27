# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")

    # Dump the HTML of the form or tenant area
    print("Page URL:", page.url)

    # Search for all elements containing "Organisation" or "tenant"
    elements = page.locator("*:has-text('Organisation')").all()
    print("Elements with 'Organisation':", len(elements))
    for el in elements[:5]:
        try:
            print("Tag:", el.evaluate("e => e.tagName"), "HTML:", el.evaluate("e => e.outerHTML[:200]"))
        except:
            pass

    # Print all inputs again with their outerHTML
    inputs = page.locator("input").all()
    print(f"\nAll inputs ({len(inputs)}):")
    for i, inp in enumerate(inputs):
        try:
            print(f"[{i}]: {inp.evaluate('e => e.outerHTML')}")
        except Exception as e:
            print(f"[{i}]: Error {e}")

    browser.close()
