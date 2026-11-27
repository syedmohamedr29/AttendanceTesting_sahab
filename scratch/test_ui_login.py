# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import time
import os

print("Starting Playwright UI automation test...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(viewport={"width": 1440, "height": 900})
    page = context.new_page()

    # Capture console messages
    page.on("console", lambda msg: print(f"[Browser Console {msg.type}]: {msg.text}"))
    page.on("pageerror", lambda err: print(f"[Browser Page Error]: {err}"))

    url = "https://sp.dev.zoolwork.com"
    print(f"Navigating to {url}...")
    try:
        response = page.goto(url, wait_until="networkidle", timeout=30000)
        print(f"Navigation complete. Response status: {response.status if response else 'None'}")
    except Exception as e:
        print(f"Navigation error: {e}")

    print(f"Current URL: {page.url}")
    print(f"Page Title: {page.title()}")

    # Save screenshot
    page.screenshot(path="scratch/ui_initial_page.png")
    print("Saved initial screenshot to scratch/ui_initial_page.png")

    # Inspect inputs
    inputs = page.locator("input").all()
    print(f"Found {len(inputs)} input fields:")
    for i, inp in enumerate(inputs):
        try:
            print(f"  Input {i}: type={inp.get_attribute('type')}, name={inp.get_attribute('name')}, id={inp.get_attribute('id')}, placeholder={inp.get_attribute('placeholder')}")
        except:
            pass

    # Check for buttons
    buttons = page.locator("button").all()
    print(f"Found {len(buttons)} buttons:")
    for i, btn in enumerate(buttons):
        try:
            print(f"  Button {i}: text='{btn.inner_text().strip()}', type={btn.get_attribute('type')}")
        except:
            pass

    browser.close()
    print("Browser closed successfully.")
