from PIL import Image
import numpy as np

# Let's inspect rows with non-white pixels across columns in act vs exp
im_act = Image.open('d:/Code/Attendance Testing/scratch/side_by_side_act.png')
im_exp = Image.open('d:/Code/Attendance Testing/scratch/side_by_side_exp.png')

print("im_act size:", im_act.size)
print("im_exp size:", im_exp.size)
