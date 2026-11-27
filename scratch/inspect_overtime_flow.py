# -*- coding: utf-8 -*-
from PIL import Image

im = Image.open("scratch/figma_policy/flows/overtime_flow.png")
# Let's save a smaller overview to inspect
thumb = im.resize((1200, 675), Image.Resampling.LANCZOS)
thumb.save("scratch/figma_policy/overtime_overview.png")

# Let's inspect slice 1, 2, 3, 4 sizes and crop sub-areas
# Top half of slice 1 (Landing page / table)
s1 = Image.open("scratch/figma_policy/overtime_slice_1.png")
s1.crop((0, 0, 720, 900)).save("scratch/figma_policy/s1_top.png")

# Slice 2 (Create drawer / modal)
s2 = Image.open("scratch/figma_policy/overtime_slice_2.png")
s2.crop((0, 0, 720, 1200)).save("scratch/figma_policy/s2_drawer.png")

# Slice 3 (Toast / Table after create)
s3 = Image.open("scratch/figma_policy/overtime_slice_3.png")
s3.crop((0, 0, 720, 1200)).save("scratch/figma_policy/s3_toast_table.png")

# Slice 4 (Edit / Delete)
s4 = Image.open("scratch/figma_policy/overtime_slice_4.png")
s4.crop((0, 0, 720, 1200)).save("scratch/figma_policy/s4_edit_delete.png")

print("Cropped overview and sub-areas!")
