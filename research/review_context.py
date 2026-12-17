"""Print short candidate contexts for semantic review; not an automatic approval tool."""
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE=Path(__file__).resolve().parent
items=json.loads((HERE/'product-candidates.json').read_text(encoding='utf8'))['products']

def index_text(text):
 out=[];positions=[]
 for i,char in enumerate(text):
  for c in unicodedata.normalize('NFKC',char).casefold():
   if c.isalnum() or c=='_' or c=='°':out.append(c);positions.append(i)
 return ''.join(out),positions

start=int(sys.argv[1]);end=int(sys.argv[2])
for p in items[start:end]:
 raw=json.loads((HERE/'raw'/(p['source_key']+'.json')).read_text(encoding='utf8'))
 text=raw.get('markdown','');norm,positions=index_text(text)
 print('\nMODEL',p['asin'],p['name'],'REGION',p['region'])
 print('TITLE',raw.get('title'))
 for fact in p['facts']:
  needle=index_text(fact['source_search_excerpt'])[0]
  at=norm.find(needle)
  print('CLAIM',fact['candidate_statement'])
  if at<0:print('NO MATCH');continue
  left=positions[at];right=positions[min(at+len(needle),len(positions)-1)]
  print('CONTEXT',re.sub(r'\s+',' ',text[max(0,left-100):right+160]))
 print('ISSUES','; '.join(p['scope_notes']))
