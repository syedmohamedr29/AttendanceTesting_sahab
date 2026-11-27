# -*- coding: utf-8 -*-
from PIL import Image

im = Image.open("scratch/figma_policy/flows/overtime_flow.png")
print("overtime_flow.png size:", im.size)

# The flow typically has multiple screens side by side or vertically
# Let's see its aspect ratio and crop regions
w, h = im.size
print(f"Width={w}, Height={h}")

# Let's save a thumbnail or slice into 3 horizontal segments or 4 quadrants
step_w = w // 4
for i in range(4):
    crop_i = im.crop((i * step_w, 0, (i + 1) * step_w, h))
    crop_i.save(f"scratch/figma_policy/overtime_slice_{i+1}.png")

print("Saved overtime slices!")
