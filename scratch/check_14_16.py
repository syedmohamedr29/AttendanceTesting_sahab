import sys
sys.path.append(r'd:\Code\Attendance Testing\scratch')
import defects_full_data

for d in defects_full_data.DEFECTS_DATA:
    if d['id'] in ['UI-DEFECT-14', 'UI-DEFECT-15', 'UI-DEFECT-16']:
        print(d['id'], d['title'])
        print(d['actual_result'][:200])
        print(d['expected_result'][:200])
