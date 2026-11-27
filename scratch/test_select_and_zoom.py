# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import time

url = "https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=500-53768&t=hdOTpI4JlTG8q48h-1"

def test_select_and_zoom():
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

        # Look at the bottom toolbar: click the Move tool (arrow icon)
        print("2. Clicking Move Tool...", flush=True)
        # Move tool is the first button in the bottom floating bar
        page.mouse.click(382, 965)
        page.wait_for_timeout(500)
        # Also press 'v'
        page.keyboard.press("v")
        page.wait_for_timeout(500)

        # Click the label "Company - Attendance Policy" at (960, 545)
        print("3. Clicking 'Company - Attendance Policy' frame at (960, 545)...", flush=True)
        page.mouse.click(960, 545)
        page.wait_for_timeout(1000)

        # Take screenshot to see if it got selected (blue/purple outline)
        page.screenshot(path="scratch/figma_policy/selected_frame.png")
        print("Saved selected_frame.png", flush=True)

        # Press Shift+2 (Zoom to selection)
        print("4. Pressing Shift+2...", flush=True)
        page.keyboard.press("Shift+Digit2")
        page.wait_for_timeout(4000)
        page.screenshot(path="scratch/figma_policy/zoomed_to_selection.png")
        print("Saved zoomed_to_selection.png", flush=True)

        # If that worked, let's also see what zoom level it reached
        zoom_text = page.locator("button:has-text('%')").first.inner_text()
        print("Zoom level after Shift+2:", zoom_text, flush=True)

        browser.close()

if __name__ == "__main__":
    test_select_and_zoom()
