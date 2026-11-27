from PIL import Image

# Load both full screenshots
act = Image.open(r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003396981_59754ed9.png")
exp = Image.open(r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003415221_a4fd71af.png")

# Let's save a clean side-by-side composite of the summary cards
# First locate the summary card in both
# In act (1024 x 564)
# Let's crop from x=690 to 880, y=110 to 420
crop_act = act.crop((690, 110, 880, 420))

# In exp (1024 x 597)
# Let's crop from x=710 to 980, y=180 to 540
crop_exp = exp.crop((710, 180, 980, 540))

crop_act.save("d:/Code/Attendance Testing/scratch/side_by_side_act.png")
crop_exp.save("d:/Code/Attendance Testing/scratch/side_by_side_exp.png")

print("Saved cropped cards")
