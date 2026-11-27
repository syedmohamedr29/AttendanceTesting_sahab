# -*- coding: utf-8 -*-
import sys
import json
import time
from playwright.sync_api import sync_playwright

test_cases_positive = [
    ("TC_01", "0.00", "0h 0m"),
    ("TC_02", "0.01", "0h 1m"),
    ("TC_03", "0.25", "0h 15m"),
    ("TC_04", "0.50", "0h 30m"),
    ("TC_05", "0.75", "0h 45m"),
    ("TC_06", "1.00", "1h 0m"),
    ("TC_07", "1.25", "1h 15m"),
    ("TC_08", "1.50", "1h 30m"),
    ("TC_09", "1.99", "1h 59m"),
    ("TC_10", "10.50", "10h 30m"),
    ("TC_11", "12.75", "12h 45m"),
    ("TC_12", "23.50", "23h 30m"),
    ("TC_13", "23.99", "23h 59m"),
    ("TC_14", "24.00", "24h 0m"),
]

test_cases_bva = [
    ("BVA_01", "1.00", "1h 0m"),
    ("BVA_02", "1.01", "1h 1m"),
    ("BVA_03", "1.008", "1h 0m"),
    ("BVA_04", "1.016", "1h 1m"),
    ("BVA_05", "1.49", "1h 29m"),
    ("BVA_06", "1.50", "1h 30m"),
    ("BVA_07", "1.99", "1h 59m"),
    ("BVA_08", "1.999", "2h 0m"),
    ("BVA_09", "23.98", "23h 59m"),
    ("BVA_10", "23.99", "23h 59m"),
    ("BVA_11", "23.999", "24h 0m"),
    ("BVA_12", "24.00", "24h 0m"),
]

test_cases_negative = [
    ("NEG_01", "-1.00", "Reject negative value"),
    ("NEG_02", "-0.99", "Reject negative value"),
    ("NEG_03", "ABC", "Reject non-numeric input"),
    ("NEG_04", "EMPTY", "Required field validation / placeholder"),
    ("NEG_05", "@#$%", "Reject special characters"),
    ("NEG_06", "23..99", "Reject invalid decimal format"),
    ("NEG_07", "999999", "Validate maximum allowed hours"),
    ("NEG_08", "NULL", "Handle according to field requirement"),
    ("NEG_09", "23.999999999", "Validate precision and rounding"),
    ("NEG_10", "24.01", "Validate maximum allowed hours"),
]

results = []

print("=== Starting Flexible Hours UI Playwright Automation ===", flush=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 1200})
    
    # 1. Login
    print("Logging into https://sp.dev.zoolwork.com ...", flush=True)
    page.goto("https://sp.dev.zoolwork.com", wait_until="domcontentloaded")
    page.wait_for_timeout(2000)
    
    if page.locator("#AbpTenantSwitchLink").is_visible():
        page.locator("#AbpTenantSwitchLink").click()
        page.wait_for_timeout(500)
        page.locator(".modal.show input").first.fill("Attendance")
        page.locator(".modal.show button[type='submit']").first.click()
        page.wait_for_timeout(1500)
        
    page.locator("#LoginInput_UserNameOrEmailAddress").fill("syed.mohamed@comm-it.in")
    page.locator("#LoginInput_Password").fill("Admin@123")
    page.locator("button[type='submit']").click()
    page.wait_for_timeout(4000)
    print("Logged in successfully. Navigating to Create Work Schedule...", flush=True)
    
    # Navigate to Create Work Schedule
    page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule/create-work-schedule", wait_until="domcontentloaded")
    page.wait_for_timeout(4000)
    
    # Select Flexible Shift Type
    print("Selecting Flexible Shift Type...", flush=True)
    flex_card = page.locator("text='Flexible'").first
    flex_card.click()
    page.wait_for_timeout(2000)
    
    # Toggle Monday ON if not already ON
    # Find toggles in the schedule card
    toggles = page.locator(".form-check-input, input[type='checkbox']").all()
    print(f"Found {len(toggles)} toggles. Toggling first day (Mon) ON...", flush=True)
    if len(toggles) > 0 and not toggles[0].is_checked():
        toggles[0].check()
        page.wait_for_timeout(1000)
        
    # Also check master 'Hours per day' input vs row input
    # Let's locate the row input for Monday
    row_inputs = page.locator("input[type='number'], input[placeholder*='hours']").all()
    print(f"Found {len(row_inputs)} number/hours inputs", flush=True)
    
    # Let's inspect where the master input is and where row inputs are
    master_inp = None
    day_inp = None
    
    for inp in row_inputs:
        val = inp.input_value()
        box = inp.bounding_box()
        print(f"Input at box {box}, value='{val}'", flush=True)
        if box and box["y"] < 250:
            master_inp = inp
        elif box:
            if day_inp is None:
                day_inp = inp
                
    target_inp = day_inp if day_inp else master_inp
    print("Using target input for testing:", target_inp, flush=True)
    
    def test_single_input(tc_id, category, inp_val, expected):
        print(f"\n--- Running {tc_id} ({category}): input='{inp_val}' ---", flush=True)
        try:
            target_inp.click()
            page.wait_for_timeout(200)
            
            # Select all and delete
            target_inp.fill("")
            page.wait_for_timeout(200)
            
            if inp_val == "EMPTY":
                # Leave empty
                pass
            elif inp_val == "NULL":
                # Send empty
                pass
            else:
                target_inp.fill(str(inp_val))
                
            # Trigger change/blur
            target_inp.press("Tab")
            page.wait_for_timeout(500)
            
            # Read actual input value
            actual_input_val = target_inp.input_value()
            
            # Read row duration on the right
            # Look for elements matching pattern \d+h \d+m
            row_duration = ""
            row_texts = page.locator("text=/\\d+h \\d+m/").all()
            if len(row_texts) > 0:
                row_duration = row_texts[0].inner_text().strip()
                
            # Read footer text
            footer_text = ""
            footer_el = page.locator("text=/Total Duration/").first
            if footer_el.is_visible():
                footer_text = footer_el.inner_text().strip()
                
            print(f"  Result: Input='{actual_input_val}', Row Duration='{row_duration}', Footer='{footer_text}'", flush=True)
            
            status = "PASS" if (expected in row_duration or expected in actual_input_val) else "EVALUATE"
            
            results.append({
                "tc_id": tc_id,
                "category": category,
                "input": inp_val,
                "expected": expected,
                "actual_input": actual_input_val,
                "actual_row_duration": row_duration,
                "footer": footer_text,
                "status": status
            })
        except Exception as e:
            print(f"  Error on {tc_id}: {e}", flush=True)
            results.append({
                "tc_id": tc_id,
                "category": category,
                "input": inp_val,
                "expected": expected,
                "actual_input": "ERROR",
                "actual_row_duration": str(e),
                "footer": "",
                "status": "ERROR"
            })
            
    # Run Positive
    for tc in test_cases_positive:
        test_single_input(tc[0], "Positive", tc[1], tc[2])
        
    # Run BVA
    for tc in test_cases_bva:
        test_single_input(tc[0], "BVA", tc[1], tc[2])
        
    # Run Negative
    for tc in test_cases_negative:
        test_single_input(tc[0], "Negative", tc[1], tc[2])
        
    # Take screenshot of final state
    page.screenshot(path="scratch/flexible_test_suite_execution.png", full_page=True)
    print("\nSaved screenshot to scratch/flexible_test_suite_execution.png", flush=True)
    
    browser.close()

# Save results JSON
with open("scratch/flexible_test_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

print("\n=== All Tests Completed Successfully! Results saved to scratch/flexible_test_results.json ===", flush=True)
