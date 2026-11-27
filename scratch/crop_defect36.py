# -*- coding: utf-8 -*-
from PIL import Image

src_path = 'C:/Users/Comm-IT India/.gemini/antigravity/brain/65113ff1-ddbc-4539-afe6-44cf63216ecc/.user_uploaded/media_1795086369326_85c1ff51.png'
im = Image.open(src_path)
w, h = im.size

# 1. Error toast (top right)
toast = im.crop((int(w * 0.70), 0, w, int(h * 0.35)))
toast.save("scratch/crop_defect36_toast.png")

# 2. Hours per week input (middle left)
hours_inp = im.crop((int(w * 0.08), int(h * 0.25), int(w * 0.55), int(h * 0.55)))
hours_inp.save("scratch/crop_defect36_input.png")

# 3. Summary card (middle right)
summary = im.crop((int(w * 0.70), int(h * 0.25), w, int(h * 0.65)))
summary.save("scratch/crop_defect36_summary.png")

print("Crops saved successfully!")
