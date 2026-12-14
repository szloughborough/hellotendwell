# Assessment B — 技术审查与独立检测证据

方法：独立子代理 /root/assessment_b；只读 PRODUCT.md、源码、检测结果与自身浏览器证据；未读 Assessment A。审查目标是英语家居研究出版站，SEO落地与阅读优先。没有修改生产源码或部署。

## Audit Health Score

|维度|0–4|依据|
|---|---:|---|
|Accessibility|2|产品卡8px分类文字实测对比不足；目录heading跳级；已有skip、焦点与标签|
|Performance|3|静态HTML、小型JS、图片尺寸与lazy策略；仅本地热缓存测量，无法证明生产CWV|
|Theming|2|root颜色token存在，但组件大量硬编码颜色和后置覆盖；产品无需暗色模式，不将缺少暗色算缺陷|
|Responsive|3|三类页面×三视口无文档横向溢出；多个目标低于44px；未在触屏真机验证|
|Implementation Integrity|3|产品事实与研究边界明确，系统基本一致；重复CSS与残余细小标签降低一致性|
|总分|13/20|Acceptable，技术问题需有针对性修复；不是WCAG认证|

## 检测范围与结果

运行插件 scripts/impeccable.cmd detect --json dist。dist共225个文件，实际规则命中覆盖116个HTML（包含两份404）；结果保存在 `.design-review/detector-b.json`。工具有JSON有效输出，但Windows进程exit=1（不符合文档0/2约定），不能把退出码当作无结果。3979个规则命中不等于3979个独立缺陷；模板与内联样式重复扩大计数。

|规则|命中|
|---|---:|
|undersized-ui-text|2923|
|tiny-text|423|
|cream-palette / hero-eyebrow-chip / overused-font / wide-tracking|各116|
|low-contrast|91|
|kicker-above-heading|62|
|cramped-padding|10|
|skipped-heading / side-tab|各2|
|gray-on-color / italic-serif-display|各1|

确认：产品卡分类 `#788371` / `#fffefb` 约3.9:1，小字低于4.5:1；指南与产品目录h1后直接h3。误报/不采纳：hero-eyebrow很多由 src/style.css:49 的display:none覆盖；不能报告隐藏文字对实际阅读的伤害。cream、Arial、serif italic、短大写label并非自动缺陷。wide-tracking仅用于短标签时合理。源码读取到旧样式不代表最终cascade；需以computed style为准。side-tab不能仅凭规则推断交互失败。

## 浏览器实测

Ego Lite Chromium 158，taskSpace18内新建独立p2，未操作p1。http://127.0.0.1:8765。指南 `/guides/`、文章 `/blog/best-robot-vacuum-for-pet-hair/`、产品 `/products/dreame-x50-ultra/`，各1440×844、768×844、390×844，deviceScaleFactor1、mobile=false；属于桌面引擎视口模拟，不是实际触控。

DOM数据 `.design-review/browser-b.json`、computed验证 `.design-review/browser-b-extra.json`。九态scrollWidth均为设定width减15px（垂直滚动条），无文档横向溢出；不能把负15误称裁切。图像lazy未滚入视口时naturalWidth0且complete=false不是坏图；所有已完成图片未检出失败。产品首图eager，卡图lazy，有width/height。

首次Tab实测聚焦Skip to content，出现3px橙色outline，目标125.84×45.59，top10，说明skip与焦点可见。未完整遍历所有控件/屏幕阅读器，未宣称键盘全通过。源码具有原生button/select/details/summary和aria-pressed；无鼠标专用拖拽控制。

mutable preflight通过：改document.title、append script并执行window标记，随后恢复title、移除测试script。live-server实际启动8400，指南390视口注入detect.js成功，页面visibilityState实测visible；控制台出现tiny-text 9px、wide-tracking .12em、undersized-ui-text（指南分类9px）、straggler等真实检测日志。没有CSP阻断证据。没有“[Human]”标签能力，不冒称已标记。只指南页完成overlay；文章与产品通过DOM和源码检测，未运行其overlay（浏览器截图失败后缩小overlay执行范围），属于要求3–5页overlay的覆盖限制。p2截图实际报Unable to capture screenshot；未将失败图片当视觉检查证据，父代理可用独立截图补充。live-server已执行 stop --keep-inject，输出Stopped live server on port 8400；p2已关闭，未finish整个space。

## 核实技术问题

### B1 · P1 · 分类标签对比不足

位置：src/style.css:1 `.card-body .eyebrow{font-size:8px;color:#788371}`；移动规则:3为7px。build.py:34生成卡片。实测文章、产品相关卡片computed为8px、rgb(120,131,113)，底rgb(255,254,251)。影响：阅读型号品类时低视力读者难以辨认；SC1.4.3。修复：改为达4.5:1的语义token，标签至少12–14px并校验最终cascade。命令：$impeccable colorize / typeset。

### B2 · P2 · 目录标题跳级

位置：build.py:34、36统一h3卡片；61、65目录只有h1，没有父h2。detector确认两个目录，浏览器确认guides h1→h3。影响：heading导航层级不清；跳级本身并不自动证明SC1.3.1失败。修复：目录卡片改h2或增加有意义的列表h2并保留子h3，不能仅为填级加空标题。命令：$impeccable harden。

### B3 · P2 · 阅读辅助与商业说明字号过小

位置：src/style.css:1 `.inline-disclosure`10px、`.disclosure`9px、`.footer-top`链接11px、`.read-link`11px、`.guide-card .eyebrow`9px；build.py:36。浏览器产品/文章“How this works”10px、11px高，指南read-link11px。影响：来源、联盟说明和继续阅读低于主体视觉权重，放大与辨认负担；小于12px不是独立WCAG失败。修复：将必要说明与导航统一到至少12–14px，主内容保持现有17/18px。命令：$impeccable typeset。

### B4 · P2 · 次级目标未达到44px舒适尺寸

位置：src/style.css:1 footer link、header nav、read-link；:3移动read-link；build.py:36、107。390实测指南read-link335×41.59，产品summary335×30.59，logo125.3×35。九态小于44目标数：指南16/15/61，文章35/33/33，产品34/33/30。影响：触控容错较弱。修复：独立导航/summary提升44px，审查footer行距。**不是全部WCAG AA失败**：SC2.5.8要求24px且有间距、inline等例外；正文17px链接19px高属于inline例外，20×20checkbox外围label有padding14且整行可点击。44px为增强/舒适建议。未完成24px中心圆全量碰撞计算，不能把small24计数当违规计数。命令：$impeccable adapt。

### B5 · P2 · CSS覆盖累积削弱token可靠性

位置：src/style.css:1 root muted初值、:41再次root；:1旧10px输入、:35移动16px、:66最终16px；:4与:99多套reduced-motion。影响：源码扫描虚警与后续维护误改风险，局部分类颜色绕过muted导致B1。修复：归并基础/组件/响应式规则并把语义颜色映射token；保留当前计算结果后再做批准后的视觉改造。命令：$impeccable document / harden。

## 性能实测与限制

本地热缓存DOM Content Loaded九态12.6–35.9ms；resource transfer多为0–600bytes（缓存/304），不能代表冷启动总载荷。静态资产磁盘大小：style.css32811bytes，app.js7517，analytics.js2955，products.json29776，指南SVG约1KB。没有Lighthouse、LCP、INP、CLS或网络节流实测，不能虚构分数/生产速度。图片采用尺寸约束与lazy，不把首图eager当缺陷。图片实际JPEG最大体积与冷启动总量未完整分析，Performance3是实施观察评分，非线上性能结论。

## 积极发现与后续

保留静态可抓取正文与有意义的来源；研究/亲测、历史价格/现价区分清楚。已有可见skip、原生控件、44px主要按钮、响应断点、减少动态效果与表格局部滚动。先修B1，再B2/B3/B4，归并B5，最后 $impeccable polish。无P0；P1×1，P2×4，P3×0。仅写审查文件与证据脚本，未保存Impeccable快照（delegated run，交父代理统一持久化）。Questions skipped: delegated run。
