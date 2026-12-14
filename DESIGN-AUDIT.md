# Tendwell — Phase 1 Design Audit

Method: dual-agent (A: /root/assessment_a · B: /root/assessment_b)

2026-12-12；基线86ed249；用户确认第一目标为SEO流量与文章阅读。只读生产源码、实际运行本地构建并采集截图，没有修改生产网站。A先独立判断视觉与任务，B独立检测及测量；A补审手机后仍不读B，父评审最后综合。原始独立报告：[A](.design-review/assessment-a.md)、[B](.design-review/assessment-b.md)。

## 判定

**Implementation Integrity：有产品专属性基础，但尚不足以支撑清晰的阅读型品牌。** 适配表、版本检查、来源边界与“剩余家务”是可保留资产；不是纯通用模板。熟悉的奶油底、斜体衬线hero、圆顶商品图、重复网格和同类线稿，让首页容易被替换成其他生活方式品牌。AI模板化是结构观察，**无法由截图推断实际使用了AI生成**。

最大的业务错位是“站内已经有好内容，但进入答案和查证的路径晚于装饰与重复模块”。推荐改造文章架构与指南索引先于首页艺术化。没有证据支持任何排名/转化提升百分比。

## Design Health Score — critique

|Nielsen启发式|0–4|下一分的具体条件|
|---|---:|---|
|系统状态可见|3|F09检查状态明确；F14浮条不挡内容|
|与现实任务匹配|3|F03情景接在当前问题之后|
|用户控制与自由|3|F09保留/清除检查状态；功能是否增加待批准|
|一致性与标准|3|F08锚点分组、F10按钮语言一致|
|错误预防|3|F11/F13不隐藏必要购买条件，避免邻近误触|
|识别而非回忆|2|F08/F12/F15就近上下文与来源|
|灵活与效率|2|F02/F04分组、快速抵达正文|
|审美与极简|2|F01/F05/F06/F14取消重复决策和遮挡|
|错误识别与恢复|2*|需另测比较超限、网络失败与回访恢复；本项低置信|
|帮助与说明|3|F12证据就近，不要求读到页末才知道范围|
|**合计**|**26/40**|**Acceptable：需结构改造，不是不可用**|

这是专家启发式分数，不是用户研究结果。错误恢复项没有完整故障注入证据，避免伪精确；后续QA单独验证。

## Audit Health Score — technical

|维度|0–4|证据|
|---|---:|---|
|Accessibility|2|B1实测低对比，B2语义跳级；已有skip/focus/原生控件|
|Performance|3|静态输出、小JS、尺寸/lazy；尚无线上CWV|
|Theming|2|token存在，但硬编码和重复cascade仍多；无需为评分强加dark mode|
|Responsive|3|9态实测无文档横溢；768阅读压缩、触点与表格需改|
|Implementation Integrity|3|产品事实边界清楚；样式累积和资料层级需改善|
|**合计**|**13/20**|**Acceptable**|

## 模板与截图覆盖

所有主模板按1440×900、768×900、390×900模拟；Windows滚动条15px，最终完整图片内容宽度分别1425/753/375，不应当作错误视口。Chromium桌面引擎，DPR1、mobile=false；手机是布局模拟，不是触屏真机。完整截图：[screenshots/before](screenshots/before/README.md)。

|模板或重要变体|代表路径|截图前缀|
|---|---|---|
|首页|/|home|
|指南索引|/guides/|guides|
|产品目录|/products/|products|
|品类|/categories/robots/|category|
|条件选购文章|/blog/best-robot-vacuum-for-pet-hair/|article-best|
|对比文章|/blog/roborock-vs-dreame/|article-versus|
|故障/检查文章|/blog/robot-vacuum-not-charging/|article-how|
|产品详情|/products/dreame-x50-ultra/|product|
|比较空态|/compare/（无选择）|compare-empty|
|比较有选择|/compare/（真实点击选择两款）|compare-selected|
|研究方法|/method/|method|
|隐私与披露|/privacy/、/disclosure/|privacy、disclosure|
|404模板|/404/|404|

42张模板/状态图+1张初访consent桌面图=43张。代码还输出404.html（同一模板）与其他品类、产品、文章实例，没有逐一截114个URL；覆盖模板不能证明所有数据变体视觉均通过。选择第三款时tray阻挡，报告记录失败，不声称三款选择已成功。

## 所有问题：每条可定位、可验收

严重度：P0阻断全任务；P1主要困难/已核实AA对比问题；P2可完成但有额外负担；P3局部一致性。视觉F01–F16，技术B1–B5，根评审R1：共22项（P0×0、P1×11、P2×10、P3×1）。不同问题可共享根因，不能把计数当22项互不相关的开发任务。

|ID / 级别|页面与组件；截图/代码证据|问题及用户影响|业务影响（待验证假设）|具体改造|
|---|---|---|---|---|
|F01 P1|三类文章，回答顺序；[best390](screenshots/before/article-best-390.png)，build.py:145–150，metrics.json|短答案排在目录、插画和决策表后。best桌面y1459、手机约1706；versus手机约1740。搜索读者先扫重复内容|早期流失、阅读价值难被感知|标题/摘要/简要披露后直接放条件答案；插画与完整表随后，保留原内容|
|F02 P1|文章目录与正文；[best768](screenshots/before/article-best-768.png)，src/style.css末段断点760|768仍侧栏+正文双栏；目录多项同权、正文偏窄。390已有单列，不误报手机双栏|平板长文阅读和完成率受损|768单列；目录默认可收起，宽屏目录按主题分组；锚点全部保留|
|F03 P1|pet hair文章地域情景；[best1440](screenshots/before/article-best-1440.png)，build.py:151–157|毛发任务之后大段Southwest dry grit+产品图，关联性不清，打断主题|搜索意图可信度、答案连贯性下降|情景保留移至相关扩展并标适用条件；核心毛发章节紧接答案。内容修改另行编辑审批|
|F04 P1|指南索引/长列表；[guides390](screenshots/before/guides-390.png)、[768](screenshots/before/guides-768.png)|50篇同构大卡，手机全页约24kpx；768三列长标题。难定位特定问题|站内发现、继续阅读路径低效|静态品类与任务分组、快速锚点、紧凑行/重点文章两种密度；768双列或列表；保持50URL可达|
|F05 P2|指南缩略图；[guides1440](screenshots/before/guides-1440.png)，build.py:35、124|同类线稿与图内重复标题，不增加区分却占空间|长列表信息密度低、品牌内容像批量模板|紧凑列表不放重复图；重点文章用解释当前问题的图，保留原有真实信息|
|F06 P1|首页finder与类别网格；[home1440](screenshots/before/home-1440.png)，build.py:44–53|七品类选择后再做同层七品类选择，指南入口延后|优先阅读目标被产品发现流程压住|合并类目入口，先明确指南任务，finder作为可选辅助；保留功能和旧URL|
|F07 P1|产品首屏与历史价区；[product390](screenshots/before/product-390.png)，build.py:87|Rating未知/Review count看商家/Current price看商家占主要信息，适配价值更靠后|资料页像残缺电商页，无法先证明站点价值|首屏展示有来源的适配/限制，未知评分保留在事实状态区；不编造替代评分|
|F08 P2|产品锚点；[product1440](screenshots/before/product-1440.png)，build.py:88附近|九个胶囊含Features/Details等相似抽象分类，用户需推断|正文跳转效率低|四个任务组：适配、规格/版本、证据、备选；保留所有细锚点及文本|
|F09 P2|产品checklist；[product390](screenshots/before/product-390.png)，src/app.js:46起、interactive.py:43|进度离页不保存；查制造商再回来需记忆|中断恢复与回访完成率受损|待批准功能：按ASIN本地保存、说明范围与清空；若不加功能，持续明确离页重置|
|F10 P3|全站footer analytics按钮；[privacy390](screenshots/before/privacy-390.png)，build.py:29|原生灰按钮与站内次级动作不一致，抢占底部层级|品牌完成度受损|统一次级按钮样式，保持可重开设置、焦点和按键操作|
|F11 P2|手机产品卡动作；[products390](screenshots/before/products-390.png)，src/style.css:1、尾段|双列卡片内名称与小动作拥挤；不是所有控件都没有44px，compare已覆盖|读者辨认和点击成本上升|单列紧凑产品行或两动作分行44px；评估真实长型号不截关键后缀|
|F12 P2|文章证据入口；[best390](screenshots/before/article-best-390.png)，build.py:163|完整来源仅末尾，早期细说明难读，查证要滚很远|研究可信度难在早期建立|标题后摘要来源类型+跳转；关键事实就近引用；不增虚假作者资历|
|F13 P1|手机文章/产品表格；[best390](screenshots/before/article-best-390.png)、[product390](screenshots/before/product-390.png)，src/style.css decision-table min-width560|Before you choose列初始在横滚外且提示弱，购买限制可能漏读；属于局部滚动，不是全页溢出|判断错误风险、选型内容价值被藏|逐行情景卡或保留首列+显式滚动提示+可聚焦容器；三列文本完整保留|
|F14 P1|比较页固定tray；[compare390](screenshots/before/compare-selected-390.png)、[1440](screenshots/before/compare-selected-1440.png)，src/app.js:10|已在比较页仍显示View comparison，盖住字段与检查项|比较阅读完成率下降|比较页改页内选择工具栏；其他页为固定条预留安全空间与内容底padding|
|F15 P1|比较结构；[compare768](screenshots/before/compare-selected-768.png)、[390](screenshots/before/compare-selected-390.png)，src/app.js:32|整卡字段不对齐，手机上下长卡且图占侧列，读者必须记忆上一型号|比较工具难完成核心任务|桌面按维度行对齐；手机逐维度列两型号，保持名称上下文；未知字段不补造|
|F16 P2|比较共用check；同上、src/app.js:32|三条通用检查看似型号比较结果，差异需读原始标题自行提取|Compare the fit承诺与信息能力落差|标为共通需核查；有来源差异与未知分列；不新增赢家和性能推断|
|B1 P1|产品分类label；src/style.css:1，build.py:34；[技术实测](.design-review/browser-b-extra.json)|8px #788371 / #fffefb约3.9:1，低于普通文字4.5:1（SC1.4.3）|分类辨认、低视力可用性与信任受损|使用达4.5:1语义颜色，分类12–14px，再验证最终cascade|
|B2 P2|目录heading；build.py:34/36/61/65；detector和DOM|h1直接进入卡片h3，结构语义不清；不把跳级本身等同自动AA失败|读屏跳转与文档组织质量下降|卡片用h2，或增加真实列表h2后保留h3；不能加空标题凑级|
|B3 P2|披露/相关阅读/页脚字；src/style.css:1，DOM实测|9–11px辅助说明与10px商业披露较难辨识；小字并非单独WCAG失败|证据与披露不能有效建立理解|必要说明/来源/导航14px左右，保持正文17/18px；长文脚注至少12–14px|
|B4 P2|次级导航、summary等；[技术DOM](.design-review/browser-b.json)|部分独立目标低于44px舒适尺寸；guide Read link约41.6px，产品summary约30.6px|触控容错低|独立目标44px；SC2.5.8只按24px及例外逐对核实，不能把所有小于44当AA违规|
|B5 P2|全站CSS cascade；src/style.css:1、41起及多处media|重复root和多轮末段覆盖，分类硬编码绕过新token；后续维护容易回归|改造成本与跨页不一致风险增大|批准后归并规则与语义token，保持现有功能和响应规则，再迁移目标体系|
|R1 P1|产品目录选择按钮；.design-review/browser-05.mjs执行日志、#compare-tray|真实点击第三按钮时工具报tray intercepts pointer events。可滚动绕过，并非整个比较功能无法完成|发现/比较路径有阻碍|固定条避开点击区、增加底部安全空间、比较页不显示自身跳转；真触控与键盘复测。与F14同根因、不同交互证据|

## 品牌、构图、节奏与认知负担

品牌不是没有体系，而是缺少能跟真实内容共同生长的识别方式。七类设备的差异应由条件、来源和剩余工作体现；重复圆角框与线稿不能承担全部品牌记忆。首页大口号有情绪，但搜索文章不需要另一个品牌演讲。

内在负担来自设备本身：净空、地板、安装、维护和型号。现有三列适配表与三项检查是好脚手架，应保护。外在负担来自重复入口、图内重复标题、九同权胶囊和比较跨卡记忆。按rubric检查：首页single focus/one at a time/minimal choices/progressive disclosure四项失败；指南三项失败；文章四项失败；比较四项失败。并不机械要求所有列表最多四项，关键是分组、层级和用户当下要做的判断。

情绪路径：搜索读者看到准确标题产生期待→装饰/目录/横表延迟答案而怀疑→正文条件恢复信任→页末才查来源。目标改为快速回答→确认适用条件→即时查证→继续阅读，商家动作在研究自然完成后出现。

Persona走查：Jordan首次购买需要明确“该核对什么”，不应先读未知评分；Casey手机中断需要更短入口和恢复上下文；Sam依赖键盘/放大，需要目录不挤正文、表格可访问；SEO落地读者需要当前词对应的问题持续被回答。这些是使用情境，不虚构年龄、收入或调研样本。

## 可访问性、性能与检测误报

detector真实扫描dist，225总文件/116HTML，3979条规则命中；这不是3979个独立bug。重复模板放大计数。主要规则undersized-ui-text2923、tiny-text423、low-contrast91。奶油色、Arial、衬线斜体、短标签字距不自动构成缺陷；隐藏eyebrow不能当作可见拥挤。Windows进程exit1但JSON有效，已记录异常。完整结果：[detector-b.json](.design-review/detector-b.json)。

可见skip和3px焦点实测有效；没有完整读屏/Tab全程认证。9个技术视口无文档横溢；手机横表仍有发现问题。未测试真机触摸、iOS Safari、Android Chrome、200%完整流程。

CSS约32.8KB、app.js约7.5KB、analytics.js约3KB、products.json约29.8KB，50张JPEG合计约2.45MB；这不是单页冷载荷。本地热缓存DCL12.6–35.9ms不代表线上CWV。没有Lighthouse/LCP/INP/CLS/真实流量数据，不承诺速度分数。截图为了完整采图临时加载所有lazy图，不能据截图网络状态判断生产lazy失效。

## 保护中的优势

- 静态正文、来源链接、可爬内链；原生表单和details不应被复杂组件替换掉。
- 明确无亲测、历史预算与当前价格不同、型号/变体/ASIN独立。
- 17–18px文章正文与70ch上限已有良好基础；不是全站字号都应增大。
- 有比较反馈、筛选数量、空态、主要44px目标和减少动态效果规则。

## 建议行动与实施边界

先批准方向，再按REDESIGN-PLAN执行：`shape/layout`处理F01/F02/F04；`clarify/typeset`处理F07/F08/B3；`adapt`处理F13/F14/F15/R1；`colorize/harden`处理B1/B2/B5；逐模板复跑critique/audit。只有全部约束回归通过后才进入限定范围的polish，**本阶段未运行polish**。

## Run Notes

目标为现有全站模板（聚合报告，不假装某个单URL评分覆盖全站）。A/B独立子代理；ignore.md不存在；源码无修改。mutable preflight成功；指南页390实际注入detect.js并出现检测日志，页面visible；文章/产品为DOM和源码覆盖，**未完成要求的3–5页overlay**，不能声明全量overlay。浏览器无[Human]标签能力。live-server8400已stop --keep-inject；网站只读server8765将在报告前关闭。长页单张截图失败，改CDP6000px分段无损拼接，完整图已检查；短图不拼接。独立B截图失败没有当作视觉证据。临时采图文件保留于.design-review作可复核材料，拼接tiles清理情况见DESIGN-QA。没有实施，所以不运行changed UI检测或发布。

Questions skipped: read-only assessment；用户选择放在Phase1交付后的方向评审，不另行打断审查。第一轮，无同目标历史趋势。

持久化：全站`.`无稳定critique slug（工具返回`no stable slug for input`），按指令跳过critique历史，不伪造单页趋势。Not saved: critique one page, component or file to keep its history. 聚合技术报告已保存至`.impeccable/audit/2026-12-12T13-31-27Z__project.md`。用户要求的DESIGN-AUDIT.md始终为完整主交付。8765站点服务器和本次浏览器space已关闭；拼接tiles及三份持久化临时文件已清理，最终43张全图与可复现脚本保留。
