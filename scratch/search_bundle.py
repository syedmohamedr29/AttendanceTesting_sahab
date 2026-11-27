import os
import re

bundle_dir = r'C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\scratch'

# Let's search in all .js files in scratch or downloaded assets
for root, dirs, files in os.walk(r'd:\Code\Attendance Testing'):
    for f in files:
        if f.endswith('.js') and 'chunk' in f:
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                content = fp.read()
                if 'working days a week' in content:
                    print("Found 'working days a week' in:", p)
                if 'SomethingWentWrong' in content:
                    print("Found 'SomethingWentWrong' in:", p)
