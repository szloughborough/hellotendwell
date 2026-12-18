# 正式发布 — 2026-12-18

用户在已知两款资料仍待核、未许可图片停止展示的前提下指示“先推送并部署”。本次据此发布当前有明确资料缺口的版本，不将部署授权记为规格核验或图片许可。

## 发布内容与明确例外

正式目录 `dist-release/` 来自哈希为 `3d76228a143e0f47bb072b76f2cddf865e77dc660dabe2085ff409ad3e59896b` 的已审查研究产物。包含全部 50 篇新稿、6 条目录 FAQ、48 款已接受资料、144 条字段及完整 50 款目录。

Aiper Scuba S1 2026（B0HF51H3FS）和 GarveeLife（B0F83L872B）的卡片事实、约 50 词摘要及 3–5 项要点仍不足。只为这两个明确型号接受内容完整度发布例外，保留“待确认”说明和 URL，不补造参数，不将三条内容规则改成 passed。任何其他型号缺口、链接、Schema、路由或交互失败仍拒绝发布。例外和本次授权的解释范围见 `release-promotion.json`。

所有 50 张未许可旧图仍不渲染且不进入上传产物；研究库的三份限定用途新闻原图也不上传。原始型号数据及图档保留。

## 正式产物处理

- 移除本地预览提示；114 个正常页面改为 index,follow，两个 404 保持 noindex。
- 恢复正式 robots、114 URL sitemap 和安全响应头，不上传研究预览的禁止抓取文件。
- 隐私页恢复真实运营者和联系信息，移除 restricted owner preview 文案。
- 恢复原 `src/analytics.js`，保留现有 GA4/Clarity 与同意界面，不新增追踪。
- 所有其他页面内容均与经过 348 个视口状态及 12 项交互验证的源产物相同；仅执行列明的发布转换。没有把旧截图称为新正式站截图。
- Title、Description、Canonical、非媒体实体字段及联盟链接继续由源 QA 保护。未许可的社交/Schema 图片字段继续移除。

## 构建与防误发

`npm run build` 现在生成受门禁保护的 `dist-release/`，Wrangler 默认输出也指向该目录。`npm run verify` 运行正式转换、原站保护回归、21 项已有测试及 4 项发布负向测试。`npm run production:check` 可重新验证并生成哈希命名的 ZIP。旧 `release-check` / `package` 的通用审批守卫保留，不能拿普通旧 `dist` 作为本轮上传包。

正式转换要求研究源产物逐字节匹配已审查哈希，已接受字段仍匹配核验会话；只允许两个已列出的缺口。浏览器证据按实际源产物哈希重用，新增发布代码导致输入指纹变化不会被伪报为新一轮完整渲染。正式发布仍需单独检查索引、统计与页面渲染。

## 回滚与校验

部署前 Cloudflare 生产为 `b685fedb-a6bc-4623-af54-23ab2026fcac`，源提交 `01c26c715bab3e207d006b5e532d77752b800d7d`。该生产部署保留，不删除；GitHub main 更新使用普通快进，不强推。

实体触屏、完整读屏和真实用户 CWV 仍未测试，不宣称无障碍认证、性能提升或 SEO 收录增长。品牌申请已发出但回复及图片权利尚未核验，发布不改变这一事实。

## 已完成部署

代码提交：2742c53c7dff2433617c06ff1e12c181cc2531ad，已推送 GitHub main 及 codex/affiliate-v2-adoption。
Cloudflare production：ad3ac25a-f5ad-4a6f-9b73-19cd11c3c1b8，状态 success。
地址：https://hellotendwell.com ，不可变部署地址：https://ad3ac25a.hellotendwell.pages.dev 。旧生产部署保留用于回滚。

正式域名 177 个文件校验通过（114 个正常 HTML 及静态资源），Metadata、Canonical、Schema、联盟链接和静态资源与上传产物一致。证据：reports/evidence/2026-12-18/production-release/live-check.json。robots 允许抓取，首页无 X-Robots-Tag，不存在路径返回 404。浏览器确认隐私页运营信息和标题正确；390px 目录无溢出，搜索 Saros 10R 返回一款，移动菜单可展开。

默认 Python urllib 客户端被 Cloudflare 返回 403 / 1010；浏览器及明确 User-Agent 的站长校验客户端正常。未据此断言 Googlebot 可访问或已经收录，未修改安全规则。后续结合 GSC 实时 URL 测试和 Cloudflare 验证爬虫事件排查。

发布前验证：npm run verify 通过，原保护回归零错误，21 项既有测试和 4 项发布测试通过。正式站首页、目录、隐私页在 1440/768/390 宽度共 9 个新浏览器状态均无溢出、单 H1、index,follow、无预览提示。随后修正隐私页标题并重跑 production:check，4 项通过。最终产物 SHA256：23431fe5ba15be145e512e0ef59d0f762efa24ac389ff38d7207d05792fdc8cc。
