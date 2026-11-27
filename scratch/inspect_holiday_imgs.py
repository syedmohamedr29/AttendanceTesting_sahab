import os
from PIL import Image

for name in ['att12_04_holidays.png', '04_holidays_page.png', 'v2_05_holidays_en.png']:
    p = os.path.join(r'd:\Code\Attendance Testing\UI Defects\screenshots', name if 'att' not in name else r'attendance_12\att12_04_holidays.png')
    if not os.path.exists(p):
        p = os.path.join(r'd:\Code\Attendance Testing\UI Defects\screenshots\v2_scheduler_policy', name)
    print(name, os.path.exists(p))
    if os.path.exists(p):
        img = Image.open(p)
        print(name, img.size)
