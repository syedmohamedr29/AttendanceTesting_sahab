# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

RECHECK_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots\recheck_company"
ANNOTATED_DIR = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated"
os.makedirs(ANNOTATED_DIR, exist_ok=True)

def create_composite():
    print("=== Creating Detailed Crash Evidence Composite ===", flush=True)
    p_dropdown = os.path.join(RECHECK_DIR, "02_dropdown_opened.png")
    p_crash = os.path.join(RECHECK_DIR, "04_after_click_4s.png")
    
    im_drop = Image.open(p_dropdown).convert("RGB")
    im_crash = Image.open(p_crash).convert("RGB")
    
    # We want a side-by-side or stacked composite
    # Resize images to 900x534 each for clean viewing
    target_w, target_h = 800, 475
    im_drop_resized = im_drop.resize((target_w, target_h), Image.Resampling.LANCZOS)
    im_crash_resized = im_crash.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    # Draw red highlight on the dropdown image around the company selector
    draw_drop = ImageDraw.Draw(im_drop_resized)
    # The company dropdown is at the top left area
    # In 800x475, top left is around x: 10-180, y: 10-150
    for i in range(5):
        draw_drop.rectangle([10-i, 10-i, 200+i, 180+i], outline="red")
        
    # Draw dark error console overlay onto the crash image to clearly explain the blank screen
    draw_crash = ImageDraw.Draw(im_crash_resized)
    for i in range(6):
        draw_crash.rectangle([5-i, 5-i, target_w-5+i, target_h-5+i], outline="red")
        
    # Draw simulated error banner in center of the blank crash screen
    banner_x0, banner_y0, banner_x1, banner_y1 = 50, 100, target_w - 50, 380
    draw_crash.rectangle([banner_x0, banner_y0, banner_x1, banner_y1], fill="#2D2D2D", outline="red", width=3)
    
    # Add text inside banner
    font_large = ImageFont.load_default()
    
    texts = [
        "CRITICAL ERROR: Angular DOM Unmounted (Blank White Screen Crash)",
        "-------------------------------------------------------------------------",
        "Action: User clicked 'Attendance 12' in active company switcher",
        "Failed Endpoint: HTTP 404 https://auth8.dev.zoolwork.com/Error?httpStatusCode=404",
        "Uncaught Exception: SyntaxError: Unexpected token '<', '<!DOCTYPE '... is not valid JSON",
        "Root Cause: Client attempted response.json() on an HTML 404 error page",
        "Result: <app-root> unmounted -> Solid White Blank Screen (DOM length: 0)",
        "Recovery: Requires manual hard browser refresh (F5 / page.reload())"
    ]
    
    y = banner_y0 + 20
    for line in texts:
        color = "#FF5555" if "ERROR" in line or "Exception" in line else "#FFFFFF"
        if "Root Cause" in line or "Result" in line:
            color = "#FFFF55"
        draw_crash.text((banner_x0 + 20, y), line, fill=color, font=font_large)
        y += 28

    # Create side-by-side composite
    total_w = target_w * 2 + 30
    total_h = target_h + 80
    composite = Image.new("RGB", (total_w, total_h), "#1E1E1E")
    
    draw_comp = ImageDraw.Draw(composite)
    draw_comp.text((20, 15), "STEP 1: Dropdown Open (Selecting 'Attendance 12')", fill="#55FF55", font=font_large)
    draw_comp.text((target_w + 50, 15), "STEP 2: Immediate Crash Result (Blank Screen + Uncaught 404 JSON Error)", fill="#FF5555", font=font_large)
    
    composite.paste(im_drop_resized, (15, 50))
    composite.paste(im_crash_resized, (target_w + 30, 50))
    
    out_file = os.path.join(ANNOTATED_DIR, "annotated_actual_company_switch_crash.png")
    composite.save(out_file)
    print(f"[SUCCESS] Composite crash screenshot saved to: {out_file}", flush=True)

if __name__ == "__main__":
    create_composite()
