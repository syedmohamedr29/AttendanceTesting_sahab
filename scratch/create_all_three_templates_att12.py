# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
import json
import time

def run_att12_suite():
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
        # SUITE 1: FIXED SHIFT TEMPLATE ON ATTENDANCE 12
        # -------------------------------------------------------------
        print("\n=== 1. CREATING FIXED SHIFT TEMPLATE ===")
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
        page.wait_for_timeout(3000)
        
        # Fill details
        page.locator("input[placeholder*='General Shift']").first.fill("Fixed Regular 09-17")
        page.locator("input[placeholder*='الإسكان']").first.fill("وردية ثابتة 09-17")
        code_inp = page.locator("input[placeholder*='GENSH01']").first
        code_inp.fill("FIXREG1")
        page.locator("input[placeholder*='General Shift']").first.click()
        page.wait_for_timeout(1000)
        
        select_att12_location()
        
        # Enable Mon to Thu (indices 1 to 4)
        for day_idx in [1, 2, 3, 4]:
            page.locator(f"[data-test-id='aTableSwitch{day_idx}'] .p-inputswitch-slider").first.click()
            page.wait_for_timeout(300)
            # Set Start 09:00 AM
            s_inp = page.locator(f"[data-test-id='aStartTime{day_idx}'] input").first
            s_inp.click()
            page.wait_for_timeout(150)
            nh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
            for _ in range(9): nh.click(); page.wait_for_timeout(20)
            page.locator(f"[data-test-id='aTableDayText{day_idx}']").first.click()
            page.wait_for_timeout(150)
            # Set End 05:00 PM
            e_inp = page.locator(f"[data-test-id='aEndTime{day_idx}'] input").first
            e_inp.click()
            page.wait_for_timeout(150)
            enh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
            for _ in range(5): enh.click(); page.wait_for_timeout(20)
            page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
            page.wait_for_timeout(150)
            page.locator(f"[data-test-id='aTableDayText{day_idx}']").first.click()
            page.wait_for_timeout(200)
            
        page.screenshot(path="d:/Code/Attendance Testing/scratch/att12_fixed_ready.png", full_page=True)
        print("Fixed form filled. Submitting...")
        add_btn = page.locator("button:has-text('Add Shift')").first
        add_btn.click()
        page.wait_for_timeout(4000)
        
        page.screenshot(path="d:/Code/Attendance Testing/scratch/att12_fixed_submitted.png", full_page=True)
        print("URL after Fixed submission:", page.url)
        toasts = page.locator(".p-toast, .p-toast-message").all_inner_texts()
        print("Toasts:", [t.strip() for t in toasts if t.strip()])
        results["fixed_created"] = "Success" if "ShiftsRotation" in page.url and "create" not in page.url else "Failed"

        # -------------------------------------------------------------
        # SUITE 2: SPLIT SHIFT TEMPLATE ON ATTENDANCE 12
        # -------------------------------------------------------------
        print("\n=== 2. CREATING SPLIT SHIFT TEMPLATE ===")
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
        page.wait_for_timeout(3000)
        
        page.locator("button:has-text('Split Shift')").first.click()
        page.wait_for_timeout(1000)
        
        page.locator("input[placeholder*='General Shift']").first.fill("Split Morning Evening")
        page.locator("input[placeholder*='الإسكان']").first.fill("وردية مقسمة صباح ومساء")
        code_inp = page.locator("input[placeholder*='GENSH01']").first
        code_inp.fill("SPLTM12")
        page.locator("input[placeholder*='General Shift']").first.click()
        page.wait_for_timeout(1000)
        
        select_att12_location()
        
        # Toggle Monday
        page.locator("[data-test-id='aSplitShiftTableSwitch1'] .p-inputswitch-slider").first.click()
        page.wait_for_timeout(1000)
        
        # In Split Shift, there are inputs for start/end
        split_inps = page.locator("[data-test-id='aDay1'] input[placeholder='Start'], [data-test-id='aDay1'] input[placeholder='End']").all()
        print("Split Monday time inputs:", len(split_inps))
        if len(split_inps) >= 4:
            # Slot 1: 08:00 AM to 12:00 PM
            split_inps[0].click()
            page.wait_for_timeout(150)
            nh = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
            for _ in range(8): nh.click(); page.wait_for_timeout(20)
            page.locator("body").click()
            page.wait_for_timeout(150)
            
            split_inps[1].click()
            page.wait_for_timeout(150)
            page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
            page.locator("body").click()
            page.wait_for_timeout(150)
            
            # Slot 2: 04:00 PM to 08:00 PM
            split_inps[2].click()
            page.wait_for_timeout(150)
            nh2 = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
            for _ in range(4): nh2.click(); page.wait_for_timeout(20)
            page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
            page.locator("body").click()
            page.wait_for_timeout(150)
            
            split_inps[3].click()
            page.wait_for_timeout(150)
            enh2 = page.locator(".p-datepicker:visible button[aria-label='Next Hour']").first
            for _ in range(8): enh2.click(); page.wait_for_timeout(20)
            page.locator(".p-datepicker:visible button[aria-label='pm']").first.click()
            page.locator("body").click()
            page.wait_for_timeout(200)
            
        page.screenshot(path="d:/Code/Attendance Testing/scratch/att12_split_ready.png", full_page=True)
        add_btn = page.locator("button:has-text('Add Shift')").first
        print("Is Add Shift enabled for Split?", add_btn.is_enabled())
        if add_btn.is_enabled():
            add_btn.click()
            page.wait_for_timeout(4000)
            print("URL after Split submission:", page.url)
            page.screenshot(path="d:/Code/Attendance Testing/scratch/att12_split_submitted.png", full_page=True)
            results["split_created"] = "Success" if "ShiftsRotation" in page.url and "create" not in page.url else "Failed"
        else:
            results["split_created"] = "Disabled Button"

        # -------------------------------------------------------------
        # SUITE 3: FLEXIBLE SHIFT TEMPLATE ON ATTENDANCE 12
        # -------------------------------------------------------------
        print("\n=== 3. CREATING FLEXIBLE SHIFT TEMPLATE ===")
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation/templates/create", wait_until="networkidle")
        page.wait_for_timeout(3000)
        
        page.locator("button:has-text('Flexible')").first.click()
        page.wait_for_timeout(1000)
        
        page.locator("input[placeholder*='General Shift']").first.fill("Flexi 8H Template")
        page.locator("input[placeholder*='الإسكان']").first.fill("وردية مرنة 8 ساعات")
        code_inp = page.locator("input[placeholder*='GENSH01']").first
        code_inp.fill("FLX0812")
        page.locator("input[placeholder*='General Shift']").first.click()
        page.wait_for_timeout(1000)
        
        select_att12_location()
        
        # Fill hours per day input
        h_inp = page.locator("input[placeholder*='hour'], input[type='number'], p-inputnumber input").first
        if h_inp.is_visible():
            h_inp.fill("8")
            page.wait_for_timeout(300)
            
        # Enable switches for Sun, Mon, Tue, Wed, Thu
        for s_idx in range(5):
            sw = page.locator(f"[data-test-id*='Switch{s_idx}'] .p-inputswitch-slider").first
            if sw.is_visible():
                sw.click()
                page.wait_for_timeout(200)
                
        page.screenshot(path="d:/Code/Attendance Testing/scratch/att12_flexi_ready.png", full_page=True)
        add_btn = page.locator("button:has-text('Add Shift')").first
        print("Is Add Shift enabled for Flexible?", add_btn.is_enabled())
        if add_btn.is_enabled():
            add_btn.click()
            page.wait_for_timeout(4000)
            print("URL after Flexible submission:", page.url)
            page.screenshot(path="d:/Code/Attendance Testing/scratch/att12_flexi_submitted.png", full_page=True)
            results["flexible_created"] = "Success" if "ShiftsRotation" in page.url and "create" not in page.url else "Failed"
        else:
            results["flexible_created"] = "Disabled Button"

        # -------------------------------------------------------------
        # SUITE 4: INSPECT TEMPLATES LIST & OPEN EDIT
        # -------------------------------------------------------------
        print("\n=== 4. INSPECTING TEMPLATES LIST & EDIT PRE-POPULATION ===")
        page.goto("https://sp.dev.zoolwork.com/attendance/ShiftsRotation?view=templates&tab=regular", wait_until="networkidle")
        page.wait_for_timeout(3000)
        page.screenshot(path="d:/Code/Attendance Testing/scratch/att12_templates_list_final.png", full_page=True)
        
        # Check cards on page
        template_cards = page.locator(".template-card, .p-card, div.border-round-lg:has(button)").all()
        print("Template cards found:", len(template_cards))
        for i, tc in enumerate(template_cards[:6]):
            print(f"Card {i}:\n", tc.inner_text().strip().replace('\n', ' | ')[:150])
            
        # Click more/edit menu on first template card
        menu_btn = page.locator("button[aria-label*='more'], button.p-button-rounded, .p-menu-item, button:has(i.pi-ellipsis-v), button:has(svg)").all()
        print("Potential action buttons found:", len(menu_btn))
        
        browser.close()
        
    with open("scratch/att12_suite_results.json", "w") as f:
        json.dump(results, f, indent=2)

if __name__ == "__main__":
    run_att12_suite()
