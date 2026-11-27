import json
import urllib.request
import base64

with open('scratch/confluence_config.json', 'r', encoding='utf-8') as f:
    cfg = json.load(f)

email = cfg['email']
token = cfg.get('api_token', cfg.get('token'))
base_url = cfg['confluence_url'].rstrip('/')
auth = base64.b64encode(f"{email}:{token}".encode()).decode()

req = urllib.request.Request(
    f"{base_url}/rest/api/content/1572143107?expand=version",
    headers={"Authorization": f"Basic {auth}"}
)
with urllib.request.urlopen(req) as resp:
    page = json.loads(resp.read().decode())
    print("Page Title:", page.get("title"))
    print("Version:", page.get("version", {}).get("number"))

req_att = urllib.request.Request(
    f"{base_url}/rest/api/content/1572143107/child/attachment?limit=100",
    headers={"Authorization": f"Basic {auth}"}
)
with urllib.request.urlopen(req_att) as resp:
    atts = json.loads(resp.read().decode())
    results = atts.get("results", [])
    print(f"Total Attachments: {len(results)}")
    for a in results:
        print("  -", a.get("title"))
