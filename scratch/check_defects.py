import sys
sys.path.append(r'd:\Code\Attendance Testing\scratch')
import defects_full_data

data = defects_full_data.DEFECTS_DATA
print(f'Total defects: {len(data)}')
for d in data:
    t = d['title'].lower()
    if any(k in t for k in ['badge', 'working', 'card', 'kebab', 'toast', 'localized', 'calendar', 'split']):
        print(f"{d['id']}: {d['title']}")
