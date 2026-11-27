# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

img_path = 'UI Defects/screenshots/actual_past_year_misleading_empty_state_copy.png'
im = Image.open(img_path).convert('RGB')
draw = ImageDraw.Draw(im)

# 1. Box around Year Dropdown (2025)
# Dropdown is at ~ (50, 180, 120, 208)
draw.rectangle((48, 178, 122, 210), outline='red', width=3)

# 2. Box around empty state text
# Empty state text is ~ (420, 310, 610, 360)
draw.rectangle((415, 305, 615, 365), outline='red', width=3)

# 3. Callout Box below
callout = (250, 390, 850, 530)
draw.rectangle(callout, fill=(255, 240, 240), outline='red', width=2)

try:
    font_bold = ImageFont.truetype('arialbd.ttf', 15)
    font_reg = ImageFont.truetype('arial.ttf', 13)
except:
    font_bold = font_reg = ImageFont.load_default()

draw.text((265, 400), '🔴 DEFECT UI-DEFECT-50: Misleading Empty State Copy on Past Years', fill=(180, 0, 0), font=font_bold)
draw.text((265, 428), '• Selected Year: 2025 (Past Year) — Holidays cannot be added or modified for past years.', fill=(40, 40, 40), font=font_reg)
draw.text((265, 452), '• Contradictory Subtext: Instructs user \"Add holidays for the selected year.\" despite no CTA.', fill=(40, 40, 40), font=font_reg)
draw.text((265, 476), '• Expected Copy: Dynamic context-aware notice: \"No holidays were configured for 2025.\"', fill=(40, 40, 40), font=font_reg)
draw.text((265, 500), '• UX Impact: Eliminates user confusion by clarifying that past years are immutable/read-only.', fill=(40, 40, 40), font=font_reg)

# Line from dropdown to callout
draw.line([(85, 210), (85, 420), (250, 420)], fill='red', width=2)
draw.polygon([(80, 218), (90, 218), (85, 210)], fill='red')

# Line from empty state to callout
draw.line([(515, 365), (515, 390)], fill='red', width=2)
draw.polygon([(510, 382), (520, 382), (515, 390)], fill='red')

out_path = 'UI Defects/screenshots/annotated/annotated_actual_past_year_misleading_empty_state_copy.png'
im.save(out_path)
print(f'Annotated screenshot saved to {out_path}')
