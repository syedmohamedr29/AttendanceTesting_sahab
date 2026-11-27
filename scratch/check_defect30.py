import sys
sys.path.append(r'd:\Code\Attendance Testing\scratch')
import defects_full_data

for d in defects_full_data.DEFECTS_DATA:
    if d['id'] == 'UI-DEFECT-30':
        print(d.keys())
        for k, v in d.items():
            print(f"{k}: {str(v)[:200]}")
