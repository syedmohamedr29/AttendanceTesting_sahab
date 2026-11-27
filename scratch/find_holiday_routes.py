with open(r'd:\Code\Attendance Testing\scratch\test_holiday_defects_live.py', 'r', encoding='utf-8', errors='ignore') as f:
    for line in f:
        if 'http' in line or 'url' in line.lower() or 'page' in line.lower() or 'route' in line.lower():
            print(line.strip())
