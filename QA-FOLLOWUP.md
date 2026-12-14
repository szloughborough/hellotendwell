# Evidence Atlas — 规则与质量补齐

2026-12-14。保留用户批准的 A 方向，SEO 流量与文章阅读优先。所有修改仅在本地，没有推送或部署。

## 已修复与补齐

- 手机导航 Escape 关闭后将焦点返回菜单按钮，避免焦点停在隐藏链接。
- 独立指南/产品标题链接提升至44px舒适触达高度；正文内联链接保留阅读流，不将44px误当AA统一门槛。
- 将状态底色、普通/反色控件边线纳入语义token，补齐实际字号角色及机器可读设计文档。
- 回归脚本从硬编码改为动态计数，增加本地资源、跨页锚点、sitemap/canonical一致性和404 noindex检查。
- 对三个隔离临时反例实测：缺失资源、失效跨页片段及404错误索引均被脚本拒绝；不修改运行网站来注入故障。
- 补齐当前surface契约、选定技能版本与检测分类；这些为追补记录，不伪称实施前已执行。
- 纠正B报告“中断未完成”的过时叙述；当前QA与历史清单分开，过程截图单独标识，删除已拼接完成的临时tiles。

## 实测与边界

|范围|结果与证据|
|---|---|
|保护性回归|116 HTML、114 canonical及sitemap、50篇文章、47个联盟页面、7,557站内引用；检查无错误；[脚本](regression_check.py)|
|文字/布局/输入方式|补验6类页面×3视口；[实际记录](.design-review/phase2/verification-followup.md)，区分合成tap、缩放模拟与未完成的原生缩放/滚动/读屏|
|性能|5模板禁缓存、150ms RTT、1.6Mbps下载、4倍CPU；观测LCP656–1136ms、CLS0–0.00063；存在50–78ms长任务；[报告](.design-review/phase2/performance-followup.md)|
|设计契约与独立复看|六块契约通过CLI读写；首页手机、文章手机、产品桌面实际渲染并打开复看，符合A；[报告](.design-review/phase2/contracts-followup.md)|
|检测|本次 `detect --json --changed` 返回0、输出`[]`；只代表该次变更源码扫描。前轮dist的495条历史建议保留，四类已归因，不冒称全站运行时零问题|

## 仍开放的门槛

**后续状态更新**：规定首屏工具、多页面overlay、合成触控滚动与生产HTTP检查现已补做，新增焦点缺陷已修复；以[NEXT-VALIDATION.md](NEXT-VALIDATION.md)为最新记录。下面为本轮补齐前的历史状态。

规定 first-viewport 工具连接失败，未完成3–5页live overlay；失败原文与替代浏览器证据均保留。原生200%浏览器缩放、NVDA/VoiceOver、真机滚动及Safari/Android兼容、生产HTTP404/重定向和真实用户CWV尚未验证。不能将本次结果标为完整WCAG认证或生产发布通过。

前轮45张全页图保留作为改造后历史快照；本次标题触达区/控件边线与焦点修正后截图在 [screenshots/after/verification](screenshots/after/verification/README.md)。不新增检查清单持久化，不改产品数据或商家目标。
