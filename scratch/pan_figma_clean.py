# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import time

url = "https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=500-53768&t=hdOTpI4JlTG8q48h-1"

def pan_clean():
    out_dir = "scratch/figma_policy/flows"
    os.makedirs(out_dir, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
            ]
        )
        context = browser.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1.5, locale="en-US")
        page = context.new_page()
        page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

        print("1. Loading Figma URL...", flush=True)
        page.goto(url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(8000)

        # Accept cookies
        try:
            page.locator("button:has-text('Allow all cookies'), button:has-text('Accept')").first.click(timeout=3000)
        except Exception:
            pass
        page.keyboard.press("Escape")
        page.wait_for_timeout(1000)

        # Hide floating toolbars/banners
        page.evaluate("""() => {
            const style = document.createElement('style');
            style.innerHTML = '[class*=\"banner\"], [class*=\"toolbar_bottom\"], [class*=\"overlay_content\"] { display: none !important; }';
            document.head.appendChild(style);
        }""")

        # Zoom in 16 steps centered on (960, 680)
        print("2. Zooming in to Overtime...", flush=True)
        for i in range(16):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 680) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaY: 250,
                    clientX: 960,
                    clientY: 680,
                    ctrlKey: true,
                    bubbles: true
                }));
            }""")
            page.wait_for_timeout(200)

        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(out_dir, "overtime_flow.png"))
        print("Saved overtime_flow.png", flush=True)

        # Pan DOWN to Grace Period (deltaY: -800)
        print("3. Panning down to Grace Period...", flush=True)
        for i in range(25):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 540) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaY: -500,
                    clientX: 960,
                    clientY: 540,
                    ctrlKey: false,
                    bubbles: true
                }));
            }""")
            page.wait_for_timeout(80)

        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(out_dir, "grace_period_flow.png"))
        print("Saved grace_period_flow.png", flush=True)

        # Pan DOWN to Break (deltaY: -800 more)
        print("4. Panning down to Break...", flush=True)
        for i in range(25):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 540) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaY: -500,
                    clientX: 960,
                    clientY: 540,
                    ctrlKey: false,
                    bubbles: true
                }));
            }""")
            page.wait_for_timeout(80)

        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(out_dir, "break_flow.png"))
        print("Saved break_flow.png", flush=True)

        browser.close()

if __name__ == "__main__":
    pan_clean()
