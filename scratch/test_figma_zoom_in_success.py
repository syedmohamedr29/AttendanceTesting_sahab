# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import time

url = "https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=500-53768&t=hdOTpI4JlTG8q48h-1"

def test_zoom_in():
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

        # Accept cookies if any
        try:
            page.locator("button:has-text('Allow all cookies'), button:has-text('Accept')").first.click(timeout=3000)
        except Exception:
            pass
        page.keyboard.press("Escape")
        page.wait_for_timeout(1000)

        # Zoom in centered on (960, 680)
        # Try 14 iterations of deltaY: 300
        print("2. Dispatching positive deltaY (zoom in) at (960, 680)...", flush=True)
        for i in range(14):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 680) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaY: 300,
                    clientX: 960,
                    clientY: 680,
                    ctrlKey: true,
                    bubbles: true,
                    cancelable: true
                }));
            }""")
            page.wait_for_timeout(350)

        page.wait_for_timeout(3000)
        try:
            zoom_text = page.locator("button:has-text('%')").first.inner_text()
            print("Zoom level after positive wheel:", zoom_text, flush=True)
        except Exception as e:
            print("Could not read zoom text:", e, flush=True)

        page.screenshot(path="scratch/figma_policy/zoomed_in_view.png")
        print("Saved zoomed_in_view.png", flush=True)

        browser.close()

if __name__ == "__main__":
    test_zoom_in()
