# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import time

url = "https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=500-53768&t=hdOTpI4JlTG8q48h-1"

def capture_break_and_details():
    out_dir = "scratch/figma_policy/details"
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

        page.evaluate("""() => {
            const style = document.createElement('style');
            style.innerHTML = '[class*=\"banner\"], [class*=\"toolbar_bottom\"], [class*=\"overlay_content\"] { display: none !important; }';
            document.head.appendChild(style);
        }""")

        def pan(dx, dy, steps=10):
            for _ in range(steps):
                page.evaluate(f"""() => {{
                    const target = document.elementFromPoint(960, 540) || document.body;
                    target.dispatchEvent(new WheelEvent('wheel', {{
                        deltaX: {dx},
                        deltaY: {dy},
                        clientX: 960,
                        clientY: 540,
                        ctrlKey: false,
                        bubbles: true
                    }}));
                }}""")
                page.wait_for_timeout(40)
            page.wait_for_timeout(800)

        # Zoom in 14 steps centered on (960, 680)
        for i in range(14):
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
            page.wait_for_timeout(150)
        page.wait_for_timeout(1500)

        # Pan left to start of Overtime
        pan(500, 0, steps=12)

        # Pan down to Grace Period (around steps=25)
        pan(0, -500, steps=25)
        page.screenshot(path=os.path.join(out_dir, "grace_drawer_full.png"))
        print("Saved grace_drawer_full.png", flush=True)

        # Pan right to Grace Table
        pan(-500, 0, steps=12)
        page.screenshot(path=os.path.join(out_dir, "grace_table_full.png"))
        print("Saved grace_table_full.png", flush=True)

        # Pan back left
        pan(500, 0, steps=12)

        # Pan down to Break (another 22 steps down)
        pan(0, -500, steps=22)
        page.screenshot(path=os.path.join(out_dir, "break_drawer_full.png"))
        print("Saved break_drawer_full.png", flush=True)

        # Pan right to Break Table
        pan(-500, 0, steps=12)
        page.screenshot(path=os.path.join(out_dir, "break_table_full.png"))
        print("Saved break_table_full.png", flush=True)

        # Pan right to Break Edit/Delete
        pan(-500, 0, steps=12)
        page.screenshot(path=os.path.join(out_dir, "break_edit_delete.png"))
        print("Saved break_edit_delete.png", flush=True)

        browser.close()
        print("Done capturing Break and details!", flush=True)

if __name__ == "__main__":
    capture_break_and_details()
