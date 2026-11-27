import asyncio
from playwright.async_api import async_playwright

async def inspect_code_field():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()
        
        # Login
        await page.goto("https://sp.dev.zoolwork.com/login")
        await page.wait_for_selector('input[type="email"]', timeout=20000)
        await page.fill('input[type="email"]', "syed.mohamed@comm-it.in")
        await page.fill('input[type="password"]', "Admin@123")
        await page.click('button[type="submit"]')
        await page.wait_for_url("**/organization/**", timeout=25000)
        
        # Navigate to create work schedule
        await page.goto("https://sp.dev.zoolwork.com/organization/company-schedule/work-schedule/create-work-schedule")
        await page.wait_for_load_state("networkidle")
        
        # Inspect short code input
        inputs = await page.query_selector_all('input')
        code_input = None
        for inp in inputs:
            ph = await inp.get_attribute("placeholder") or ""
            if "GENSH" in ph or "Code" in ph:
                code_input = inp
                break
                
        if code_input:
            placeholder = await code_input.get_attribute("placeholder")
            maxlength = await code_input.get_attribute("maxlength")
            classes = await code_input.get_attribute("class")
            print(f"Short Code Input: placeholder='{placeholder}', maxlength='{maxlength}', classes='{classes}'")
            
            # Check helper text
            parent = await code_input.evaluate_handle("el => el.closest('.col-12, .field, div')")
            text_content = await page.evaluate("el => el.innerText", parent)
            print("Parent container text:", text_content)
            
            # Type 4 chars and blur
            await code_input.fill("TEST")
            await page.keyboard.press("Tab")
            await page.wait_for_timeout(1000)
            
            classes_after = await code_input.get_attribute("class")
            print(f"Classes after 4 chars: {classes_after}")
            
            # Check if any error text appeared
            all_text_after = await page.evaluate("el => el.innerText", parent)
            print("Parent text after 4 chars:", all_text_after)
            
            # Check submit button
            submit_btn = await page.query_selector('button:has-text("Add Shift")')
            if submit_btn:
                print("Submit button disabled?", await submit_btn.is_disabled())
                
        else:
            print("Could not find code input")
            
        await browser.close()

if __name__ == "__main__":
    asyncio.run(inspect_code_field())
