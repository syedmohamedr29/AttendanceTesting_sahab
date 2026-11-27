from PIL import Image
import numpy as np

# Load clean crops
act = Image.open("d:/Code/Attendance Testing/scratch/crop_inside_act.png")
exp = Image.open("d:/Code/Attendance Testing/scratch/crop_inside_exp.png")

print("Act size:", act.size)
print("Exp size:", exp.size)

# Let's save both scaled to same width or aligned
# Let's see all text in both
