# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import os
import time

url = "https://www.figma.com/design/GGtpg6uPjs35mAc5oulKWK/V2_Scheduler---Policy?node-id=500-53768&t=hdOTpI4JlTG8q48h-1"

def zoom_figma():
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

        # Close any cookie banner if present
        try:
            accept_cookies = page.locator("button:has-text('Allow all cookies'), button:has-text('Accept')").first
            if accept_cookies.is_visible():
                accept_cookies.click()
                page.wait_for_timeout(1000)
        except Exception:
            pass

        # Dismiss "Sign up to comment..." banner close if present
        try:
            close_btn = page.locator("[aria-label='Close'], button:has-text('✕'), button:has-text('×')").first
            if close_btn.is_visible():
                close_btn.click()
        except Exception:
            pass

        print("2. Clicking canvas to focus...", flush=True)
        # Click near center of screen
        page.mouse.click(960, 540)
        page.wait_for_timeout(1000)

        # Press Shift+2 (Zoom to selection)
        print("3. Pressing Shift+2 (Zoom to selection)...", flush=True)
        page.keyboard.press("Shift+Digit2")
        page.wait_for_timeout(3000)
        page.screenshot(path="scratch/figma_policy/figma_zoom_selection.png")

        # Let's also check if zoom dropdown exists
        zoom_btn = page.locator("button:has-text('%')").first
        if zoom_btn.is_visible():
            print("Zoom button text:", zoom_btn.inner_text(), flush=True)
            zoom_btn.click()
            page.wait_for_timeout(1000)
            page.screenshot(path="scratch/figma_policy/figma_zoom_menu.png")
            
            # Click "Zoom to selection" or "100%"
            zoom_opt = page.locator("text='Zoom to selection', text='Fit to screen', text='100%'").first
            if zoom_opt.is_visible():
                zoom_opt.click()
                page.wait_for_timeout(3000)
                page.screenshot(path="scratch/figma_policy/figma_after_zoom_menu_click.png")

        # Let's also zoom in with mouse wheel at center
        print("4. Zooming in with mouse wheel...", flush=True)
        # In Figma, Ctrl + mouse wheel zooms
        page.keyboard.down("Control")
        for _ in range(8):
            page.mouse.wheel(0, -300)
            page.wait_for_timeout(300)
        page.keyboard.up("Control")
        page.wait_for_timeout(3000)
        page.screenshot(path="scratch/figma_policy/figma_wheel_zoomed.png")

        browser.close()
        print("Done zoom test.", flush=True)

if __name__ == "__main__":
    zoom_figma()
