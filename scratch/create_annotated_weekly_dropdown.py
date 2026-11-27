import sys
from PIL import Image, ImageDraw, ImageFont

src_path = "C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795519741057_e2dc23c5.png"
dst_path = "UI Defects/screenshots/annotated/annotated_grace_period_weekly_dropdown_default.png"

img = Image.open(src_path).convert("RGB")
w, h = img.size

banner_h = 60
canvas = Image.new("RGB", (w, h + banner_h), (255, 255, 255))
canvas.paste(img, (0, banner_h))

draw = ImageDraw.Draw(canvas)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 20)
    font_bold = ImageFont.truetype("arialbd.ttf", 15)
    font_reg = ImageFont.truetype("arial.ttf", 14)
except Exception:
    font_title = ImageFont.load_default()
    font_bold = ImageFont.load_default()
    font_reg = ImageFont.load_default()

# Top banner
draw.rectangle([(0, 0), (w, banner_h)], fill=(217, 45, 32))
draw.text((20, 18), "UI-DEFECT-89: Frequency Dropdown Pre-Selected with 'Weekly' Instead of 'Select ∨'", fill=(255, 255, 255), font=font_title)

# Annotation callout box for the defect
badge_x0, badge_y0 = 350, 710 + banner_h
badge_x1, badge_y1 = 690, 810 + banner_h
draw.rectangle([(badge_x0, badge_y0), (badge_x1, badge_y1)], fill=(254, 243, 242), outline=(217, 45, 32), width=2)
draw.text((badge_x0 + 10, badge_y0 + 10), "DEFECT: Pre-selected by Default", fill=(180, 35, 24), font=font_bold)
draw.text((badge_x0 + 10, badge_y0 + 32), "• Hardcoded to 'Weekly' on modal open", fill=(52, 64, 84), font=font_reg)
draw.text((badge_x0 + 10, badge_y0 + 52), "• Expected: Unselected placeholder 'Select ∨'", fill=(52, 64, 84), font=font_reg)
draw.text((badge_x0 + 10, badge_y0 + 72), "• Peer dropdowns ('more than') correctly show 'Select'", fill=(2, 122, 72), font=font_reg)

# Pointer line from badge to Weekly dropdown
draw.line([(520, badge_y0), (520, 625 + banner_h)], fill=(217, 45, 32), width=3)

# Highlight that peer dropdowns are correct
callout2_x0, callout2_y0 = 40, 480 + banner_h
callout2_x1, callout2_y1 = 340, 560 + banner_h
draw.rectangle([(callout2_x0, callout2_y0), (callout2_x1, callout2_y1)], fill=(236, 253, 243), outline=(18, 183, 106), width=2)
draw.text((callout2_x0 + 10, callout2_y0 + 10), "CORRECT: Peer Dropdowns", fill=(2, 122, 72), font=font_bold)
draw.text((callout2_x0 + 10, callout2_y0 + 32), "• 'more than' defaults to 'Select ∨'", fill=(52, 64, 84), font=font_reg)
draw.text((callout2_x0 + 10, callout2_y0 + 52), "• 'Late check-in' defaults to 'Select ∨'", fill=(52, 64, 84), font=font_reg)

draw.line([(260, 560 + banner_h), (260, 600 + banner_h)], fill=(18, 183, 106), width=2)

canvas.save(dst_path)
print(f"[CREATED] {dst_path} ({w}x{h+banner_h})")
