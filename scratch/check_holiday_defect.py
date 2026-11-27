import sys
sys.path.append(r'd:\Code\Attendance Testing\scratch')
import defects_full_data

for d in defects_full_data.DEFECTS_DATA:
    if 'holiday' in d['title'].lower() or 'holiday' in d['desc'].lower():
        print("="*40)
        print(d['id'], d['title'])
        print("Desc:", d['desc'][:300])
        print("Actual:", d['actual_result'][:300])
        print("Expected:", d['expected_result'][:300])
