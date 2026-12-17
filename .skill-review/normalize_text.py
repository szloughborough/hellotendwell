from pathlib import Path
R=Path(__file__).resolve().parents[1]
names=['.gitignore','README.md','DESIGN.md','PRODUCT.md','package.json','build.py','src/style.css','.impeccable/design.json','product_presentation.py','quality.config.json','template-version.json','site-brief.yaml','workflow-state.json','data/page-contract.json','data/media-manifest.json']
paths=[R/name for name in names]
paths += [p for folder in ['scripts','.skill-review','reports','screenshots/affiliate-v2'] for p in (R/folder).rglob('*') if p.is_file() and p.suffix in ['.py','.mjs','.json','.md','.csv'] and 'build' not in p.relative_to(R/folder).parts]
for p in set(paths):
 if p.exists():p.write_bytes(p.read_bytes().replace(b'\r\n',b'\n'))
