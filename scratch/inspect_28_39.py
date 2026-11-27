import sys
sys.path.append(r'd:\Code\Attendance Testing\scratch')
import defects_full_data

for d in defects_full_data.DEFECTS_DATA:
    if d['id'] in ['UI-DEFECT-28', 'UI-DEFECT-39']:
        print("="*40)
        print(d['id'], d['title'])
        print("Actual:")
        print(d['actual_result'])
        print("Expected:")
        print(d['expected_result'])
