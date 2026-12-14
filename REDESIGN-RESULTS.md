# Evidence Atlas — Phase 2 前后对比

实施基线：86ed249。开发分支：redesign/evidence-atlas。生产回滚分支：rollback/production-86ed249。没有推送或部署。

## 实际改造

|范围|改造前|改造后|
|---|---|---|
|全局体系|暖纸绿、累积CSS覆盖|白底深海蓝语义token，自托管Source Sans 3/Source Serif 4，许可证随附|
|导航与首页|圆顶产品hero、重复品类选择|出版物导航、主题入口、真实指南研究索引、可选finder|
|产品目录|50张同权商品卡|原生品类折叠组，筛选展开命中组；型号、适配检查、日期与证据范围明确|
|指南索引|重复线稿大卡|按主题分组的紧凑文章行，保留50篇静态链接|
|比较|整张长卡、固定浮条遮挡|按判断维度对齐；手机逐维度重复型号；页内工具栏；三款上限、错误重试|
|文章|图、目录、表格先于答案|唯一答案先行、就近来源入口；768单列；手机表格逐行显示条件|
|产品详情|未知评分/价格占首屏|已有适配依据先行，价格/评分/历史报价可展开；所有商业placement保留|

## 量化前后

|指标|Before|After|
|---|---:|---:|
|pet hair文章答案顶部，1440|约1459px|约479px|
|pet hair文章答案顶部，390|约1706px|约558px|
|versus文章答案顶部，390|约1740px|约520px|
|指南手机全页高度|约24407px|约14567px|
|独立视觉critique|26/40|30/40，已审视觉/UX范围SHIP|

坐标来自同一Chromium视口模拟；默认折叠状态不同，页面高度下降不是排名或业务增长证明。

## 回归证据

`python release_build.py` 与 `python regression_check.py` 通过。116 HTML路径、114 canonical、50篇正文/来源、4份保护数据文件、47个有启用联盟链接的页面保留。逐页Title、Description、Canonical、JSON-LD与基线相同；联盟URL、属性、次数和placement相同，允许布局重排。

21项实际浏览器交互检查全部通过，含筛选空态/重置、品类展开、三款上限、刷新保留、移除/清空、网络失败重试、finder、checklist、FAQ、菜单/Escape、分析同意与撤回、affiliate_click产品与位置参数。分析测试阻止第三方网络，商家点击阻止导航。一次测试错误使用了另一产品ASIN，修正测试预期后单独复核通过，没有改动真实产品数据。

45张完整截图覆盖1440/768/390；另外保存组件过程和consent状态图。最终证据以screenshots/after根目录为准，components目录含中间版本。

## 评审与限制

独立A、B分开评估。A发现桌面图片重叠，已修复共享图片区并复核；重复摘要、满三款新增入口、共通检查说明与底部重复报价层级也已修正。A最终在已审视觉范围给出SHIP；不代表生产部署批准。

未做真机触控、完整读屏、线上CWV/GSC/GA4效果验证，不声称WCAG认证。检查清单仍明确离页重置，没有增加未经确认的持久化功能。没有新增产品测试、评分、实时价格或专家背书。

## 文件

- [全部改造后截图](screenshots/after/README.md)
- [桌面前后对比](screenshots/after/comparison-1440.jpg)
- [手机前后对比](screenshots/after/comparison-390.jpg)
- [独立视觉评估](.design-review/phase2/assessment-a.md)
- [交互检查](.design-review/phase2/interactions.json)
- [当前设计规范](DESIGN.md)

## 技术 audit 收尾

独立B已完成[有界技术报告](.design-review/phase2/assessment-b.md)，附16态浏览器测量与检测结果。此前写成“最终报告中断”不准确，现更正；B未完成全套overlay，不能据报告存在推定该工具检查通过。

|维度|Before|After（有界专家评估）|
|---|---:|---:|
|可访问性|2|3|
|性能实施|3|3|
|主题体系|2|3|
|响应式|3|3|
|实施一致性|3|3|
|总分|13/20|15/20|

16态覆盖首页、文章、目录与产品详情，测量中均无文档横溢；图片记录无已观察溢出，单H1保持。检测输出495条建议（274 cramped-padding、157 design-system-color、63 design-system-font-size、1文案节奏），均不能直接等同独立缺陷；品牌框架边线无padding等属于需要上下文判断的建议。未据这些计数宣称零缺陷或完整AA通过。

主要限制仍是全键盘/读屏、24px间距例外逐项验证、触屏真机、线上性能与跨浏览器；未完成的3–5页overlay不算通过。短目标包含正文内联链接，不能把所有不足44px都算AA失败。技术得分反映实施改善，不能替代发布前专项测试。

技术原始证据：[16态测量](.design-review/phase2/b-measure.json)、[检测输出](.design-review/phase2/b-detector-dist.json)。未获得部署授权前保持本地评审状态。
