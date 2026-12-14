import json, urllib.request, urllib.error
from pathlib import Path
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs):return None
client=urllib.request.build_opener(NoRedirect)
out=[]
for url in ['https://hellotendwell.com/','https://www.hellotendwell.com/','http://hellotendwell.com/','https://hellotendwell.com/robots.txt','https://hellotendwell.com/sitemap.xml','https://hellotendwell.com/__tendwell_qa_missing_page_20261214/','https://hellotendwell.com/404/','https://hellotendwell.com/blog/best-robot-vacuum-for-pet-hair/']:
 try:
  try:r=client.open(urllib.request.Request(url,headers={'User-Agent':'Tendwell-owner-QA/1.0'}),timeout=15)
  except urllib.error.HTTPError as e:r=e
  body=r.read().decode('utf8',errors='replace');out.append({'url':url,'status':r.code,'location':r.headers.get('Location'),'content_type':r.headers.get('Content-Type'),'x_robots_tag':r.headers.get('X-Robots-Tag'),'body_excerpt':body[:900] if url.endswith(('.txt','.xml')) else None,'noindex_in_body':'content="noindex' in body})
 except Exception as e:out.append({'url':url,'error':str(e)})
p=Path(__file__).with_name('http-next.json');p.write_text(json.dumps(out,indent=2),encoding='utf8');print(json.dumps(out,indent=2))
