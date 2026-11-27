import os

for root, dirs, files in os.walk(r'd:\Code\Attendance Testing'):
    for f in files:
        if f.endswith('.js'):
            print(os.path.join(root, f))
