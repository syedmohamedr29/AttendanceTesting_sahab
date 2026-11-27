# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

src_img_path = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795086369326_85c1ff51.png'
out_dir = 'D:/Code/Attendance Testing/UI Defects/screenshots/annotated'
os.makedirs(out_dir, exist_ok=True)

# Load base image
base = Image.open(src_img_path).convert("RGBA")
w, h = base.size

# --- 1. ACTUAL SCREENSHOT WITH RED CALLOUTS ---
act_img = base.copy()
draw = ImageDraw.Draw(act_img)

# Try loading fonts
try:
    font_bold = ImageFont.truetype("arialbd.ttf", 18)
    font_sub = ImageFont.truetype("arial.ttf", 14)
    font_code = ImageFont.truetype("consola.ttf", 13)
except:
    font_bold = ImageFont.load_default()
    font_sub = ImageFont.load_default()
    font_code = ImageFont.load_default()

# Box around error toast (top right)
# Toast is around x: 740..980, y: 110..200
draw.rectangle([(730, 105), (990, 205)], outline=(220, 38, 38, 255), width=3)
draw.rectangle([(730, 75), (990, 105)], fill=(220, 38, 38, 255))
draw.text((735, 80), "BUG: 'SomethingWentWrong' On Submit", fill=(255, 255, 255, 255), font=font_bold)

# Box around "Hours per week: 167.98" input
draw.rectangle([(260, 420), (395, 475)], outline=(220, 38, 38, 255), width=3)
draw.rectangle([(260, 390), (510, 420)], fill=(220, 38, 38, 255))
draw.text((265, 395), "Hours per week: 167.98h", fill=(255, 255, 255, 255), font=font_bold)

# Box around Summary Card "Total Weekly: 167h 59m"
draw.rectangle([(740, 200), (940, 230)], outline=(220, 38, 38, 255), width=2)

# Large banner overlay at bottom detailing payload bug
banner_h = 135
banner = Image.new("RGBA", (w, banner_h), (15, 23, 42, 240))
banner_draw = ImageDraw.Draw(banner)
banner_draw.rectangle([(0, 0), (w, 4)], fill=(220, 38, 38, 255))
banner_draw.text((20, 12), "CRITICAL PAYLOAD DEFECT: 'totalWorkDurationInMinutes' & 'workDurationInMinutes' NOT PASSED IN PAYLOAD", fill=(248, 113, 113, 255), font=font_bold)
banner_draw.text((20, 38), "• Root Cause in Angular Chunk 6992 (buildFlexibleTemplatePayload): In 'Per week' mode, day row inputs are hidden.", fill=(226, 232, 240, 255), font=sub if 'sub' in locals() else font_bold)
banner_draw.text((20, 58), "• sumTotals() sums empty slot fullMinutes (0) -> serializes totalWorkDurationInMinutes: 0 instead of 167.98 * 60 = 10079 mins!", fill=(254, 202, 202, 255), font=font_code)
banner_draw.text((20, 78), "• flexiTimeSlots sends workDurationInMinutes: 0 for all 7 days; master weekly hours input is completely ignored and dropped.", fill=(226, 232, 240, 255), font=font_code)
banner_draw.text((20, 98), "• Backend .NET 9 API Validator rejects totalWorkDurationInMinutes: 0 with HTTP 400 -> UI catches error and shows 'SomethingWentWrong'.", fill=(253, 164, 175, 255), font=font_code)

act_img.paste(banner, (0, h - banner_h), banner)

actual_out_path = os.path.join(out_dir, "annotated_actual_flexible_weekly_payload_missing_duration.png")
act_img.convert("RGB").save(actual_out_path, quality=95)
print(f"Saved actual annotated screenshot: {actual_out_path}")


# --- 2. EXPECTED SCREENSHOT WITH CONTRACT & FIGMA SPEC ---
exp_img = base.copy()
draw_exp = ImageDraw.Draw(exp_img)

# Cover the error toast with expected Figma V2 success toast
toast_w, toast_h = 320, 80
toast_bg = Image.new("RGBA", (toast_w, toast_h), (240, 253, 244, 255))
t_draw = ImageDraw.Draw(toast_bg)
t_draw.rectangle([(0, 0), (toast_w-1, toast_h-1)], outline=(187, 247, 208, 255), width=2)
# Green check icon circle
t_draw.ellipse([(15, 22), (45, 52)], fill=(34, 197, 94, 255))
t_draw.text((23, 26), "✓", fill=(255, 255, 255, 255), font=font_bold)
t_draw.text((55, 18), "Shift created successfully", fill=(22, 101, 52, 255), font=font_bold)
t_draw.text((55, 42), "Weekly flexible shift has been created.", fill=(21, 128, 61, 255), font=font_sub)
exp_img.paste(toast_bg, (700, 105))

# Green callout on "Hours per week: 167.98" input
draw_exp.rectangle([(260, 420), (395, 475)], outline=(34, 197, 94, 255), width=3)
draw_exp.rectangle([(260, 390), (510, 420)], fill=(34, 197, 94, 255))
draw_exp.text((265, 395), "Hours per week: 167.98h", fill=(255, 255, 255, 255), font=font_bold)

# Expected banner overlay at bottom detailing correct payload contract
banner_exp = Image.new("RGBA", (w, banner_h), (15, 23, 42, 240))
bexp_draw = ImageDraw.Draw(banner_exp)
bexp_draw.rectangle([(0, 0), (w, 4)], fill=(34, 197, 94, 255))
bexp_draw.text((20, 12), "EXPECTED SPECIFICATION: PROPER WEEKLY DURATION SERIALIZATION & CONTRACT CONFORMANCE", fill=(134, 239, 172, 255), font=font_bold)
bexp_draw.text((20, 38), "• In 'Per week' mode, totalWorkDurationInMinutes must be computed from weekly input: Math.round(weeklyHours * 60).", fill=(226, 232, 240, 255), font=font_bold)
bexp_draw.text((20, 58), "• For 167.98h -> totalWorkDurationInMinutes: 10079 (or 168.0h -> 10080 mins) passed to backend POST /worktemplates/flexi.", fill=(187, 247, 208, 255), font=font_code)
bexp_draw.text((20, 78), "• flexiTimeSlots transmits active days (isWorkingDay: true, recurrenceOfMonth: [1..5], workDurationInMinutes: 0 / distributed).", fill=(226, 232, 240, 255), font=font_code)
bexp_draw.text((20, 98), "• Backend accepts payload with HTTP 200/201 OK -> UI displays 'Shift created successfully' toast without error.", fill=(134, 239, 172, 255), font=font_code)

exp_img.paste(banner_exp, (0, h - banner_h), banner_exp)

expected_out_path = os.path.join(out_dir, "annotated_expected_flexible_weekly_payload_contract.png")
exp_img.convert("RGB").save(expected_out_path, quality=95)
print(f"Saved expected annotated screenshot: {expected_out_path}")
