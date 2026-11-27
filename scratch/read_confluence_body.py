import json
import urllib.request
import base64
import re

with open('scratch/confluence_config.json', 'r', encoding='utf-8') as f:
    cfg = json.load(f)

email = cfg['email']
token = cfg.get('api_token', cfg.get('token'))
base_url = cfg['confluence_url'].rstrip('/')
auth = base64.b64encode(f"{email}:{token}".encode()).decode()

req = urllib.request.Request(
    f"{base_url}/rest/api/content/1572143107?expand=body.storage",
    headers={"Authorization": f"Basic {auth}"}
)
with urllib.request.urlopen(req) as resp:
    res = json.loads(resp.read().decode())
    body = res['body']['storage']['value']
    print("--- HEADERS ---")
    for m in re.finditer(r'<h[1-4][^>]*>(.*?)</h[1-4]>', body):
        print(m.group(0))
