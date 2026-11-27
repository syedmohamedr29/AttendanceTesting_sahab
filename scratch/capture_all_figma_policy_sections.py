# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import time

url = "https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=500-53768&t=hdOTpI4JlTG8q48h-1"

def capture_high_res_figma():
    out_dir = "scratch/figma_policy/high_res"
    os.makedirs(out_dir, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
            ]
        )
        # Use a high-DPI large viewport for ultra clarity
        context = browser.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1.5, locale="en-US")
        page = context.new_page()
        page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

        print("1. Loading Figma URL...", flush=True)
        page.goto(url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(8000)

        # Remove banner and cookies
        page.evaluate("""() => {
            for (let b of document.querySelectorAll('button')) {
                if (b.textContent.includes('Allow') || b.textContent.includes('Accept')) b.click();
            }
        }""")
        page.keyboard.press("Escape")
        page.wait_for_timeout(1000)

        # Hide bottom banner via style injection
        page.evaluate("""() => {
            const style = document.createElement('style');
            style.innerHTML = '[class*=\"banner\"], [class*=\"toolbar_bottom\"], [class*=\"overlay_content\"] { display: none !important; }';
            document.head.appendChild(style);
        }""")

        # Zoom in 18 steps to reach ~25-30% zoom centered on Overtime
        print("2. Zooming in to Overtime (row 1)...", flush=True)
        for i in range(18):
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
            page.wait_for_timeout(250)

        page.wait_for_timeout(3000)
        page.screenshot(path=os.path.join(out_dir, "1_overtime_center.png"))
        print("Saved 1_overtime_center.png", flush=True)

        # Pan left/right to capture all overtime screens:
        # In Figma, scrolling with deltaX pans horizontally!
        print("Panning left to capture Overtime Create Drawer...", flush=True)
        for i in range(10):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 540) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaX: 400,
                    clientX: 960,
                    clientY: 540,
                    ctrlKey: false,
                    bubbles: true
                }));
            }""")
            page.wait_for_timeout(100)
        page.wait_for_timeout(1500)
        page.screenshot(path=os.path.join(out_dir, "1_overtime_create_and_table.png"))

        # Pan right to see Details and Edit
        for i in range(18):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 540) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaX: -400,
                    clientX: 960,
                    clientY: 540,
                    ctrlKey: false,
                    bubbles: true
                }));
            }""")
            page.wait_for_timeout(100)
        page.wait_for_timeout(1500)
        page.screenshot(path=os.path.join(out_dir, "1_overtime_edit_delete.png"))

        # Now Pan DOWN to Grace Period
        print("3. Panning down to Grace Period (row 2)...", flush=True)
        # Pan horizontally back to center first
        for i in range(8):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 540) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaX: 400,
                    clientX: 960,
                    clientY: 540,
                    ctrlKey: false,
                    bubbles: true
                }));
            }""")
            page.wait_for_timeout(100)

        # Pan vertically down (deltaY positive without ctrlKey scrolls down)
        for i in range(25):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 540) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaY: 500,
                    clientX: 960,
                    clientY: 540,
                    ctrlKey: false,
                    bubbles: true
                }));
            }""")
            page.wait_for_timeout(100)
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(out_dir, "2_grace_period_center.png"))
        print("Saved 2_grace_period_center.png", flush=True)

        # Pan left/right for Grace Period
        for i in range(10):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 540) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaX: 400,
                    clientX: 960,
                    clientY: 540,
                    ctrlKey: false,
                    bubbles: true
                }));
            }""")
            page.wait_for_timeout(100)
        page.wait_for_timeout(1500)
        page.screenshot(path=os.path.join(out_dir, "2_grace_period_create_and_table.png"))

        # Pan vertically down to Break (row 3)
        print("4. Panning down to Break (row 3)...", flush=True)
        for i in range(30):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 540) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaY: 500,
                    clientX: 960,
                    clientY: 540,
                    ctrlKey: false,
                    bubbles: true
                }));
            }""")
            page.wait_for_timeout(100)
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(out_dir, "3_break_center.png"))
        print("Saved 3_break_center.png", flush=True)

        # Pan left/right for Break
        for i in range(10):
            page.evaluate("""() => {
                const target = document.elementFromPoint(960, 540) || document.body;
                target.dispatchEvent(new WheelEvent('wheel', {
                    deltaX: 400,
                    clientX: 960,
                    clientY: 540,
                    ctrlKey: false,
                    bubbles: true
                }));
            }""")
            page.wait_for_timeout(100)
        page.wait_for_timeout(1500)
        page.screenshot(path=os.path.join(out_dir, "3_break_create_and_table.png"))

        browser.close()
        print("Done capturing high-res Figma policy screens!", flush=True)

if __name__ == "__main__":
    capture_high_res_figma()
