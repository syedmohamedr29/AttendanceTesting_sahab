from bs4 import BeautifulSoup

soup = BeautifulSoup(open('d:/Code/Attendance Testing/scratch/live_create_template.html', encoding='utf-8').read(), 'html.parser')
body = soup.find('div', class_='ws-form__body')
card1 = body.find_all('div', class_='zw-card')[0]

for i, c in enumerate(card1.children):
    if c.name:
        print(f"Child {i}: <{c.name}> class={c.get('class')}")
    else:
        s = c.strip()
        if s:
            print(f"Child {i}: text: {repr(s)}")
