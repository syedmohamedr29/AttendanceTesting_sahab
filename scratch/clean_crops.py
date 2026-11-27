from PIL import Image

# In media_1795003415221_a4fd71af.png:
# Let's see the entire right side of the screen
im_exp = Image.open(r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003415221_a4fd71af.png")
# The card inside is white
# Let's crop x: 740 to 965, y: 200 to 510
crop_inside_exp = im_exp.crop((740, 200, 965, 510))
crop_inside_exp.save("d:/Code/Attendance Testing/scratch/crop_inside_exp.png")

# In media_1795003396981_59754ed9.png:
im_act = Image.open(r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003396981_59754ed9.png")
# Inside the red circle
crop_inside_act = im_act.crop((718, 125, 870, 275))
crop_inside_act.save("d:/Code/Attendance Testing/scratch/crop_inside_act.png")

print("Saved clean inside crops!")
