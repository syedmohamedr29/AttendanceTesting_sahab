# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

print("Starting Playwright...", flush=True)
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1200})
    print("Navigating to https://sp.dev.zoolwork.com ...", flush=True)
    page.goto("https://sp.dev.zoolwork.com", wait_until="domcontentloaded", timeout=30000)
    print("Page loaded. Current URL:", page.url, flush=True)
    page.wait_for_timeout(3000)
    print("URL after 3s:", page.url, flush=True)
    print("Page title:", page.title(), flush=True)
    page.screenshot(path="scratch/step1_nav.png")
    print("Screenshot saved to scratch/step1_nav.png", flush=True)
    browser.close()
print("Done.", flush=True)
