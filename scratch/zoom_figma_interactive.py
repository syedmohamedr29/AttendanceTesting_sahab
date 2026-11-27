# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import time

url = "https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=500-53768&t=hdOTpI4JlTG8q48h-1"

def zoom_interactive():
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
        page.keyboard.press("Escape")
        page.wait_for_timeout(1000)

        # Move mouse to center of Company - Attendance Policy
        print("2. Moving mouse to (960, 680) and zooming in with Ctrl++ ...", flush=True)
        page.mouse.move(960, 680)
        page.wait_for_timeout(500)

        # Press Control+Equal 8 times
        for i in range(8):
            page.keyboard.press("Control+Equal")
            page.wait_for_timeout(400)
        
        page.wait_for_timeout(3000)
        page.screenshot(path="scratch/figma_policy/figma_zoomed_step1.png")
        print("Saved figma_zoomed_step1.png", flush=True)

        # Press Control+Equal 4 more times to get high fidelity
        for i in range(4):
            page.keyboard.press("Control+Equal")
            page.wait_for_timeout(400)

        page.wait_for_timeout(3000)
        page.screenshot(path="scratch/figma_policy/figma_zoomed_high_res.png")
        print("Saved figma_zoomed_high_res.png", flush=True)

        # Let's also pan down to see Grace Period and Break:
        # In Figma, Space + Drag pans!
        print("3. Panning down to see Grace Period and Break...", flush=True)
        page.keyboard.down("Space")
        page.mouse.move(960, 700)
        page.mouse.down()
        page.mouse.move(960, 200, steps=10) # Drag up to pan down
        page.mouse.up()
        page.keyboard.up("Space")
        page.wait_for_timeout(2000)
        page.screenshot(path="scratch/figma_policy/figma_panned_down1.png")
        print("Saved figma_panned_down1.png", flush=True)

        # Pan down more
        page.keyboard.down("Space")
        page.mouse.move(960, 700)
        page.mouse.down()
        page.mouse.move(960, 200, steps=10)
        page.mouse.up()
        page.keyboard.up("Space")
        page.wait_for_timeout(2000)
        page.screenshot(path="scratch/figma_policy/figma_panned_down2.png")
        print("Saved figma_panned_down2.png", flush=True)

        browser.close()
        print("Done Figma interactive zoom!", flush=True)

if __name__ == "__main__":
    zoom_interactive()
