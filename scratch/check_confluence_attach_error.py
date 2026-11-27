import json
import requests

with open('scratch/confluence_config.json') as f:
    cfg = json.load(f)

auth = (cfg['email'], cfg['api_token'])
url = f"{cfg['confluence_url'].rstrip('/')}/rest/api/content/1572143107/child/attachment"
r = requests.post(url, auth=auth, headers={'X-Atlassian-Token': 'nocheck'}, files={'file': ('test.png', b'123', 'image/png')})
print('Status:', r.status_code)
print('Response text:', r.text)
