from PIL import Image
import numpy as np

exp = Image.open("d:/Code/Attendance Testing/scratch/crop_inside_exp.png").convert("L")
arr = np.array(exp)

print("Checking for horizontal lines across the entire card in Figma:")
for y in range(arr.shape[0]):
    row = arr[y]
    # A divider line would be a continuous gray line across most columns
    gray_pixels = np.sum((row < 245) & (row > 200))
    dark_pixels = np.sum(row <= 200)
    if gray_pixels > 50:
        print(f"Row {y}: gray={gray_pixels}, dark={dark_pixels}, min={np.min(row)}")

print("\nChecking in Actual:")
act = Image.open("d:/Code/Attendance Testing/scratch/crop_inside_act.png").convert("L")
arr_act = np.array(act)
for y in range(arr_act.shape[0]):
    row = arr_act[y]
    gray_pixels = np.sum((row < 245) & (row > 200))
    if gray_pixels > 50:
        print(f"Act Row {y}: gray={gray_pixels}, min={np.min(row)}")
