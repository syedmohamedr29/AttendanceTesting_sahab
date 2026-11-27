# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os

url = "https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=500-53768&t=hdOTpI4JlTG8q48h-1"

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=[
            "--disable-blink-features=AutomationControlled",
            "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
        ]
    )
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080},
        locale="en-US"
    )
    page = context.new_page()
    page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    print("Navigating to Figma...")
    try:
        page.goto(url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(8000)
        print("Title:", page.title())
        print("URL:", page.url)
        os.makedirs("scratch/figma_policy", exist_ok=True)
        page.screenshot(path="scratch/figma_policy/stealth_figma.png")
        print("Saved scratch/figma_policy/stealth_figma.png")
    except Exception as e:
        print("Exception:", e)
    finally:
        browser.close()
