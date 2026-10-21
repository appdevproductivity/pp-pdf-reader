from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,unquote
import sys
root=Path(sys.argv[1]);bad=[];count=0
class Links(HTMLParser):
 def handle_starttag(self,tag,attrs):
  global count
  for key,value in attrs:
   if key not in ('href','src','data-video','data-captions') or not value:continue
   u=urlsplit(value)
   if u.scheme or u.netloc or value.startswith('#'):continue
   count+=1
   path=unquote(urlsplit(urljoin('/'+str(rel),value)).path).lstrip('/')
   target=root/path
   if target.is_dir():target/='index.html'
   if not target.exists():bad.append((str(rel),value))
for p in root.rglob('*.html'):
 rel=p.relative_to(root);Links().feed(p.read_text())
print('Checked',count,'local asset and page links; missing:',len(bad))
for item in sorted(set(bad)):print(*item,sep=' -> ')
sys.exit(bool(bad))
