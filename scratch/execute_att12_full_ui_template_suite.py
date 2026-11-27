# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import json
import time

def run_suite():
    results = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1600, "height": 1200})
        
        # 1. Login
        print("Logging in...")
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
        
        # 2. Switch to Attendance 12
        print("Switching to Attendance 12...")
        page.locator("text='Attendance 1'").first.click()
        page.wait_for_timeout(1000)
        page.locator("text='Attendance 12'").first.click()
        page.wait_for_timeout(3000)
        page.reload(wait_until="networkidle")
        page.wait_for_timeout(3000)
        
        # Helper: Select location Attendance 12 HQ
        def select_att12_location():
            loc_dd = page.locator("p-multiselect").first
            loc_dd.click()
            page.wait_for_timeout(600)
            opt = page.locator(".p-multiselect-panel .p-multiselect-item").first
            if opt.is_visible():
                print("Selecting location:", opt.inner_text().strip())
                opt.click()
                page.wait_for_timeout(300)
            page.locator("body").click()
            page.wait_for_timeout(500)

        # -------------------------------------------------------------
        # SUITE A: FIXED SHIFT TEMPLATE CREATION
        # -------------------------------------------------------------
        print("\n=== SUITE A: FIXED SHIFT TEMPLATE ===")
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
        page.wait_for_timeout(3000)
        
        # Fill details
        page.locator("input[placeholder*='General Shift']").first.fill("Fixed Std 09-17")
        page.locator("input[placeholder*='الإسكان']").first.fill("وردية ثابتة 9-17")
        code_inp = page.locator("input[placeholder*='GENSH01']").first
        code_inp.fill("FIXED12")
        page.locator("input[placeholder*='General Shift']").first.click() # blur
        page.wait_for_timeout(1000)
        
        # Select Location
        select_att12_location()
        
        # Enable Sun, Mon, Tue, Wed, Thu (indices 0 to 4)
        for day_idx in range(5):
            page.locator(f"[data-test-id='aTableSwitch{day_idx}'] .p-inputswitch-slider").first.click()
            page.wait_for_timeout(300)
            # Set Start 09:00 AM
            s_inp = page.locator(f"[data-test-id='aStartTime{day_idx}'] input").first
            s_inp.click()
            page.wait_for_timeout(200)
            nh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
            for _ in range(9):
                nh.click()
                page.wait_for_timeout(20)
            page.locator(f"[data-test-id='aTableDayText{day_idx}']").first.click()
            page.wait_for_timeout(200)
            # Set End 05:00 PM
            e_inp = page.locator(f"[data-test-id='aEndTime{day_idx}'] input").first
            e_inp.click()
            page.wait_for_timeout(200)
            enh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
            for _ in range(5):
                enh.click()
                page.wait_for_timeout(20)
            page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
            page.wait_for_timeout(150)
            page.locator(f"[data-test-id='aTableDayText{day_idx}']").first.click()
            page.wait_for_timeout(300)
            
        page.screenshot(path="d:/Code/Attendance Testing/scratch/fixed_filled_att12.png", full_page=True)
        print("Fixed form filled. Submitting...")
        add_btn = page.locator("button:has-text('Add Shift')").first
        add_btn.click()
        page.wait_for_timeout(4000)
        
        page.screenshot(path="d:/Code/Attendance Testing/scratch/fixed_post_submission_att12.png", full_page=True)
        print("URL after Fixed submission:", page.url)
        results["fixed_created_url"] = page.url
        
        # -------------------------------------------------------------
        # SUITE B: SPLIT SHIFT TEMPLATE CREATION
        # -------------------------------------------------------------
        print("\n=== SUITE B: SPLIT SHIFT TEMPLATE ===")
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
        page.wait_for_timeout(3000)
        
        # Click Split Shift button
        page.locator("button:has-text('Split Shift')").first.click()
        page.wait_for_timeout(1000)
        
        # Fill details
        page.locator("input[placeholder*='General Shift']").first.fill("Split Shift AM PM")
        page.locator("input[placeholder*='الإسكان']").first.fill("وردية مقسمة صباح ومساء")
        code_inp = page.locator("input[placeholder*='GENSH01']").first
        code_inp.fill("SPLIT12")
        page.locator("input[placeholder*='General Shift']").first.click()
        page.wait_for_timeout(1000)
        
        select_att12_location()
        
        # Enable Monday in Split Shift mode
        page.locator("[data-test-id='aSplitShiftTableSwitch1'] .p-inputswitch-slider").first.click()
        page.wait_for_timeout(1000)
        
        # Inspect and set times for split intervals on Monday
        time_inputs = page.locator("[data-test-id='aDay1'] input[placeholder='Start'], [data-test-id='aDay1'] input[placeholder='End']").all()
        print("Split Monday time inputs found:", len(time_inputs))
        if len(time_inputs) >= 4:
            # Slot 1: 09:00 AM to 01:00 PM
            time_inputs[0].click()
            page.wait_for_timeout(200)
            nh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
            for _ in range(9): nh.click(); page.wait_for_timeout(20)
            page.locator("body").click()
            page.wait_for_timeout(200)
            
            time_inputs[1].click()
            page.wait_for_timeout(200)
            enh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
            enh.click(); page.wait_for_timeout(20)
            page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
            page.locator("body").click()
            page.wait_for_timeout(200)
            
            # Slot 2: 05:00 PM to 09:00 PM
            time_inputs[2].click()
            page.wait_for_timeout(200)
            nh2 = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
            for _ in range(5): nh2.click(); page.wait_for_timeout(20)
            page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
            page.locator("body").click()
            page.wait_for_timeout(200)
            
            time_inputs[3].click()
            page.wait_for_timeout(200)
            enh2 = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
            for _ in range(9): enh2.click(); page.wait_for_timeout(20)
            page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
            page.locator("body").click()
            page.wait_for_timeout(200)
            
        page.screenshot(path="d:/Code/Attendance Testing/scratch/split_filled_att12.png", full_page=True)
        print("Split form filled. Submitting...")
        add_btn = page.locator("button:has-text('Add Shift')").first
        add_btn.click()
        page.wait_for_timeout(4000)
        
        page.screenshot(path="d:/Code/Attendance Testing/scratch/split_post_submission_att12.png", full_page=True)
        print("URL after Split submission:", page.url)
        results["split_created_url"] = page.url
        
        # -------------------------------------------------------------
        # SUITE C: FLEXIBLE SHIFT TEMPLATE CREATION
        # -------------------------------------------------------------
        print("\n=== SUITE C: FLEXIBLE SHIFT TEMPLATE ===")
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
        page.wait_for_timeout(3000)
        
        page.locator("button:has-text('Flexible')").first.click()
        page.wait_for_timeout(1000)
        
        page.locator("input[placeholder*='General Shift']").first.fill("Flexi Daily 8H")
        page.locator("input[placeholder*='الإسكان']").first.fill("وردية مرنة 8 ساعات")
        code_inp = page.locator("input[placeholder*='GENSH01']").first
        code_inp.fill("FLEXI12")
        page.locator("input[placeholder*='General Shift']").first.click()
        page.wait_for_timeout(1000)
        
        select_att12_location()
        
        # Enter hours per day (default 8 or fill input)
        hour_inp = page.locator("input[placeholder*='hour'], input[type='number'], p-inputnumber input").first
        if hour_inp.is_visible():
            hour_inp.fill("8")
            page.wait_for_timeout(300)
            
        # Enable Mon to Thu in Flexible
        for day_idx in [0, 1, 2, 3, 4]:
            sw = page.locator(f"[data-test-id*='Switch{day_idx}'] .p-inputswitch-slider, [data-test-id='aTableSwitch{day_idx}'] .p-inputswitch-slider").first
            if sw.is_visible():
                sw.click()
                page.wait_for_timeout(300)
                
        page.screenshot(path="d:/Code/Attendance Testing/scratch/flexible_filled_att12.png", full_page=True)
        print("Flexible form filled. Submitting...")
        add_btn = page.locator("button:has-text('Add Shift')").first
        add_btn.click()
        page.wait_for_timeout(4000)
        
        page.screenshot(path="d:/Code/Attendance Testing/scratch/flexible_post_submission_att12.png", full_page=True)
        print("URL after Flexible submission:", page.url)
        results["flexible_created_url"] = page.url
        
        # -------------------------------------------------------------
        # SUITE D: VERIFY TEMPLATES LIST & EDIT PRE-POPULATED DATA
        # -------------------------------------------------------------
        print("\n=== SUITE D: TEMPLATES LIST & EDIT PRE-POPULATION ===")
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(3000)
        page.screenshot(path="d:/Code/Attendance Testing/scratch/att12_templates_list.png", full_page=True)
        
        # Check cards on page
        cards = page.locator(".template-card, .p-card, tr.ng-star-inserted").all()
        print("Found cards/rows on templates list:", len(cards))
        for i, c in enumerate(cards):
            txt = c.inner_text().strip().replace('\n', ' ')
            print(f"Card {i}: {txt[:120]}")
            
        # Check action menu / Edit button on first card
        action_btns = page.locator("button:has-text('Edit'), .p-menu-item:has-text('Edit'), [icon*='pencil'], button[aria-label*='more'], button[aria-label*='action'], .action-btn").all()
        print("Action/edit buttons found:", len(action_btns))
        
        browser.close()
        
    with open("scratch/att12_suite_results.json", "w") as f:
        json.dump(results, f, indent=2)

if __name__ == "__main__":
    run_suite()
