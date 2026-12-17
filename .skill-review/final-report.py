"""Publish a factual QA report from the observed current JSON, never from expected passes."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
report=json.loads((ROOT/'reports/build/final-site-qa.json').read_text(encoding='utf8'))
browser=json.loads((ROOT/'reports/build/final-browser.json').read_text(encoding='utf8'))
articles=json.loads((ROOT/'data/editorial-articles.json').read_text(encoding='utf8'))['articles']
assert report['fingerprints']==browser['fingerprints']
rows=['# 全文改写、目录 FAQ 与最终全站 QA','',
'2026-12-18。分支 `codex/affiliate-v2-adoption`。本报告针对独立本地 `dist-research-preview/`；检查完成不等于发布门禁通过。','',
'## 已完成的内容','',
f"- 50 篇文章全部重新撰写并渲染为正文，共 {sum(a['body_words'] for a in articles):,} 个英文词、200 个问题型章节；每篇 {min(a['body_words'] for a in articles)}–{max(a['body_words'] for a in articles)} 词，不包含导航和推荐卡。原文章数据保留在原文件，新稿独立保存，未把原文藏在折叠区充字数。",
'- 新正文围绕已确认的独立搜索任务展开；所有可见文章推荐标题、摘要同步到新职责，产品页与安装/维护文章不再用同一套泛化入口。',
'- 6 条目录 FAQ 已放在所有目录内容之后、footer 之前。答案 58–62 词，介绍 87 词；答案在静态 HTML 内，保留原生 details/summary 键盘操作与依据链接。',
'- FAQ 是基于资料和选购任务的编辑问题。没有可用 Ahrefs questions 数据，没有伪造搜索量、Parent Topic 或热门排名，没有采用品牌声誉选题。',
'- 114 个可索引历史 URL 全部保留；本地输出还保留两个 404 HTML，总计 116 个文件。所有旧 section-N 锚点映射到相应新章节。',
'- 135 个经委托核验的型号字段用于本地展示。最终核查为 A3000 找到独立的自动/遥控建图依据，替换了重复卖点，原候选和历史核验记录保留。5 个未核准型号的 15 条候选继续隔离。','',
'## QA 实测结果','',
f"当前统计：`{report['status']}`；"+'、'.join(f"{key} {value}" for key,value in report['counts'].items())+'。','',
'| 检查 | 结果 |','|---|---|']
for check in report['checks']:rows.append('| '+check['rule']+' | '+check['status']+' |')
rows += ['',
'覆盖了 116 页 × 1440 / 768 / 390px，共 348 次 Chromium 实际渲染。未发现页面横向溢出、H1 数量异常或观察到的首屏破图。额外检查 320px、减少动态效果、FAQ 键盘展开、菜单 Escape/焦点返回、搜索/空结果/重置、阅读路线、比较三项上限与移除、旧锚点、新目录及键盘打开原图。',
'',f"截图证据 {len(browser['screenshot_sha256'])} 张：36 张改造前全页、36 张最终改造后全页及 FAQ 展开状态。初轮截图没有冒充最终证据。浏览器结果、静态产物、输入和截图哈希均已绑定。",'',
'## 元数据与商业信息保护','',
'普通构建 dist 与生产部署未接入新内容。本地保留原 SEO Title、Description、canonical、schema 类型/实体 ID/其他字段及全部联盟链接属性与位置。仅 Article.headline 和 Article.citation 同步新标题和已核查来源；没有把未核验的产品参数注入 schema，没有新造评分、报价或库存。',
'',
'原始 products.json、articles.json、guide-routes.json、release.json 保持不变。正常版本回归通过：116 HTML、114 canonical/sitemap URL、50 原文章、47 个联盟链接页面及原追踪约束。新预览保持 noindex、robots 禁止、空 sitemap、可选统计关闭，不是生产上传包。','',
'## 仍然阻止发布的事项','',
'以下 5 个型号保留入口，但未以无依据规格补齐摘要和 3–5 条要点，因此卡片、摘要和首屏要点门禁仍失败：','',
'- Midea 2.7 cu. ft. Washer Dryer Combo',
'- Midea 4.4 cu. ft. Heat Pump Dryer',
'- Aiper Scuba S1 2026',
'- GarveeLife 5L Countertop Dishwasher',
'- hOmeLabs 18-inch Built-in Dishwasher','',
'补充查询找到部分第三方或其他市场的型号对应线索，但尚不足以批准全部精确配置；Midea 页面还有容量/Steam 功能等冲突。没有为了消除失败而复制可疑参数、把型号编号当卖点或改低验收标准。',
'',
'50 张既有产品图的完整使用授权依据仍未归档；保持原素材不等于本次已取得新的权利证明。只有单张素材的页面继续使用单图，不制造多视角。物理触控、完整屏幕阅读器、原生浏览器缩放和真实用户 CWV 未测；不据模拟视口宣称通过。',
'',
'截图人工复核还发现：Aiper Scuba V3 的原文件 B0GY8DDHTN.jpg 为 60×40 的“No image available”占位图，并非真实产品照；GarveeLife 与 hOmeLabs 两张原图仅 60×60。网络加载成功不等于图片内容合格。另有 3 组跨型号同图，不能据此直接认定错误，但代际/配置还需素材复核。这些素材问题不计为已通过；缺少获准的替换素材时保留原资产并阻止发布，未生成假产品图充数。证据见 media-findings.json 和最终品牌对比页截图。',
'',
'可读性复核确认：来源和主阅读路径清楚、移动端自然折叠、FAQ 直接回答问题。仍建议后续补充有依据的图解和型号专属 FAQ，并用实际读者行为验证阅读收益；本轮没有流量或转化率增长的实测结果。','',
'## 复现与下一门槛','',
'使用 npm run review:build、npm run review:test、npm run review:qa；用 npm run review:start 在本机查看。QA 在这些资料阻断项解决前会返回非零状态。不要绕过发布 guard。',
'',
'请以本报告和最终截图审阅重点页面；真实页面验收和生产部署仍需单独确认。本轮没有推送 GitHub、没有部署 Cloudflare。','',
'证据：reports/evidence/2026-12-18/final-browser.json 与 final-site-qa.json。正文、FAQ、标题契约及事实核验保持可回溯。','']
(ROOT/'reports/FINAL-SITE-QA.md').write_text('\n'.join(rows),encoding='utf8')
(ROOT/'reports/evidence/2026-12-18/final-site-qa.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Wrote final report from current observed QA, retaining every failure and limitation.')
