# -*- coding: utf-8 -*-
import os
import json
import time
from playwright.sync_api import sync_playwright

OUT_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots\recheck_company"
os.makedirs(OUT_DIR, exist_ok=True)

def recheck():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 950})
        page = context.new_page()
        
        # Log console and network
        page.on("console", lambda m: print(f"[BROWSER CONSOLE] {m.type}: {m.text[:200]}", flush=True))
        page.on("pageerror", lambda e: print(f"[PAGE ERROR] {e}", flush=True))
        page.on("response", lambda r: print(f"[NET {r.status}] {r.url[:120]}", flush=True) if r.status >= 400 else None)
        
        print("=== Step 1: Login ===", flush=True)
        page.goto("https://sp.dev.zoolwork.com", wait_until="networkidle")
        if page.locator("#AbpTenantSwitchLink").is_visible():
            page.locator("#AbpTenantSwitchLink").click()
            page.wait_for_timeout(1000)
            page.locator(".modal.show input").first.fill("Attendance")
            page.locator(".modal.show button[type='submit']").first.click()
            page.wait_for_timeout(2000)
            
        page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
        page.locator("#LoginInput_Password").fill("Admin@123")
        page.locator("button[type='submit']").click()
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(4000)
        
        print("Landed on:", page.url, flush=True)
        page.screenshot(path=os.path.join(OUT_DIR, "01_initial_dashboard.png"))
        
        # Step 2: Locate Company Dropdown
        print("=== Step 2: Find Company Dropdown ===", flush=True)
        # Find element containing Attendance 1 in header
        header_el = page.locator("header, nav, zw-app-landing-page, .top-header, div.hidden.lg\\:inline-block")
        print("Looking for company selector...")
        
        # Look for the button or text that triggers company dropdown
        comp_trigger = page.locator("text='Attendance 1'").first
        print("comp_trigger visible:", comp_trigger.is_visible(), flush=True)
        
        comp_trigger.click()
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(OUT_DIR, "02_dropdown_opened.png"))
        
        # Inspect all options in dropdown
        print("=== Step 3: Inspect Dropdown Options ===", flush=True)
        all_options = page.locator("div[role='menu'] *, .dropdown-menu *, .cdk-overlay-pane *, popover *").all()
        print("Total overlay elements:", len(all_options))
        
        # Find exact Attendance 12 option
        att12_options = page.locator("text='Attendance 12'").all()
        print("Attendance 12 elements found:", len(att12_options))
        for i, opt in enumerate(att12_options):
            print(f"Option {i}: is_visible={opt.is_visible()}, tag={opt.evaluate('e => e.tagName')}, class={opt.get_attribute('class')}")
            
        # Click the visible Attendance 12 option
        for opt in att12_options:
            if opt.is_visible():
                print("Clicking visible Attendance 12 option...", flush=True)
                opt.click()
                break
                
        # Wait and capture immediate state
        page.wait_for_timeout(1000)
        page.screenshot(path=os.path.join(OUT_DIR, "03_after_click_1s.png"))
        print("1s after click: URL=", page.url, "body len=", len(page.locator("body").inner_text().strip()), flush=True)
        
        page.wait_for_timeout(3000)
        page.screenshot(path=os.path.join(OUT_DIR, "04_after_click_4s.png"))
        print("4s after click: URL=", page.url, "body len=", len(page.locator("body").inner_text().strip()), flush=True)
        
        # Check if page is blank or loaded
        body_text = page.locator("body").inner_text().strip()
        print(f"Body text preview: {body_text[:300]}")
        
        # If blank, test page.reload()
        if len(body_text) == 0:
            print("DOM is completely empty! Testing page.reload()...", flush=True)
            page.reload(wait_until="networkidle")
            page.wait_for_timeout(3000)
            page.screenshot(path=os.path.join(OUT_DIR, "05_post_reload.png"))
            print("Post reload body len:", len(page.locator("body").inner_text().strip()))
            print("Post reload URL:", page.url)
            
        browser.close()

if __name__ == "__main__":
    recheck()
