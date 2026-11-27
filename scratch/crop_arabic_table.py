# -*- coding: utf-8 -*-
from PIL import Image

im = Image.open("scratch/overtime_audit_results/verified_overtime_arabic_table.png")
print("Arabic image size:", im.size)
# Crop table area
crop_tbl = im.crop((200, 150, 1500, 700))
crop_tbl.save("scratch/overtime_audit_results/arabic_table_crop.png")
print("Saved arabic_table_crop.png!")
