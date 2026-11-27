import json

path = r'C:\Users\Comm-IT India\.gemini\antigravity\brain\65113ff1-ddbc-4539-afe6-44cf63216ecc\.system_generated\logs\transcript_full.jsonl'
with open(path, 'r', encoding='utf-8') as f:
    for line in f:
        if 'media_1795087597416_db3002d7' in line:
            obj = json.loads(line)
            print("Found in step:", obj.get('step_index'), obj.get('type'))
            print("Keys:", obj.keys())
            if 'content' in obj:
                print("Content:", str(obj['content'])[:200])
            if 'media' in obj:
                print("Media:", obj['media'])
