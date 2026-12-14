"""Exercise regression failures in an isolated temporary candidate, never live dist."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

root=Path(__file__).resolve().parents[2]
with tempfile.TemporaryDirectory(prefix='tendwell-regression-') as directory:
 target=Path(directory)
 for name in ['dist','data']:
  shutil.copytree(root/name,target/name)
 for name in ['regression_check.py','release.json','src/analytics.js','.design-review/protected-baseline.json']:
  dest=target/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/name,dest)
 def run():
  r=subprocess.run([sys.executable,str(target/'regression_check.py')],capture_output=True,text=True)
  return r.returncode,json.loads(r.stdout)
 assert run()[0]==0,'Control candidate must pass'
 cases=[('index.html','</body>','<img src="/missing-regression-fixture.png"></body>','missing local resource'),
        ('index.html','</body>','<a href="/guides/#missing-regression-fixture">test</a></body>','missing cross-page anchor'),
        ('404.html','noindex,nofollow','index,follow','404 must remain noindex')]
 results=[]
 for name,old,new,expected in cases:
  p=target/'dist'/name;original=p.read_bytes();s=original.decode('utf8')
  assert old in s,(name,old)
  p.write_text(s.replace(old,new,1),encoding='utf8')
  code,out=run();assert code and any(expected in e for e in out['errors']),out
  results.append({'case':expected,'rejected':True});p.write_bytes(original)
 print(json.dumps(results,indent=2))
