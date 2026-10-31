from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import sys
import subprocess
root=Path(__file__).resolve().parents[1]/'public'
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.refs=[];self.ids=set();self.errors=[];self.h1=0;self.title=False;self.description=False;self.feed(text)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:
   if a['id'] in self.ids:self.errors.append('duplicate id '+a['id'])
   self.ids.add(a['id'])
  if tag=='h1':self.h1+=1
  if tag=='title':self.title=True
  if tag=='meta' and a.get('name')=='description':self.description=bool(a.get('content'))
  if tag in ('a','img','script','link'):
   ref=a.get('href',a.get('src'))
   if ref is not None:self.refs.append(ref)
   if tag=='img' and not a.get('alt'):self.errors.append('missing image alt')
tracked=subprocess.check_output(['git','ls-files','-z','public/*.html'],cwd=root.parent).decode().split('\0')
pages={root.parent/name:Page((root.parent/name).read_text()) for name in tracked if name}
errors=[]
for file,page in pages.items():
 errors.extend(f'{file.name}: {x}' for x in page.errors)
 if page.h1!=1:errors.append(f'{file.name}: expected one h1, got {page.h1}')
 if not page.title or not page.description:errors.append(f'{file.name}: missing metadata')
 for ref in page.refs:
  url=urlsplit(ref)
  if url.scheme or url.netloc:continue
  target=(file.parent/unquote(url.path)).resolve() if url.path else file
  if not target.exists():errors.append(f'{file.name}: missing {ref}')
  elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:errors.append(f'{file.name}: missing fragment {ref}')
print('\n'.join(errors) if errors else f'PASS: {len(pages)} pages; all local links, fragments, image references, alt attributes, and required metadata checked.')
sys.exit(bool(errors))
