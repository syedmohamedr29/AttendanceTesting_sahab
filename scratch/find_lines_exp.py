from PIL import Image
import numpy as np

im = Image.open('d:/Code/Attendance Testing/scratch/side_by_side_exp.png')
arr = np.array(im.convert('L'))

# Let's find horizontal line positions
# A horizontal line has many dark pixels in a single row
for y in range(arr.shape[0]):
    row = arr[y, :]
    dark_count = np.sum(row < 235)
    if dark_count > 100:
        print(f"Row {y}: dark pixels = {dark_count}, min = {np.min(row)}, mean = {np.mean(row):.1f}")
