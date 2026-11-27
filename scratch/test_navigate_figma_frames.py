# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import time

url = "https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=500-53768&t=hdOTpI4JlTG8q48h-1"

def capture_figma_policy_frames():
    os.makedirs("scratch/figma_policy", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
            ]
        )
        context = browser.new_context(viewport={"width": 1920, "height": 1080}, locale="en-US")
        page = context.new_page()
        page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

        print("1. Loading Figma URL...", flush=True)
        page.goto(url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(8000)

        # Close cookies
        try:
            page.locator("button:has-text('Allow all cookies'), button:has-text('Accept')").first.click(timeout=3000)
        except Exception:
            pass

        # Dismiss banners
        page.keyboard.press("Escape")
        page.wait_for_timeout(1000)

        # Click the zoom button
        print("2. Setting Zoom to 100%...", flush=True)
        zoom_btn = page.locator("button:has-text('%')").first
        if zoom_btn.is_visible():
            zoom_btn.click()
            page.wait_for_timeout(1000)
            page.locator("text='Zoom to 100%'").first.click()
            page.wait_for_timeout(3000)
            page.screenshot(path="scratch/figma_policy/zoom_100.png")

        # Now let's try double-clicking directly on the canvas at (960, 600)
        # Or let's see what is visible after Zoom to 100%
        print("3. Double clicking frame...", flush=True)
        page.mouse.dblclick(960, 540)
        page.wait_for_timeout(1000)
        page.keyboard.press("Shift+Digit2")
        page.wait_for_timeout(3000)
        page.screenshot(path="scratch/figma_policy/after_dblclick_shift2.png")

        # Let's also see if we can find text in the DOM or SVG
        texts = page.evaluate("""() => {
            const elements = Array.from(document.querySelectorAll('*'));
            return elements
                .filter(el => el.textContent && (el.textContent.includes('Overtime') || el.textContent.includes('Grace') || el.textContent.includes('Break')))
                .map(el => ({ tag: el.tagName, text: el.textContent.slice(0, 100), rect: el.getBoundingClientRect() }))
                .filter(item => item.rect.width > 0 && item.rect.height > 0);
        }""")
        print(f"Found {len(texts)} matching DOM elements in Figma:", flush=True)
        for t in texts[:10]:
            print(t, flush=True)

        browser.close()

if __name__ == "__main__":
    capture_figma_policy_frames()
