"""Export only verified static files; reopen and verify the exact ZIP membership."""
import hashlib,json,subprocess,sys,tempfile,zipfile
from pathlib import Path
from quality_audit import ROOT,current_evidence,fingerprints,load
report=load(ROOT/'reports/build/quality-audit.json')
if not current_evidence(report['fingerprints'],fingerprints()) or report['status']!='automated_checks_passed_human_approval_pending':raise SystemExit('Export blocked: current quality failures or untested requirements remain.')
state=json.loads(subprocess.check_output([sys.executable,str(ROOT/'scripts/workflow.py'),'status'],cwd=ROOT,text=True))
if set(state['valid_approvals'])!={'research','planning','visual','qa'}:raise SystemExit('Export blocked: current user approvals are required; no approvals are inferred.')
files={p.relative_to(ROOT/'dist').as_posix():p for p in (ROOT/'dist').rglob('*') if p.is_file()}
folder=ROOT/'releases';folder.mkdir(exist_ok=True);archive=folder/('tendwell-'+report['fingerprints']['artifact_sha256'][:12]+'.zip')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for name,p in files.items():z.write(p,name)
with zipfile.ZipFile(archive) as z,tempfile.TemporaryDirectory(prefix='tendwell-export-') as temp:
 if set(z.namelist())!=set(files) or len(z.namelist())!=len(files):raise SystemExit('Archive file set mismatch')
 for name,p in files.items():
  if hashlib.sha256(z.read(name)).digest()!=hashlib.sha256(p.read_bytes()).digest():raise SystemExit('Archive hash mismatch: '+name)
 z.extractall(temp)
 for name,p in files.items():
  if (Path(temp)/name).read_bytes()!=p.read_bytes():raise SystemExit('Extracted file mismatch: '+name)
print('Verified static archive: '+str(archive))
