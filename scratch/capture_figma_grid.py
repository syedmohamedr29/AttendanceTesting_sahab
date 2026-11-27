# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import time

url = "https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=500-53768&t=hdOTpI4JlTG8q48h-1"

def capture_grid():
    out_dir = "scratch/figma_policy/grid"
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

        # Hide banners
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
                page.wait_for_timeout(50)
            page.wait_for_timeout(1000)

        # Zoom in 14 steps centered on (960, 680)
        print("2. Zooming in...", flush=True)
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
        page.wait_for_timeout(2000)

        # --- SECTION 1: OVERTIME ---
        print("\n--- Capturing Overtime ---", flush=True)
        # Pan Left to see Empty State and Create Drawer
        pan(500, 0, steps=12)
        page.screenshot(path=os.path.join(out_dir, "ot_1_empty_and_create.png"))
        print("Saved ot_1_empty_and_create.png", flush=True)

        # Pan Right to see Table and Toasts
        pan(-500, 0, steps=12)
        page.screenshot(path=os.path.join(out_dir, "ot_2_table_and_toast.png"))
        print("Saved ot_2_table_and_toast.png", flush=True)

        # Pan Right more to see Edit and Delete
        pan(-500, 0, steps=12)
        page.screenshot(path=os.path.join(out_dir, "ot_3_edit_and_delete.png"))
        print("Saved ot_3_edit_and_delete.png", flush=True)

        # --- SECTION 2: GRACE PERIOD ---
        print("\n--- Capturing Grace Period ---", flush=True)
        # Pan back to left
        pan(500, 0, steps=24)
        # Pan Down to Grace Period
        pan(0, -500, steps=16)
        page.screenshot(path=os.path.join(out_dir, "gp_1_empty_and_create.png"))
        print("Saved gp_1_empty_and_create.png", flush=True)

        # Pan Right to see Grace Table
        pan(-500, 0, steps=12)
        page.screenshot(path=os.path.join(out_dir, "gp_2_table_and_toast.png"))
        print("Saved gp_2_table_and_toast.png", flush=True)

        # Pan Right to see Grace Edit and Delete
        pan(-500, 0, steps=12)
        page.screenshot(path=os.path.join(out_dir, "gp_3_edit_and_delete.png"))
        print("Saved gp_3_edit_and_delete.png", flush=True)

        # --- SECTION 3: BREAK ---
        print("\n--- Capturing Break ---", flush=True)
        # Pan back to left
        pan(500, 0, steps=24)
        # Pan Down to Break
        pan(0, -500, steps=16)
        page.screenshot(path=os.path.join(out_dir, "br_1_empty_and_create.png"))
        print("Saved br_1_empty_and_create.png", flush=True)

        # Pan Right to see Break Table
        pan(-500, 0, steps=12)
        page.screenshot(path=os.path.join(out_dir, "br_2_table_and_toast.png"))
        print("Saved br_2_table_and_toast.png", flush=True)

        # Pan Right to see Break Edit and Delete
        pan(-500, 0, steps=12)
        page.screenshot(path=os.path.join(out_dir, "br_3_edit_and_delete.png"))
        print("Saved br_3_edit_and_delete.png", flush=True)

        browser.close()
        print("\nAll 9 grid screenshots captured successfully!", flush=True)

if __name__ == "__main__":
    capture_grid()
