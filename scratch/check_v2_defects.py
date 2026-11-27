import sys
sys.path.append(r'd:\Code\Attendance Testing\scratch')
import defects_full_data

for d in defects_full_data.DEFECTS_DATA:
    if d['id'].startswith('V2-'):
        print("="*40)
        print(d['id'], d['title'])
