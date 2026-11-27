import os

for f in os.listdir(r'd:\Code\Attendance Testing\scratch'):
    if f.endswith('.py'):
        p = os.path.join(r'd:\Code\Attendance Testing\scratch', f)
        with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
            if 'playwright' in fp.read():
                print(f)
