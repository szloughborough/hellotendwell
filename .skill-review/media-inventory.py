import hashlib,json
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[1]
p=R/'data/media-manifest.json';media=json.loads(p.read_text(encoding='utf8'))
for a in media:
 file=R/'public/products'/Path(a['path']).name
 assert hashlib.sha256(file.read_bytes()).hexdigest()==a['sha256']
 with Image.open(file) as im:width,height=im.size
 a.update(id=a['product_id'],source_url=None,license_basis=None,permission_evidence=None,review_status='needs_permission_evidence',kind='product',width=width,height=height,reviewed_at='2026-12-18',render_allowed=False,quality_status='needs_model_and_quality_review')
 if a['product_id']=='B0GY8DDHTN':a['kind']='legacy_placeholder';a['quality_status']='rejected_placeholder'
 elif min(width,height)<200:a['quality_status']='rejected_low_resolution'
p.write_text(json.dumps(media,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Inventoried',len(media),'original assets. No permission evidence exists in repository; all fail closed. Small assets:',[(a['id'],a['width'],a['height']) for a in media if min(a['width'],a['height'])<200])
