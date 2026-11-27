# -*- coding: utf-8 -*-
import shutil
from PIL import Image, ImageDraw, ImageFont

# Copy user image
shutil.copyfile('C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795155667874_eddb9c48.png', 'UI Defects/screenshots/actual_holiday_row_current_date_kebab_enabled.png')
print('Copied image to UI Defects/screenshots!')

im = Image.open('UI Defects/screenshots/actual_holiday_row_current_date_kebab_enabled.png').convert('RGB')
draw = ImageDraw.Draw(im)

# Box around Date: "20 Nov 2026"
# In im (1024, 588), date is around x=610..710, y=600..630? Let's check coordinates!
# Let's check red circle coordinates in im
