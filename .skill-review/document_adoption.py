import csv,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'))
from quality_audit import load
products=load(R/'data/products.json');report=load(R/'reports/build/quality-audit.json')
rows=[]
for p in products:
 sources=[e['official_url'] for e in p.get('evidence',[]) if e.get('official_url')]
 rows.append(f"|{p['name']}|{len(sources)}|{'；'.join(sources) or '无已归档厂商来源'}|")
(R/'reports/product-research.md').write_text('# 既有产品资料盘点\n\n2026-12-17。基于已发布版本01c26c7的数据，不冒称本次重新抓取官网或完成型号/授权审核。50款目录、47个购买链接及所有原始事实保持。12款附厂商URL；38款无已归档厂商来源。所有产品仅有一张既有图，原始素材授权依据尚未完整归档。\n\n|型号|已归档厂商URL数|来源|\n|---|---:|---|\n'+'\n'.join(rows)+'\n',encoding='utf8')
checks='\n'.join('|'+c['rule']+'|'+c['status']+'|' for c in report['checks'])
(R/'reports/content-qa-report.md').write_text('# 本轮内容与实现 QA\n\n2026-12-17。状态：**'+report['status']+'**。构建和原SEO/联盟回归通过；新技能的完整内容验收未通过，不可导出正式包。\n\n当前静态产物SHA256：`'+report['fingerprints']['artifact_sha256']+'`。配置SHA256：`'+report['fingerprints']['config_sha256']+'`。逐页标题/链接深度和详情见本地`reports/build/quality-audit.json`。\n\n|规则|结果|\n|---|---|\n'+checks+'\n\n11项passed是自动检查或明确范围的浏览器检查，不代表完整人工审批、关键词质量、版权或WCAG认证。3项失败分别为45款卡片资料不足、48款摘要不足、目录缺少研究支持的FAQ；未测试项保持未测试。\n',encoding='utf8')
design=R/'DESIGN.md';s=design.read_text(encoding='utf8');addition='''
## Affiliate Site Builder adaptation — 2026-12-17

继续使用 A / Evidence Atlas。产品卡片先展示至多3条已有厂商事实，保留完整来源摘录用于核对；不足时明确资料缺口。卡片不显示价格或直接购买动作，历史价格与全部联盟placement仍在详情。详情以约50词摘要加3–5条可验证要点为目标；目前只完成资料较完整的两个样例，不给其他型号拼凑摘要。单图仍为单图，允许键盘打开原图，不复制成虚假图库。手机原图入口固定120px宽、object-fit contain、3px focus ring。

事实列表沿用body字体16px/1.55，说明文字14px，全部使用现有ink/muted/line token。该改造不表示新的视觉方向或全站内容已批准。截图及范围见screenshots/affiliate-v2/README.md。
'''
if '## Affiliate Site Builder adaptation' not in s:design.write_text(s+addition,encoding='utf8',newline='\n')
sidecar=R/'.impeccable/design.json';d=load(sidecar)
if not any(c.get('name')=='Manufacturer fact list' for c in d.get('components',[])):
 d.setdefault('components',[]).append({'name':'Manufacturer fact list','kind':'content','description':'At most 3 sourced card facts or 5 detail facts; missing evidence remains explicit. Literal excerpts retain the full source quote in markup.','html':'<div class="listed-facts"><p>Manufacturer-listed details</p><ul><li>Source-backed specification</li></ul></div>','css':'.listed-facts{font-size:16px;line-height:1.55;color:var(--ink)}.listed-facts>p{font-size:14px;color:var(--muted)}'})
 sidecar.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
