# -*- coding: utf-8 -*-
from PIL import Image

# Let's crop drawer detail in s2
im_s2 = Image.open("scratch/figma_policy/s2_drawer.png")
w, h = im_s2.size
# Drawer is typically on the right or center
# Let's crop multiple sections of s2
crop_s2_modal = im_s2.crop((200, 100, 720, 1000))
crop_s2_modal.save("scratch/figma_policy/figma_overtime_modal_zoomed.png")

# Let's crop s3 toast
im_s3 = Image.open("scratch/figma_policy/s3_toast_table.png")
crop_s3_toast = im_s3.crop((300, 50, 720, 300))
crop_s3_toast.save("scratch/figma_policy/figma_overtime_toast_zoomed.png")

# Let's crop s4 dialog
im_s4 = Image.open("scratch/figma_policy/s4_edit_delete.png")
crop_s4_dialog = im_s4.crop((100, 200, 720, 800))
crop_s4_dialog.save("scratch/figma_policy/figma_overtime_dialog_zoomed.png")

print("Cropped detailed Figma overtime areas!")
