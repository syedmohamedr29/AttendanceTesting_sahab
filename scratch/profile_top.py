from PIL import Image
import numpy as np

exp_top = Image.open("d:/Code/Attendance Testing/scratch/exp_top.png").convert("L")
act_top = Image.open("d:/Code/Attendance Testing/scratch/act_top.png").convert("L")

print("exp_top size:", exp_top.size)
print("act_top size:", act_top.size)

# In exp_top, let's find the vertical profile of dark text
exp_arr = np.array(exp_top)
act_arr = np.array(act_top)

print("exp_top mean per row:")
for y in range(0, exp_arr.shape[0], 5):
    print(f"y={y}: min={np.min(exp_arr[y])}, mean={np.mean(exp_arr[y]):.1f}")

print("\nact_top mean per row:")
for y in range(0, act_arr.shape[0], 5):
    print(f"y={y}: min={np.min(act_arr[y])}, mean={np.mean(act_arr[y]):.1f}")
