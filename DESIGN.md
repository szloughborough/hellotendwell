---
name: Tendwell — Evidence Atlas
description: User-selected Phase 2 implementation; research-first home-care publication
colors:
  surface: "#ffffff"
  surface-subtle: "#f3f6f7"
  surface-evidence: "#e8eff2"
  ink: "#202d33"
  navy: "#17384a"
  muted: "#50616b"
  line: "#cbd6dc"
  action: "#17384a"
  action-hover: "#28566b"
  focus: "#255da2"
  pending: "#ebc85b"
  pending-ink: "#4a3909"
  pending-surface: "#f9f1d5"
  control-line: "#7a8f9b"
  control-line-inverse: "#90a7b2"
typography:
  body:
    fontFamily: "'Source Sans 3', Arial, Helvetica, sans-serif"
    fontSize: "18px"
    lineHeight: 1.6
  reading:
    fontFamily: "'Source Sans 3', Arial, Helvetica, sans-serif"
    fontSize: "18px"
    lineHeight: 1.75
  heading:
    fontFamily: "'Source Serif 4', Georgia, serif"
    fontWeight: 500
    lineHeight: 1.15
    letterSpacing: "-0.025em"
  note:
    fontSize: "14px"
  label:
    fontSize: "15px"
  control:
    fontSize: "16px"
  directory-copy:
    fontSize: "17px"
  quick-answer:
    fontSize: "19px"
  lead:
    fontSize: "20px"
  subheading:
    fontSize: "22px"
  directory-title:
    fontSize: "23px"
  hero-index:
    fontSize: "25px"
  guide-title:
    fontSize: "26px"
  mobile-detail-heading:
    fontSize: "27px"
  mobile-section-heading:
    fontSize: "28px"
  group-heading:
    fontSize: "30px"
  article-section-heading:
    fontSize: "32px"
  mobile-article-title:
    fontSize: "33px"
  section-heading:
    fontSize: "34px"
  mobile-product-title:
    fontSize: "36px"
  mobile-home-title:
    fontSize: "44px"
  article-title:
    fontSize: "46px"
  page-title:
    fontSize: "48px"
  home-title:
    fontSize: "64px"
  compact-meta:
    fontSize: "13px"
  compact-heading:
    fontSize: "21px"
  intermediate-heading:
    fontSize: "24px"
  narrow-title:
    fontSize: "35px"
  intermediate-title:
    fontSize: "39px"
  tablet-product-title:
    fontSize: "42px"
  tablet-home-title:
    fontSize: "54px"
rounded:
  control: "4px"
spacing:
  space-1: "4px"
  space-2: "8px"
  space-3: "12px"
  space-4: "16px"
  space-5: "24px"
  space-6: "32px"
  space-7: "48px"
  space-8: "64px"
  space-9: "96px"
components:
  button-primary:
    backgroundColor: "{colors.action}"
    textColor: "{colors.surface}"
    rounded: "{rounded.control}"
    padding: "12px 20px"
    height: "48px minimum"
  button-primary-hover:
    backgroundColor: "{colors.action-hover}"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.navy}"
    rounded: "{rounded.control}"
    padding: "12px 20px"
    height: "48px minimum"
  compare-button:
    backgroundColor: "transparent"
    padding: "10px 12px"
    height: "44px minimum"
---

# Design System: Tendwell — Evidence Atlas

## Local media correction — 2026-12-18

仅适用于未部署的研究预览：当产品图缺少许可、准确型号对应或合格质量时，使用文字缺图状态，不保留空大图框，不提供无效大图链接。详情优先显示型号、摘要和已核查要点，缺图说明置后；卡片与比较保留阅读和比较功能。所有原始图档保留归档，获准前不进入预览文件集或社交/结构化数据图片引用。此规则落实 affiliate-site-builder 的明确素材许可要求，不代表当前已拥有替换素材。见 [素材复核](reports/MODEL-MEDIA-REVIEW.md)。Evidence Atlas 的视觉方向和其他现有规范继续有效。

## Overview

**Creative North Star: "Evidence Atlas（证据图谱）"**

Evidence Atlas（证据图谱）是用户已选择的 Phase 2 视觉方向：把 Tendwell 做成可查询的家庭设备参考出版物。冷静、明确，愿意把未知写出来；识别点来自条件、事实与尚待确认的分层。

本规范记录 2026-12-14 当前分支实际实现，依据 src/style.css 最终 cascade、build.py、src/app.js 与 src/analytics.js；不是线上发布或认证。Phase 1 暖纸深绿基线已归档至 .design-review/phase2/phase1-DESIGN.md 和 phase1-PRODUCT.md，不再作为当前规范。

**Key Characteristics:**

- 白底、深海蓝框架、细线与低圆角。
- 先回答搜索问题，再提供目录、来源和可选购买路径。
- 精确型号、历史快照与证据范围始终可辨。

## Colors

白色阅读底、深海蓝框架与灰蓝证据分组形成平静的资料出版物。frontmatter 是当前实际 token（2026-12-14 补齐已使用的字号与语义边框值）；旧 paper/green/sand/peach 变量只是兼容别名，不能据此恢复旧色板。

### Primary

navy/action 用于标题、导航结构与主动作；action-hover 为按钮悬停。pending 用于选择高亮和品牌标记的黄色格；待确认标签实际使用浅黄 #f9f1d5 配 pending-ink 与文字，不把黄色当核验通过。

### Neutral

surface 为阅读底，surface-subtle 为目录图片底、表单与备注，surface-evidence 为答案及来源范围分组。ink 是正文、muted 是辅助信息、line 是结构线。focus 提供 3px 焦点描边，offset 4px。

## Typography

Source Sans 3 用于正文、导航、表格及操作；Source Serif 4 用于 h1/h2 与指南标题。两套 latin 可变 woff2 已自托管在 assets/fonts，font-display:swap，回退 Arial/Helvetica 与 Georgia。实现声明字重范围 200–900；不据此声称覆盖所有语言字形。

正文基础 18px/1.6，文章 18px/1.75、最大 68ch；700px 以下普通正文 17px，文章仍为 18px/1.7。h1 基础 48px，首页 64px，文章 46px；手机首页 44px、文章最终覆盖 33px、产品 36px。h2 基础 34px，文章 32px、手机 28px。导航 16px、来源/必要说明 14–15px；指南行标题 23px。标题由内容换行，不人为锁定断句。

## Layout

内容容器最大 1240px，桌面宽 calc(100% - 96px)，1050px 以下减 64px，700px 以下减 40px。间距采用 frontmatter 的 4/8/12/16/24/32/48/64/96px 实际尺度。

首页为无装饰商品 hero 的研究索引：左侧任务标题与阅读入口，右侧起步文章索引；随后主题入口和研究范围。指南按品类分组为标题、摘要、阅读链接的列表。产品目录以 7 个原生 details 品类组组织，首组默认展开，50 条产品静态内容全部保留；筛选会自动展开命中组。组内桌面三列，1050px 两列，700px 改为小图与资料并排；产品详情手机先摘要后产品图。

文章桌面为 minmax(0,68ch) 正文与 260px 目录/证据栏，间距 64px；900px 以下折叠侧栏，答案后的原生 details 目录可展开。700px 以下 decision-table 逐场景行呈现，data-label 保留字段名；比较从维度横向对齐改为每个维度内逐型号列示。其他真实断点为 1050px、360px，不能把设备名称当内容规则。

## Elevation & Depth

主体采用平面层次、底色和边线；当前组件没有卡片投影或悬停抬升。比较选择条在正常文档流，analytics consent 插入站头之前也在正常文档流。短暂反馈 notice 仍为底部固定状态提示，不能误记为所有状态都无覆盖。仅原生锚点平滑滚动；prefers-reduced-motion 时取消平滑滚动。

## Shapes

按钮、输入框与答案区采用 4px 小圆角；资料条目主要依赖直线与留白。品牌标记为四格，其中末格黄色。保留产品原图比例与原色；product-art 采用 block 与 object-fit:contain 约束图片，避免 grid 最小尺寸造成溢出。contain 图片不代表安装或测试证明。

## Components

- **Navigation — 出版物框架。** 主导航、独立主题导航、手机 Menu（700px）和页脚提供真实链接；当前页由 aria-current 和底边框标识。
- **Buttons — 阅读优先的动作。** 深蓝主按钮与白底 secondary/light 均至少 48px；文本阅读链接、compare 和辅助控件至少 44px。hover 用背景或下划线；全局 focus-visible 3px；compare aria-pressed 配底色与边框；原生 disabled 降透明度至 .55。
- **Guide entries — 问题先于缩略图。** 品类目录用边线分隔的三段资料行；700px 单列，品类跳转移入 details。首页精选仍可用三列指南条目，900px 两列、700px 单列。
- **Product records — 精确身份与证据范围。** 产品图、型号、适配检查、历史预算、快照日期、来源范围、Read profile 与 Compare。详情先呈适配摘要，价格/评分/ASIN、历史价 offer-context 与原 price_context 商业动作均放在 Price, rating & listing status 可展开资料区，保留全部 placement；正文底不再相邻重复价格卡 CTA。没有来源时明确待确认。
- **Answer and sources — 答案先行。** 标题、日期/研究范围与简短披露后立即答案；标题下不再重复 dek，唯一可见摘要放在 quick-answer（SEO 继续使用同一数据）；其后来源范围、手机目录、正文与 Sources & scope。桌面目录含证据摘要，说明没有亲测。
- **Filters — 原生且可恢复。** 有标签的 input/select 至少 48px；reset、结果数、无结果状态在页内。筛选不替代静态品类与文章链接。
- **Comparison — 同一维度对齐。** 最多三款、本地保存选择；满三款时工具栏显示上限说明并移除新增入口。按维度显示型号信息，表前明确通用品类检查不是实测差异。空选择、加载 aria-busy、失败重试与移除存在；没有“只看差异”功能。
- **Finder and checklist — 可选辅助。** 原生按钮 aria-pressed 选择任务与情境；检查清单含原生 checkbox、progress、状态和重置，离页不保存检查进度。
- **Consent — 文档流中的选择。** accept/reject 同为白底 48px 控件，默认不加载可选分析；页脚可重开。700px 单列，不以固定面板遮正文。

本记录没有执行浏览器检查、读屏测试或线上性能测量；不能据 CSS 声称完整 WCAG 合规、所有 error/loading/disabled 组合覆盖或字体加载性能达标。发布、内容真实性与跨页 QA 由独立验收记录承担。

## Do's and Don'ts

### Do:

- **Do** 使用 18px/1.75、68ch 的文章阅读规格，手机保持 18px/1.7。
- **Do** 在产品资料与比较中保留型号、来源范围、历史日期和未知字段。
- **Do** 将主导航与主题导航、指南品类分组和文章目录作为真实链接提供。

### Don't:

- **Don't** 将来源链接或目录快照包装为亲测、评分或性能核验。
- **Don't** 恢复圆顶商品 hero、重复装饰缩略图或覆盖正文的比较浮条。
- **Don't** 将本地实现记录表述为 WCAG 认证、线上性能结果或 SEO 效果证明。

## Affiliate Site Builder adaptation — 2026-12-17

继续使用 A / Evidence Atlas。产品卡片先展示至多3条已有厂商事实，保留完整来源摘录用于核对；不足时明确资料缺口。卡片不显示价格或直接购买动作，历史价格与全部联盟placement仍在详情。详情以约50词摘要加3–5条可验证要点为目标；目前只完成资料较完整的两个样例，不给其他型号拼凑摘要。单图仍为单图，允许键盘打开原图，不复制成虚假图库。手机原图入口固定120px宽、object-fit contain、3px focus ring。

事实列表沿用body字体16px/1.55，说明文字14px，全部使用现有ink/muted/line token。该改造不表示新的视觉方向或全站内容已批准。截图及范围见screenshots/affiliate-v2/README.md。

## Category visual navigation — local 2026-12-18

Seven category pages now reuse the homepage's editorial scene language: compact contextual hero; visible counts linking to the complete guide and model sections; three whole-anchor photographic reading tasks; original fit checks; full reading list, routine and model profiles. Existing H1/H2 contracts remain unchanged. Warm lifestyle photos illustrate context and carry explicit AI disclosure; they never substitute for withheld real product photos.

Desktop uses three image entries across; at 600px and below the layout becomes three rows with 112px square thumbnails and text/action alongside. The decorative cover is omitted on small screens so functional picture links appear earlier. Full guide summaries remain visible in a two-column reading list, one column on mobile. Interaction uses native links, visible arrows, a hover underline and 3px focus outline. Scene crops preserve aspect ratio through CSS, with no new JS dependency or interaction required for navigation. CSS remains scoped to category component classes.

This is a completed local implementation and scoped browser review, not deployment authorization or a new full-site production approval. Evidence and preservation checks: reports/CATEGORY-VISUAL-REVIEW.md.

## Logo — Home & Guide, local 2026-12-18

The user requested a concrete logo. The local header now uses an original house-roof/open-guidebook vector, replacing the former four-square icon. Navy #17384a outline, a single #ebc85b right page, Source Serif 4 wordmark, existing tagline. Header icon 42px, 36px below 700px, native home link with preserved accessible name and minimum 48px target. A currentColor monochrome SVG supports reverse-white use; the favicon uses simplified heavier strokes and a content-version URL. Sources and verified browser previews: reports/LOGO-HOME-GUIDE.md. This local implementation is not yet deployed and does not imply trademark clearance.
