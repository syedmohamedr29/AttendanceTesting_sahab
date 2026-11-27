# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import time

url = "https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=500-53768&t=hdOTpI4JlTG8q48h-1"

def test_js_zoom():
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

        # Remove banners and accept cookies
        page.evaluate("""() => {
            for (let b of document.querySelectorAll('button')) {
                if (b.textContent.includes('Allow') || b.textContent.includes('Accept')) {
                    b.click();
                }
            }
        }""")
        page.keyboard.press("Escape")
        page.wait_for_timeout(1000)

        # Dispatch wheel events centered on (960, 680)
        print("2. Dispatching WheelEvent with ctrlKey at (960, 680)...", flush=True)
        for i in range(8):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 680) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaY: -300,
                    clientX: 960,
                    clientY: 680,
                    ctrlKey: true,
                    bubbles: true,
                    cancelable: true
                }));
            }""")
            page.wait_for_timeout(400)

        page.wait_for_timeout(3000)
        page.screenshot(path="scratch/figma_policy/js_wheel_zoomed.png")
        print("Saved js_wheel_zoomed.png", flush=True)

        zoom_text = page.locator("button:has-text('%')").first.inner_text()
        print("Zoom level after JS wheel:", zoom_text, flush=True)

        browser.close()

if __name__ == "__main__":
    test_js_zoom()
