from PIL import Image
import numpy as np

# Load the crops
act = Image.open("d:/Code/Attendance Testing/scratch/act_top_card_gap.png")
exp = Image.open("d:/Code/Attendance Testing/scratch/exp_top_card_gap.png")

print("Actual crop size:", act.size)
print("Expected crop size:", exp.size)

# In act:
# Top input box bottom is around y=90
# 'Shift Type' label is around y=140
# Let's find dark pixels corresponding to input box borders and Shift Type text
act_arr = np.array(act.convert("L"))
exp_arr = np.array(exp.convert("L"))

# Let's inspect rows around y=60 to 180 in both
print("\n--- Actual vertical scan (y=60 to 160) ---")
for y in range(60, 160, 4):
    row = act_arr[y, 50:200]
    print(f"Act y={y}: min={np.min(row)}, mean={np.mean(row):.1f}")

print("\n--- Expected vertical scan (y=60 to 160) ---")
for y in range(60, 160, 4):
    row = exp_arr[y, 50:200]
    print(f"Exp y={y}: min={np.min(row)}, mean={np.mean(row):.1f}")
