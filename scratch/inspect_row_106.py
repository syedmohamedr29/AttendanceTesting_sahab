from PIL import Image

exp = Image.open("d:/Code/Attendance Testing/scratch/crop_inside_exp.png")
# Let's crop from y=80 to 140
exp.crop((0, 80, exp.width, 140)).save("d:/Code/Attendance Testing/scratch/exp_row_106.png")
print("Saved exp_row_106")
