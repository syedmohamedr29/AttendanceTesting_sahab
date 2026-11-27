from PIL import Image

src = r'C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.user_uploaded\media_1795090664764_40858028.png'
img = Image.open(src)
w, h = img.size

# Row 1: Add Holiday (y: ~380 to ~480)
crop1 = img.crop((0, 360, w, 490))
crop1.save(r'd:\Code\Attendance Testing\scratch\figma_row1_add_holiday.png')

# Row 2: Publish (y: ~490 to ~590)
crop2 = img.crop((0, 490, w, 600))
crop2.save(r'd:\Code\Attendance Testing\scratch\figma_row2_publish.png')

# Row 3: Edit (y: ~590 to ~690)
crop3 = img.crop((0, 600, w, 700))
crop3.save(r'd:\Code\Attendance Testing\scratch\figma_row3_edit.png')

# Row 4: Delete
crop4 = img.crop((0, 700, w, 800 if 800 < h else h))
crop4.save(r'd:\Code\Attendance Testing\scratch\figma_row4_delete.png')

print("Cropped Figma rows successfully")
