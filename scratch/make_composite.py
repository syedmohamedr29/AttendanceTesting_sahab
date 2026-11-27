from PIL import Image

exp = Image.open("d:/Code/Attendance Testing/scratch/crop_inside_exp.png")
act = Image.open("d:/Code/Attendance Testing/scratch/crop_inside_act.png")

print(f"Exp: {exp.size}, Act: {act.size}")

# Let's save a single composite comparing exp and act side by side, annotated!
canvas = Image.new("RGB", (exp.width + act.width + 40, max(exp.height, act.height) + 60), (255, 255, 255))
canvas.paste(exp, (20, 40))
canvas.paste(act, (exp.width + 40, 40))

canvas.save("d:/Code/Attendance Testing/scratch/comparison_composite.png")
print("Saved comparison composite!")
