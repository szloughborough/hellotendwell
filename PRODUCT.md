# Tendwell — Product Context

## Local model and media review — 2026-12-18

全部 50 个型号保留。本地核验覆盖增加至 48 款、144 条字段；Aiper Scuba S1 2026 和 GarveeLife 的准确对应资料仍缺失。图片原件全部保留，但没有许可证明的 50 张旧素材在独立研究预览中集中停止展示；没有生成虚假外观或放大占位/低清图。三款新核验依据、两款缺口及素材恢复条件见 [MODEL-MEDIA-REVIEW.md](reports/MODEL-MEDIA-REVIEW.md)。当前验收见 [FINAL-SITE-QA.md](reports/FINAL-SITE-QA.md)。未推送、未部署；这不更新历史生产批准。

## Current maintenance scope — 2026-12-17

上一轮改造已获用户授权，于2026-12-14发布到GitHub与Cloudflare，生产源提交01c26c7。下文Phase 1/2的“禁止部署”和86ed249对比为当时阶段记录，不是当前上线状态。

本轮用户要求安装affiliate-site-builder 2.0.0并按其原则改造。已在codex/affiliate-v2-adoption分支适配证据卡片、两款详情摘要、目录引导、集中质量契约、来源/素材盘点、哈希绑定QA和导出守卫。保留现有Python/Cloudflare、7品类、已发布URL、SEO元数据、原始事实、联盟/追踪和A方向；具体例外见quality.config.json。完整内容门槛尚未通过，没有把技能默认单品类Astro/Hostinger或新审批当作当前用户决策。此轮仅本地预览，正式站仍为01c26c7。

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

面向美国、阅读英语内容、正在研究家居维护设备的消费者。覆盖机器人吸尘器、地面清洁、洗衣、草坪、泳池、窗户和洗碗设备。站内目录门槛为历史目录价格 US$300 以上；这描述选品范围，不代表用户收入或即时价格。

核心情境：从 Google 等搜索进入具体问题文章，先理解适配条件、维护负担和型号差异，再查看产品资料与来源。家庭构成、年龄、收入与渠道占比没有调查数据，不作事实断言。

## Product Purpose

帮助用户判断设备是否适合自己的空间、安装条件与维护习惯。

2026-12-12 用户确认：本次改造第一目标为 **SEO 流量与文章阅读**。联盟点击为次级目标，不以促销压过回答质量。建议衡量自然搜索落地、有效阅读、目录跳转、相关指南继续阅读；具体基线与目标值待取得 GSC/GA4 数据。

## Positioning

研究型、多品牌家居设备导购出版站；不是 SaaS，也不是直接交易商店。内容明确不声称实验室评测或亲手测试。差异化机会在于适配检查、来源透明、实际仍需完成的家务与安装条件；这些是现有机制，不代表已经证明优于竞品。

## Operating Context

主要路径：搜索问题 → 文章直接回答 → 场景/限制/来源 → 相关指南或产品资料 → 可选三款比较 → Amazon 查看当前价格和具体变体。回访也可由指南索引、品类或产品目录进入。

商业模式：Amazon 联盟导购，现有 50 个产品中 47 个启用联盟 CTA。零佣金、用户量、转化率与收入数据均未提供。

## Capabilities and Constraints

Python 标准库生成静态 HTML；`python release_build.py` 输出 `dist/`，Cloudflare Pages 承载。50 篇指南、50 个产品、7 个品类；114 个规范 URL，另有两种 404 输出。筛选、三款比较、场景 finder、检查清单与 analytics consent 为现有能力。 Phase 2 产品目录采用 7 个原生 details 品类组，首组默认展开、筛选自动展开命中组，50 条静态资料保留；文章摘要只在 quick-answer 可见，SEO 数据保留。历史价格与相关商业动作归入产品价格/评分折叠区，placement 保留；比较满三款显示上限说明。

Phase 1 调研已完成；用户明确选择 A · Evidence Atlas，授权 Phase 2 全站组件重新设计与本地实现。工作分支为 `redesign/evidence-atlas`，回滚点为 `rollback/production-86ed249`。禁止部署。本阶段必须保护 URL、title/description、canonical、JSON-LD、关键词对应、核心正文、ASIN/变体/联盟链接、追踪与功能逻辑。数据更新属于单独内容校核，不能借重设计删除商业事实。

SEO：保留静态可抓取正文、内部链接与 sitemap；避免重设计改变搜索意图。GEO 此处指生成式搜索可引用性（工作定义，待业务确认）：回答简明、条件明确、证据可追溯，不能承诺被引用或排名提升。

## Brand Commitments

名称 Tendwell，现有口号 Less upkeep. More living.；现有英文语气克制、强调适配与来源。不虚构测试、评分、实时价格、销量、专家背书或用户证言。用户已选择 A · Evidence Atlas（证据图谱）：冷静、明确，以条件、事实与尚待确认分层，白底深海蓝框架、来源透明与答案先行。Source Sans 3 / Source Serif 4 已用于实现；当前实际规范见 DESIGN.md。Phase 1 视觉历史见 .design-review/phase2/phase1-DESIGN.md 与 phase1-PRODUCT.md。

## Evidence on Hand

README.md、release.json、build.py、interactive.py、seo_enrich.py、src/、data/articles.json、data/products.json、data/guide-routes.json、public/products/。当前基线提交 `86ed249`。此前公开部署对比：107 个静态文件逐字节一致，116 个 HTML 移除 Cloudflare 注入后与构建一致。data/brand.json 的 domain_status 仍是历史状态，不当作域名当前状态。

## Product Principles

1. 回答搜索问题先于要求购买。
2. 把产品事实、目录快照、研究推论和亲测明确区分。
3. 保留型号与场景上下文，降低跨页记忆负担。
4. 阅读与证据可信度优先于装饰和夸张商业表达。

## Accessibility & Inclusion

后续验收建议以 WCAG 2.2 AA 为目标（改造验收建议，不代表当前认证）；支持键盘、缩放、减少动态效果和手机阅读。

## Open Decisions

方向 A 已由用户明确批准，Phase 2 本地实施不等于发布批准。没有真实 GSC/GA4 基线、读者研究、图片新增授权和编辑作者资历资料。不得将设计假设写成已验证事实。
