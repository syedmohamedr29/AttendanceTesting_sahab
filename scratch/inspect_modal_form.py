# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 950})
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
    page.wait_for_url(lambda u: "auth8.dev.zoolwork.com" not in u, timeout=30000)
    page.wait_for_timeout(3000)

    page.locator("text='Attendance 1'").first.click()
    page.wait_for_timeout(1000)
    page.locator("text='Attendance 12'").first.click()
    page.wait_for_timeout(3000)

    page.locator("text='My Company'").first.click()
    page.wait_for_timeout(2000)
    page.locator("text='Company Holiday List'").first.click()
    page.wait_for_timeout(4000)

    page.locator("button:has-text('Add Holidays')").last.click()
    page.wait_for_timeout(2000)

    modal = page.locator(".p-dialog").first

    # Inspect inputs and form
    inps = modal.locator("input").all()
    print("Inputs found in modal:", len(inps))
    for i, inp in enumerate(inps):
        print(f"Input {i}: placeholder={inp.get_attribute('placeholder')}, val={inp.input_value()}, class={inp.get_attribute('class')}")

    # Now let's try typing into each input and see what Angular form group receives
    print("\nFilling fields...")
    name_inp = inps[0]
    name_inp.type("Saudi National Day", delay=50)

    # Type dropdown
    type_dropdown = modal.locator("p-dropdown").first
    type_dropdown.click()
    page.wait_for_timeout(500)
    page.locator(".p-dropdown-item:has-text('National Holiday')").first.click()
    page.wait_for_timeout(500)

    # Click datepicker 0
    date0 = inps[1]
    date0.click()
    page.wait_for_timeout(500)
    # Check if p-calendar popup opened
    cal_popup = page.locator(".p-datepicker, .p-calendar-panel").first
    print("Calendar 0 popup opened:", cal_popup.is_visible())
    if cal_popup.is_visible():
        # click a day, e.g. 23 or any day
        day = cal_popup.locator("span:not(.p-disabled)").first
        print("Selecting day:", day.inner_text().strip())
        day.click()
        page.wait_for_timeout(500)

    # Click datepicker 1
    date1 = inps[2]
    date1.click()
    page.wait_for_timeout(500)
    cal_popup1 = page.locator(".p-datepicker, .p-calendar-panel").first
    print("Calendar 1 popup opened:", cal_popup1.is_visible())
    if cal_popup1.is_visible():
        day1 = cal_popup1.locator("span:not(.p-disabled)").first
        print("Selecting day:", day1.inner_text().strip())
        day1.click()
        page.wait_for_timeout(500)

    print("\nAfter selection, inputs status:")
    for i, inp in enumerate(inps):
        print(f"Input {i}: val={inp.input_value()}, class={inp.get_attribute('class')}")

    # Check Submit button
    sub_btn = modal.locator("button:has-text('Submit')").first
    print("Submit button disabled?:", sub_btn.is_disabled())

    # Click Submit
    print("Clicking Submit button...")
    sub_btn.click()
    page.wait_for_timeout(3000)

    # Check if modal is still open
    print("Modal visible after submit?:", modal.is_visible())

    browser.close()
