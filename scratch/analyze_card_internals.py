from PIL import Image
import numpy as np

act = Image.open("d:/Code/Attendance Testing/scratch/crop_act_card.png")
exp = Image.open("d:/Code/Attendance Testing/scratch/crop_exp_card.png")

print("Actual card dimensions:", act.size)
print("Expected card dimensions:", exp.size)

# Let's inspect the divider lines
# In act:
act_np = np.array(act.convert("L"))
# In exp:
exp_np = np.array(exp.convert("L"))

# Let's find rows with horizontal lines (low variance, darker than background)
print("Act shape:", act_np.shape)
print("Exp shape:", exp_np.shape)
