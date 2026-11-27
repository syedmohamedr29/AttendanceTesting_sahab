from PIL import Image, ImageDraw, ImageFont

im_act = Image.open(r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003396981_59754ed9.png")
im_exp = Image.open(r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003415221_a4fd71af.png")

# In actual:
# Bounding box of the summary card on live screen
# In 1024x564 image:
# card starts at x=717, y=120, width=155, height=145
# Let's crop x: 700 to 880, y: 110 to 280
crop_act_card = im_act.crop((710, 115, 875, 275))
crop_act_card.save("d:/Code/Attendance Testing/scratch/crop_act_card.png")

# In expected (Figma):
# In 1024x597 image:
# card starts at x=735, y=190, width=235, height=190
crop_exp_card = im_exp.crop((730, 190, 970, 385))
crop_exp_card.save("d:/Code/Attendance Testing/scratch/crop_exp_card.png")

print("Saved exact card crops")
