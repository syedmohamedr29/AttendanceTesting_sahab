# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

p_crop = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795516584432_ced399c4.png"
p_full = r"C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795516596027_6ab6205d.png"
out_path = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated\annotated_break_policy_unlocalized_arabic.png"

im_crop = Image.open(p_crop)
im_full = Image.open(p_full)

canvas = Image.new("RGB", (1400, 1020), color="#F4F5F7")
draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_section = ImageFont.truetype("arialbd.ttf", 15)
    font_bold = ImageFont.truetype("arialbd.ttf", 12)
    font_reg = ImageFont.truetype("arial.ttf", 11)
except Exception:
    font_title = font_section = font_bold = font_reg = ImageFont.load_default()

# Header Banner
draw.rectangle([(0, 0), (1400, 50)], fill="#DE350B")
draw.text((20, 14), "UI-DEFECT-77: Break Policy Drawer & Toast Completely Unlocalized in Arabic Mode", fill="#FFFFFF", font=font_title)

# --- LEFT PANEL: FULL SCREEN CONTEXT & UNLOCALIZED TOAST ---
draw.rectangle([(20, 65), (690, 750)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 65), (690, 105)], fill="#FFEBE6")
draw.text((35, 74), "PORTAL IN ARABIC LOCALE (Full View with Toast Notification)", fill="#DE350B", font=font_section)

# Crop the top-right toast area from full screen
full_w, full_h = im_full.size
# Toast is in top-right: x: 0.65 to 1.0, y: 0.0 to 0.35
toast_crop = im_full.crop((int(full_w * 0.65), int(full_h * 0.05), full_w, int(full_h * 0.35)))
# Drawer on left: x: 0.0 to 0.45
drawer_crop = im_full.crop((0, 0, int(full_w * 0.42), full_h))

# Paste full screen view resized
full_target_w = 640
full_target_h = int(full_h * (full_target_w / full_w))
full_resized = im_full.resize((full_target_w, full_target_h), Image.Resampling.LANCZOS)
canvas.paste(full_resized, (35, 115))

# Enlarged Toast Box
draw.rectangle([(35, 115 + full_target_h + 20), (675, 735)], fill="#FFEBE6", outline="#DE350B", width=2)
draw.text((50, 115 + full_target_h + 30), "CRITICAL TOAST LOCALIZATION DEFECT:", fill="#BF2600", font=font_bold)
draw.text((50, 115 + full_target_h + 55), "1. Title is in Arabic ('خطأ') but message body is PURE ENGLISH:", fill="#172B4D", font=font_bold)
draw.text((65, 115 + full_target_h + 75), "Displayed: 'خطأ / Please enter a policy name'\nExpected: 'خطأ / يرجى إدخال اسم السياسة'", fill="#DE350B", font=font_bold)
draw.text((50, 115 + full_target_h + 120), "2. Complete Breakdown of RTL Multi-Language Consistency:", fill="#172B4D", font=font_bold)
draw.text((65, 115 + full_target_h + 140), "While the sidebar, background page, and bottom buttons ('إنشاء', 'إلغاء')\nare translated to Arabic, the entire drawer contents and toast text\nremain hardcoded in English.", fill="#42526E", font=font_reg)

# Paste enlarged toast crop
tw = 320
th = int(toast_crop.height * (tw / toast_crop.width))
canvas.paste(toast_crop.resize((tw, th), Image.Resampling.LANCZOS), (330, 115 + full_target_h + 35))


# --- RIGHT PANEL: DETAILED DRAWER UNLOCALIZED ELEMENTS ---
draw.rectangle([(710, 65), (1380, 750)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(710, 65), (1380, 105)], fill="#FFEBE6")
draw.text((725, 74), "BREAK POLICY DRAWER: 7 UNLOCALIZED HARDCODED STRINGS", fill="#DE350B", font=font_section)

crop_target_h = 630
crop_target_w = int(im_crop.width * (crop_target_h / im_crop.height))
crop_resized = im_crop.resize((crop_target_w, crop_target_h), Image.Resampling.LANCZOS)
canvas.paste(crop_resized, (725, 115))

# Draw Red Boxes & Arrows on Right side
# 1. Drawer Title
draw.rectangle([(1020, 125), (1200, 155)], outline="#DE350B", width=2)
draw.text((1205, 130), "<-- [1] 'Create Break Policy'", fill="#DE350B", font=font_bold)

# 2. Policy Name Label
draw.rectangle([(1080, 200), (1200, 225)], outline="#DE350B", width=2)
draw.text((1205, 205), "<-- [2] 'Policy Name'", fill="#DE350B", font=font_bold)

# 3. Breaks Title
draw.rectangle([(1120, 355), (1200, 380)], outline="#DE350B", width=2)
draw.text((1205, 360), "<-- [3] 'Breaks'", fill="#DE350B", font=font_bold)

# 4. Table Headers
draw.rectangle([(850, 385), (1190, 410)], outline="#DE350B", width=2)
draw.text((1205, 390), "<-- [4] 'Duration', 'Type', 'Name'", fill="#DE350B", font=font_bold)

# 5. Add Break Link
draw.rectangle([(1080, 495), (1190, 520)], outline="#DE350B", width=2)
draw.text((1205, 500), "<-- [5] 'Add Break +' (untranslated)", fill="#DE350B", font=font_bold)

# 6. Total Duration Label & Units
draw.rectangle([(980, 545), (1190, 575)], outline="#DE350B", width=2)
draw.text((1205, 550), "<-- [6] 'Total Duration' & 'Mins 0'", fill="#DE350B", font=font_bold)


# --- BOTTOM SUMMARY CARD ---
draw.rectangle([(20, 765), (1380, 1005)], fill="#FFFFFF", outline="#DFE1E6", width=1)
draw.rectangle([(20, 765), (1380, 795)], fill="#F4F5F7")
draw.text((35, 773), "LOCALIZATION DEFECT AUDIT MATRIX (ENGLISH AS-IS VS EXPECTED ARABIC)", fill="#172B4D", font=font_bold)

# Column 1
draw.text((35, 805), "1. Drawer Header Title: 'Create Break Policy'", fill="#172B4D", font=font_bold)
draw.text((50, 822), "- Actual: Left completely unlocalized in English.", fill="#DE350B", font=font_reg)
draw.text((50, 837), "- Expected: Localized to 'إنشاء سياسة استراحة' matching portal language setting.", fill="#006644", font=font_reg)

draw.text((35, 860), "2. Field & Section Labels: 'Policy Name' & 'Breaks'", fill="#172B4D", font=font_bold)
draw.text((50, 877), "- Actual: 'Policy Name' and 'Breaks' rendered in English.", fill="#DE350B", font=font_reg)
draw.text((50, 892), "- Expected: 'اسم السياسة' and 'فترات الاستراحة' / 'الاستراحات'.", fill="#006644", font=font_reg)

draw.text((35, 915), "3. Break Table Column Headers: 'Name', 'Type', 'Duration'", fill="#172B4D", font=font_bold)
draw.text((50, 932), "- Actual: Column headers remain in English inside the RTL table.", fill="#DE350B", font=font_reg)
draw.text((50, 947), "- Expected: 'الاسم', 'النوع', and 'المدة'.", fill="#006644", font=font_reg)

# Column 2
draw.text((725, 805), "4. Primary Action Link: 'Add Break +'", fill="#172B4D", font=font_bold)
draw.text((740, 822), "- Actual: Action text displayed in English as 'Add Break +'.", fill="#DE350B", font=font_reg)
draw.text((740, 837), "- Expected: Localized to '+ إضافة استراحة'.", fill="#006644", font=font_reg)

draw.text((725, 860), "5. Calculation Summary & Units: 'Total Duration' & 'Mins 30' / 'Mins 0'", fill="#172B4D", font=font_bold)
draw.text((740, 877), "- Actual: English label 'Total Duration' and reverse-ordered English unit 'Mins 30'.", fill="#DE350B", font=font_reg)
draw.text((740, 892), "- Expected: 'إجمالي المدة' and Arabic formatted duration '30 دقيقة' / '0 دقيقة'.", fill="#006644", font=font_reg)

draw.text((725, 915), "6. Validation Toast Body: 'Please enter a policy name'", fill="#172B4D", font=font_bold)
draw.text((740, 932), "- Actual: Title translated ('خطأ') but body text hardcoded in English.", fill="#DE350B", font=font_reg)
draw.text((740, 947), "- Expected: Fully localized toast message: 'يرجى إدخال اسم السياسة'.", fill="#006644", font=font_reg)

canvas.save(out_path)
print("Saved localization annotated screenshot:", out_path)
