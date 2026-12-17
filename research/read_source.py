import json,re,sys
from pathlib import Path
R=Path(__file__).resolve().parent
for name in sys.argv[1:]:
 p=R/'raw'/(name+'.json');d=json.loads(p.read_text(encoding='utf8'));text=d.get('markdown','')
 print('\nSOURCE',name,d.get('title'),d.get('url'))
 if name=='iskim-collection':print('\n'.join(sorted(set(re.findall(r'https://beatbot.com/products/[^)\s]+',text)))))
 elif name in ['garvee-collection','midea44-spec']:print(text[:8000])
 else:
  chunks=re.split(r'(?m)^#{1,3} ',text)
  selected=[c for c in chunks if any(x in c[:160].lower() for x in ['specification','specs','key features','capacity','m5 pro','runtime','roller','navigation','suction','tank'])]
  print('\n'.join(c[:1500] for c in selected[-4:])[:5500])
