import os
import re

for root, dirs, files in os.walk(r'd:\Code\Attendance Testing'):
    for f in files:
        if f.endswith('.js') and 'chunk' in f:
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                c = fp.read()
                matches = re.findall(r'path:\s*[\'"]([^\'"]*holiday[^\'"]*)[\'"]', c, re.IGNORECASE)
                if matches:
                    print(p, matches)
