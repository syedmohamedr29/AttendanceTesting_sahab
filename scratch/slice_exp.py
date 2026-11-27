from PIL import Image

exp_card = Image.open('d:/Code/Attendance Testing/scratch/side_by_side_exp.png')
# exp_card is 270 x 360
# Let's save slices vertically to see all text and sections
w, h = exp_card.size

for i in range(0, h, 40):
    box = (0, i, w, min(i + 45, h))
    exp_card.crop(box).save(f'd:/Code/Attendance Testing/scratch/exp_slice_{i}.png')

print("Slices saved!")
