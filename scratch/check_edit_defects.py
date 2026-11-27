import sys
sys.path.append(r'd:\Code\Attendance Testing\scratch')
import defects_full_data

print("Checking Edit Shift defects...")
for d in defects_full_data.DEFECTS_DATA:
    if 'edit' in d['title'].lower() or 'edit' in d['desc'].lower():
        print(f"{d['id']}: {d['title']}")
