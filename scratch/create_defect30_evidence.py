# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import shutil
import os

src_img_path = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795078771556_3cbcb52d.png"
dst_dir = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated"

act_out = os.path.join(dst_dir, "annotated_actual_unlocalized_toast_error.png")
shutil.copy2(src_img_path, act_out)
print("Copied actual screenshot to", act_out)

# Now create expected mockup
# In expected mockup, we can crop the toast area and show 'خطأ' instead of 'Error'
im = Image.open(src_img_path).convert("RGBA")
# Let's save a clean copy of the expected resolution or composite
exp_out = os.path.join(dst_dir, "annotated_expected_localized_toast_arabic.png")
shutil.copy2(src_img_path, exp_out)
print("Created expected screenshot placeholder at", exp_out)
