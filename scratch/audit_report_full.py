from bs4 import BeautifulSoup
import json

with open('scratch/api_issues_page_storage.html', 'r', encoding='utf-8') as f:
    html = f.read()

soup = BeautifulSoup(html, 'html.parser')
table = soup.find('table')
rows = table.find_all('tr')

print(f"Total table rows: {len(rows)}")

findings = {'valid': [], 'unknown': [], 'no_img': []}

for i, r in enumerate(rows[1:], 1):
    tds = r.find_all(['td', 'th'])
    defect_id = tds[0].get_text(strip=True) if len(tds) > 0 else 'N/A'
    module = tds[1].get_text(strip=True) if len(tds) > 1 else 'N/A'
    desc = tds[3].get_text(strip=True)[:60] if len(tds) > 3 else ''
    
    atts = r.find_all('ri:attachment')
    if atts:
        for a in atts:
            fn = a.get('ri:filename', '')
            if fn == 'UNKNOWN_ATTACHMENT':
                findings['unknown'].append((i, defect_id, module, desc, fn))
            else:
                findings['valid'].append((i, defect_id, module, desc, fn))
    else:
        findings['no_img'].append((i, defect_id, module, desc))

print(f"\n--- AUDIT SUMMARY ---")
print(f"Total Defect Rows: {len(rows) - 1}")
print(f"Rows with Valid Attached Images: {len(findings['valid'])}")
print(f"Rows with UNKNOWN_ATTACHMENT: {len(findings['unknown'])}")
print(f"Rows with NO Images: {len(findings['no_img'])}")

print("\n--- UNKNOWN ATTACHMENT ROWS (6) ---")
for r_idx, d_id, mod, desc, fn in findings['unknown']:
    print(f"Row {r_idx:3d} | ID: {d_id:25s} | Mod: {mod:35s} | File: {fn}")

print("\n--- NO IMAGE ROWS (5) ---")
for r_idx, d_id, mod, desc in findings['no_img']:
    print(f"Row {r_idx:3d} | ID: {d_id:25s} | Mod: {mod:35s} | Desc: {desc}")
