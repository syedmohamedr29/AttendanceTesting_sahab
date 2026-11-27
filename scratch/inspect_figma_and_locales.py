# -*- coding: utf-8 -*-
import os
import sys
import time
from playwright.sync_api import sync_playwright

SCREENSHOT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

def test_figma():
    print("=== 1. Checking Figma Design Link ===", flush=True)
    figma_url = "https://www.figma.com/design/7CST636MN3fgxhnCk2qRlT/V2_Attendance?node-id=109-2854&t=L471MCbuBUKa0KeQ-1"
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1000})
        page = context.new_page()

        try:
            print(f"Navigating to Figma: {figma_url}...", flush=True)
            page.goto(figma_url, wait_until="networkidle", timeout=45000)
            page.wait_for_timeout(5000)
            print("Figma Title:", page.title(), flush=True)
            print("Figma URL:", page.url, flush=True)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "figma_canvas_view.png"))
            print("Captured figma_canvas_view.png", flush=True)
            
            # Check for login prompt or canvas elements
            login_form = page.locator("input[name='email'], text='Log in to Figma'").first
            if login_form.is_visible():
                print("Figma displayed login requirement screen.", flush=True)
            else:
                print("Figma loaded canvas without immediate login gate.", flush=True)
        except Exception as e:
            print("Error inspecting Figma:", e, flush=True)
        finally:
            browser.close()

if __name__ == "__main__":
    test_figma()
