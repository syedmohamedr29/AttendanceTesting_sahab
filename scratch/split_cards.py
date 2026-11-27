from PIL import Image

exp = Image.open("d:/Code/Attendance Testing/scratch/crop_inside_exp.png")
act = Image.open("d:/Code/Attendance Testing/scratch/crop_inside_act.png")

# Save top sections
exp.crop((0, 0, exp.width, int(exp.height * 0.4))).save("d:/Code/Attendance Testing/scratch/exp_top.png")
act.crop((0, 0, act.width, int(act.height * 0.4))).save("d:/Code/Attendance Testing/scratch/act_top.png")

# Save bottom sections
exp.crop((0, int(exp.height * 0.4), exp.width, exp.height)).save("d:/Code/Attendance Testing/scratch/exp_bottom.png")
act.crop((0, int(act.height * 0.4), act.width, act.height)).save("d:/Code/Attendance Testing/scratch/act_bottom.png")

print("Saved top and bottom splits!")
