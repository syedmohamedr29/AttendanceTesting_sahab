import os

for root, dirs, files in os.walk(r'C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc'):
    for f in files:
        if '6992' in f:
            print(os.path.join(root, f))
