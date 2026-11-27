from PIL import Image
import numpy as np

# Load original full images
act = Image.open(r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003396981_59754ed9.png")
exp = Image.open(r"C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795003415221_a4fd71af.png")

# Let's crop exact card bounding boxes
# In act, the card white box is inside the red circle
# Let's find white card background in act and exp
act_gray = np.array(act.convert('L'))
exp_gray = np.array(exp.convert('L'))

print("Act shape:", act_gray.shape)
print("Exp shape:", exp_gray.shape)
