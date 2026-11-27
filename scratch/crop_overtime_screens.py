# -*- coding: utf-8 -*-
from PIL import Image

im = Image.open("scratch/overtime_audit/04_overtime_create_toast.png")
print("Image size:", im.size)
# The toast is typically in top-right or top-center
# Let's crop top-right area
crop_top_right = im.crop((900, 0, 1600, 300))
crop_top_right.save("scratch/overtime_audit/toast_crop.png")

# Also let's crop the drawer/modal area (typically right half)
crop_drawer = im.crop((800, 0, 1600, 1050))
crop_drawer.save("scratch/overtime_audit/drawer_crop.png")
print("Crops saved successfully!")
