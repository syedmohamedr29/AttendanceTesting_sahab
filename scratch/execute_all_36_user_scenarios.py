# -*- coding: utf-8 -*-
import sys
import json
import time
from playwright.sync_api import sync_playwright

scenarios = [
    # Positive
    {"id": "TC_01", "cat": "Positive", "input": "0.00", "expected": "0h 0m"},
    {"id": "TC_02", "cat": "Positive", "input": "0.01", "expected": "0h 1m"},
    {"id": "TC_03", "cat": "Positive", "input": "0.25", "expected": "0h 15m"},
    {"id": "TC_04", "cat": "Positive", "input": "0.50", "expected": "0h 30m"},
    {"id": "TC_05", "cat": "Positive", "input": "0.75", "expected": "0h 45m"},
    {"id": "TC_06", "cat": "Positive", "input": "1.00", "expected": "1h 0m"},
    {"id": "TC_07", "cat": "Positive", "input": "1.25", "expected": "1h 15m"},
    {"id": "TC_08", "cat": "Positive", "input": "1.50", "expected": "1h 30m"},
    {"id": "TC_09", "cat": "Positive", "input": "1.99", "expected": "1h 59m"},
    {"id": "TC_10", "cat": "Positive", "input": "10.50", "expected": "10h 30m"},
    {"id": "TC_11", "cat": "Positive", "input": "12.75", "expected": "12h 45m"},
    {"id": "TC_12", "cat": "Positive", "input": "23.50", "expected": "23h 30m"},
    {"id": "TC_13", "cat": "Positive", "input": "23.99", "expected": "23h 59m"},
    {"id": "TC_14", "cat": "Positive", "input": "24.00", "expected": "24h 0m"},

    # BVA
    {"id": "BVA_01", "cat": "BVA", "input": "1.00", "expected": "1h 0m"},
    {"id": "BVA_02", "cat": "BVA", "input": "1.01", "expected": "1h 1m"},
    {"id": "BVA_03", "cat": "BVA", "input": "1.008", "expected": "1h 0m"},
    {"id": "BVA_04", "cat": "BVA", "input": "1.016", "expected": "1h 1m"},
    {"id": "BVA_05", "cat": "BVA", "input": "1.49", "expected": "1h 29m"},
    {"id": "BVA_06", "cat": "BVA", "input": "1.50", "expected": "1h 30m"},
    {"id": "BVA_07", "cat": "BVA", "input": "1.99", "expected": "1h 59m"},
    {"id": "BVA_08", "cat": "BVA", "input": "1.999", "expected": "2h 0m"},
    {"id": "BVA_09", "cat": "BVA", "input": "23.98", "expected": "23h 59m"},
    {"id": "BVA_10", "cat": "BVA", "input": "23.99", "expected": "23h 59m"},
    {"id": "BVA_11", "cat": "BVA", "input": "23.999", "expected": "24h 0m"},
    {"id": "BVA_12", "cat": "BVA", "input": "24.00", "expected": "24h 0m"},

    # Negative
    {"id": "NEG_01", "cat": "Negative", "input": "-1.00", "expected": "Reject negative value"},
    {"id": "NEG_02", "cat": "Negative", "input": "-0.99", "expected": "Reject negative value"},
    {"id": "NEG_03", "cat": "Negative", "input": "ABC", "expected": "Reject non-numeric input"},
    {"id": "NEG_04", "cat": "Negative", "input": "EMPTY", "expected": "Required field validation / placeholder"},
    {"id": "NEG_05", "cat": "Negative", "input": "@#$%", "expected": "Reject special characters"},
    {"id": "NEG_06", "cat": "Negative", "input": "23..99", "expected": "Reject invalid decimal format"},
    {"id": "NEG_07", "cat": "Negative", "input": "999999", "expected": "Validate maximum allowed hours"},
    {"id": "NEG_08", "cat": "Negative", "input": "NULL", "expected": "Handle according to field requirement"},
    {"id": "NEG_09", "cat": "Negative", "input": "23.999999999", "expected": "Validate precision and rounding"},
    {"id": "NEG_10", "cat": "Negative", "input": "24.01", "expected": "Validate maximum allowed hours"},
]

results = []

print("=== Starting Full Live UI Scenario Execution (36 Cases) ===", flush=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    
    # Login
    print("Navigating to login...", flush=True)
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
    page.wait_for_timeout(3000)
    
    # Go to template create
    print("Navigating to templates/create ...", flush=True)
    page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
    page.wait_for_timeout(3000)
    
    # Click Flexible card
    page.locator(".shift-type-card:has-text('Flexible')").first.click()
    page.wait_for_timeout(2000)
    
    # Toggle first day (Sun) ON
    switches = page.locator("p-inputswitch").all()
    switches[0].click()
    page.wait_for_timeout(1000)
    
    # Target input: day row input (the second input with placeholder 'hours')
    inps = page.locator("input[placeholder='hours']").all()
    target_inp = inps[1] if len(inps) > 1 else inps[0]
    print(f"Target day input identified: {target_inp}", flush=True)
    
    for item in scenarios:
        tc_id = item["id"]
        cat = item["cat"]
        inp_val = item["input"]
        exp = item["expected"]
        
        print(f"Executing [{tc_id}] ({cat}) -> Input: '{inp_val}' | Expected: '{exp}'", flush=True)
        
        try:
            target_inp.click()
            target_inp.fill("")
            
            if inp_val not in ["EMPTY", "NULL"]:
                target_inp.fill(str(inp_val))
                
            target_inp.dispatch_event("input")
            target_inp.dispatch_event("change")
            target_inp.press("Tab")
            page.wait_for_timeout(400)
            
            actual_val = target_inp.input_value()
            
            # Read row duration
            dur_els = page.locator("text=/\\d+h \\d+m/").all()
            actual_dur = dur_els[0].inner_text().strip() if len(dur_els) > 0 else "N/A"
            
            # Check footer
            footer_el = page.locator("text=/Total Duration/").first
            footer_text = footer_el.inner_text().strip() if footer_el.is_visible() else "N/A"
            
            # Evaluate status
            if cat in ["Positive", "BVA"]:
                # Normalize spaces (e.g. '0h 0m' vs '0h 00m')
                norm_exp = exp.replace("0m", "00m").replace("1m", "01m").replace("2m", "02m").replace("3m", "03m").replace("4m", "04m").replace("5m", "05m").replace("6m", "06m").replace("7m", "07m").replace("8m", "08m").replace("9m", "09m")
                norm_act = actual_dur
                
                # Check match
                if exp in actual_dur or norm_exp == norm_act or exp.replace(" ", "") == actual_dur.replace(" ", ""):
                    status = "PASS"
                else:
                    status = "FAIL / CALCULATION MISMATCH"
            else: # Negative
                if inp_val in ["-1.00", "-0.99"] and "-" in actual_val:
                    status = "FAIL (Negative Accepted)"
                elif inp_val in ["ABC", "@#$%"] and actual_val in ["ABC", "@#$%"]:
                    status = "FAIL (Non-numeric Accepted)"
                elif inp_val in ["999999", "24.01"] and (actual_val in ["999999", "24.01"] or int(actual_dur.split("h")[0]) > 24):
                    status = "FAIL (Out-of-Bounds Accepted)"
                elif inp_val == "23..99" and actual_val == "23..99":
                    status = "FAIL (Malformed Decimal Accepted)"
                elif inp_val in ["EMPTY", "NULL"] and actual_val == "0":
                    status = "COERCED TO 0 (Bug UI-DEFECT-32)"
                else:
                    status = "EVALUATE"
                    
            print(f"  -> Actual Input: '{actual_val}' | Actual Duration: '{actual_dur}' | Status: {status}", flush=True)
            
            results.append({
                "tc_id": tc_id,
                "category": cat,
                "input": inp_val,
                "expected": exp,
                "actual_input": actual_val,
                "actual_duration": actual_dur,
                "footer": footer_text,
                "status": status
            })
            
        except Exception as e:
            print(f"  -> Error: {e}", flush=True)
            results.append({
                "tc_id": tc_id,
                "category": cat,
                "input": inp_val,
                "expected": exp,
                "actual_input": "ERROR",
                "actual_duration": str(e),
                "footer": "N/A",
                "status": "ERROR"
            })
            
    # Save final screenshot
    page.screenshot(path="scratch/final_all_36_scenarios_screen.png", full_page=True)
    browser.close()

# Save JSON results
with open("scratch/live_ui_36_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

print("\n=== All 36 Scenarios Completed! Saved to scratch/live_ui_36_results.json ===", flush=True)
