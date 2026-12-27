from html.parser import HTMLParser
from pathlib import Path
class Check(HTMLParser):
    def __init__(self):
        super().__init__(); self.link=False; self.widget=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='a' and a.get('class')=='anna-open':
            assert a['href']=='https://anna-virtual-teste.elisonborg.workers.dev/?origem=labpc'
            assert a['rel']=='noopener noreferrer'
            self.link=True
        if tag=='script' and 'anna-virtual-widget.js' in a.get('src',''):
            assert a['src'].endswith('?v=1.1')
            self.widget=True
c=Check()
c.feed(Path('index.html').read_text())
assert c.link and c.widget
print('Atalho direto e widget versionado: OK')
