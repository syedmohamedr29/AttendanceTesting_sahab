# -*- coding: utf-8 -*-
from PIL import Image

im = Image.open("scratch/overtime_audit_results/step_edit_success_toast.png")
crop_toast = im.crop((950, 0, 1600, 250))
crop_toast.save("scratch/overtime_audit_results/edit_toast_crop.png")

im_create = Image.open("scratch/overtime_audit_results/03_create_overtime_toast.png")
crop_create = im_create.crop((950, 0, 1600, 250))
crop_create.save("scratch/overtime_audit_results/create_toast_crop.png")

print("Saved crops!")
