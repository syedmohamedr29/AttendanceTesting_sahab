import json

try:
    with open(r'd:\Code\Attendance Testing\scratch\attendance12_holiday_senior_qa_results.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        print("attendance12_holiday_senior_qa_results keys:", list(data.keys()) if isinstance(data, dict) else len(data))
        if isinstance(data, list) and len(data) > 0:
            print("First item:", data[0])
except Exception as e:
    print("Error:", e)
