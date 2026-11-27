# -*- coding: utf-8 -*-
from PIL import Image

im = Image.open("scratch/overtime_audit/01_overtime_landing_en.png")
print("Landing size:", im.size)
# Crop center of the page where policy tabs and table/empty state live
crop_center = im.crop((250, 100, 1550, 800))
crop_center.save("scratch/overtime_audit/landing_center_crop.png")
print("Saved landing_center_crop.png")
