# -*- coding: utf-8 -*-
import shutil
import os

src_dir = r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded"
dst_dir = r"D:\Code\Attendance Testing\UI Defects\screenshots\annotated"

# Map the 4 user images
files = [
    ("media_1795079314855_c1e62333.jpg", "annotated_actual_work_schedule_flexible.png"),
    ("media_1795079299401_ec13e05c.jpg", "annotated_expected_work_schedule_flexible.png"),
    ("media_1795079147087_8223ef03.png", "annotated_actual_flexible_card_controls.png"),
    ("media_1795079214870_cc1cb530.png", "annotated_expected_flexible_card_controls.png")
]

for src_name, dst_name in files:
    src_path = os.path.join(src_dir, src_name)
    dst_path = os.path.join(dst_dir, dst_name)
    shutil.copy2(src_path, dst_path)
    print(f"Copied {src_name} -> {dst_name} (Size: {os.path.getsize(dst_path)} bytes)")
