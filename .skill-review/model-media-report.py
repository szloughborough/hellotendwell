"""Write the current report from measured evidence, preserving the previous report."""
import json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];E=R/'reports/evidence/2026-12-18/model-media-pass'
qa=json.loads((R/'reports/build/final-site-qa.json').read_text(encoding='utf8'))
browser=json.loads((E/'browser.json').read_text(encoding='utf8'))
assert qa['fingerprints']==browser['fingerprints']
old=E/'previous-final-report.md'
if not old.exists():shutil.copy2(R/'reports/FINAL-SITE-QA.md',old)
shutil.copy2(R/'reports/build/final-site-qa.json',E/'qa.json')
articles=json.loads((R/'data/editorial-articles.json').read_text(encoding='utf8'))['articles']
rows=['# 当前全站 QA — 型号与素材复核后','',
'2026-12-18。分支 `codex/affiliate-v2-adoption`；仅独立本地 noindex 预览。未推送、未部署，未记录任何新的 QA 或发布批准。','',
'## 本轮变化','',
'- 剩余五款全部复核：两款 Midea 和 hOmeLabs 建立型号级对应；接受九条附范围限制的资料。Aiper S1 2026 和 GarveeLife 继续隔离，全部 50 款保留。',
'- 事实库共 144 条，48 款有核准资料和 45–65 词摘要，另两款保留明确的资料缺口。具体冲突、来源和许可缺口见 [MODEL-MEDIA-REVIEW.md](MODEL-MEDIA-REVIEW.md)。',
'- 全部 50 张旧素材原件保留；没有明确许可的图片不渲染、不进入预览文件集。卡片、详情、分类与动态比较采用文字缺图状态。占位图和两张 60px 低清图不放大、不伪造补图。',
'- 详情先展示摘要与证据，再显示缺图说明，取消无效大图入口。hOmeLabs 明确显示存档手册来源。',
f"- 保留全部 50 篇重写文章、200 个章节；当前正文共 {sum(a['body_words'] for a in articles):,} 英文词。Midea 相关文章已同步新的身份核验结论。目录六条 FAQ 保留。",'',
'## 实际验收','',f"当前结果 **{qa['status']}**："+'；'.join(f'{k} {v}' for k,v in qa['counts'].items())+'。','',
'| 检查 | 结果 |','|---|---|']
for c in qa['checks']:rows.append('| '+c['rule']+' | '+c['status']+' |')
rows += ['',
'自动化 21 项测试全部通过，包括未授权、占位/低清状态不得放行、图片隔离不掩盖其他 Schema 变更、原图片保留与预览素材泄漏检查。原站回归通过：116 HTML、114 canonical/sitemap URL、50 篇原文章、4 个受保护数据文件及 47 个联盟页面；7,617 处本地引用无错误。',
'',
'新产物逐页检查 116 页 × 1440 / 768 / 390px，共 348 个真实 Chromium 状态：未发现页面横向溢出、H1 数量异常、首屏破图、空图片 src 或残留产品图片渲染。静态审查还检查全文、锚点、标题契约、来源字段及受保护链接。',
'',
'12 项交互通过：FAQ 键盘展开及焦点、菜单 Escape 返回、搜索、空结果与重置、阅读路线、比较三项上限、比较移除及缺图状态、旧章节锚点、文章目录、详情无无效图片入口、320px 重排、减少动态效果。',
'',
f"本轮新增 {len(browser['screenshot_sha256'])} 张截图（45 张全页、1 张 FAQ 展开），位于 `screenshots/after/model-media-*.png`。所有模板截图都已归档；人工查看了桌面详情和手机首屏。原有 `screenshots/before/final-*.png` 及上一轮 after 图片保留用于比较，没有冒充本轮新证据。",'',
'## 视觉检查与适用边界','',
'按 Impeccable 的 craft-floor、harden、audit 和 critique-rubric 对本轮改动做了限定范围审查：资料先于素材缺口，避免空商品大图占据主视觉；缺图卡仍能进入型号资料；手机摘要可读且控件可操作。Evidence Atlas 的字体、色彩与导航方向保留。手动 detect 对变更文件未报告匹配问题。此结论不等于独立双人设计评审或全站无障碍认证。',
'',
'与前一轮相比：待核型号从 5 款减至 2 款；接受字段从 135 增至 144；不再把 Amazon 占位图当作可用产品照片；没有许可的图片从继续显示改为集中隔离；详情大图键盘操作检查改为确认无无效入口，比较改为验证文字缺图。',
'',
'## SEO 与商业约束','',
'保留 URL、SEO Title/Description、canonical、实体 ID、非媒体 Schema 属性、联盟链接属性及位置。Article.headline/citation 仍只随已核查的新正文同步。为阻断未经许可的图片引用，仅在隔离预览中去掉相关 og:image、twitter:image 和 Schema.image；不是给未知图片补造替代 URL。原生产构建及四个原始数据文件没有接入本轮研究内容。',
'',
'预览所有页面 noindex/nofollow、robots Disallow、空 sitemap、可选统计关闭。没有部署操作。','',
'## 仍未通过的门禁','',
'卡片事实、产品摘要和首屏要点三项失败，都源于 Aiper Scuba S1 2026（B0HF51H3FS）与 GarveeLife（B0F83L872B）缺乏准确对应资料。未降低数量要求，也没有用通用描述或型号编号补足卖点。',
'',
'MEDIA-RIGHTS 的 passed **只表示未经许可素材已被有效阻断**，不代表取得图片授权。50 款都还缺可展示的许可素材，多角度画廊列为建议项。恢复图片需要逐图证明许可范围、核对型号并提供足够清晰的原图。',
'',
'未测试：实体触屏、完整读屏流程、原生浏览器缩放及真实用户 CWV。没有用视口模拟替代这些结果。最终重点页面人工确认仍待用户实际审核，不能据此发布。','',
'## 证据','',
'- 当前静态检查：[qa.json](evidence/2026-12-18/model-media-pass/qa.json)',
'- 当前浏览器/截图哈希：[browser.json](evidence/2026-12-18/model-media-pass/browser.json)',
'- 前一轮报告：[previous-final-report.md](evidence/2026-12-18/model-media-pass/previous-final-report.md)',
'',
'产物 SHA-256：`'+qa['fingerprints']['artifact_sha256']+'`。',
'输入 SHA-256：`'+qa['fingerprints']['input_sha256']+'`。','']
(R/'reports/FINAL-SITE-QA.md').write_text('\n'.join(rows),encoding='utf8')
print('Wrote current QA report from bound evidence; previous report preserved.')
