# Tendwell — Design QA

## Phase 2 更新（2026-12-13交付）

已完成本地Evidence Atlas组件重构。最终交付、45张完整截图、21项交互检查与保护性回归见[REDESIGN-RESULTS.md](REDESIGN-RESULTS.md)。下面Phase1记录及未勾选清单保留作历史与专项测试要求，不代表本次全部验收通过。未部署；真机、读屏、线上CWV仍未验证。

2026-12-12。分成“本阶段已完成的审查”与“后续实施必须通过的门槛”。本阶段完成不代表批准生产重设计，也不是WCAG/性能认证。

## Phase 1 实际完成

|项目|结果/证据|
|---|---|
|插件版本|实际加载Impeccable4.13.8；运行context一次；读init/document/critique/rubric/audit/new-work/new-work-world/mode-read/operate|
|业务确认|用户选择SEO流量与文章阅读优先；PRODUCT.md记录；无PRD文件被发现，不虚构PRD|
|本地运行|Python release_build.py成功，116HTML/50产品/50文章，check.py errors=[]；静态server127.0.0.1:8765真实访问|
|模板视觉|14个页面/重要状态×3视口=42图；初访consent桌面1图，共43图，screenshots/before|
|截图完整性|CDP6000px分段、按y原位无损拼接；无缩放拼接；完整高度/图像可读检查，索引见screenshots/before/README.md|
|独立判断|A视觉评审与B技术检测隔离；父评审最后综合；不是重复同一上下文冒称双盲|
|技术视口|指南/文章/产品×1440/768/390×844共9态；独立DOM、computed、focus证据；主图视口高900|
|真实交互|目录Compare选择两款成功，第三次被tray阻挡；比较页有选择状态成功；consent Reject真实点击；没有点击商家购买|
|检测|dist225文件/116HTML，3979重复规则命中；有效JSON，Windowsexit1异常已记录；误报人工筛除|
|live overlay|指南390真实成功；文章/产品仅DOM+源码，3–5页overlay覆盖未达成；live-server8400已stop --keep-inject|
|真实参考|RTINGS品类、IKEA房间、iFixit Guide实际截图；iFixit重定向中文；原Troubleshooting404已标明|
|SEO/商业基线|.design-review/protected-baseline.json含116HTML title/description/canonical/JSON-LD/sponsored及关键源文件hash|
|源码保护|Phase1写入文档、截图、审查证据；tracked source diff在交付组装前为空；不改生产源码、不部署、不运行全站polish|

## 证据限制

- Windows Chromium视口模拟，不是真机触控。未完整测iOS Safari/Android Chrome/Firefox、屏幕阅读器和200%全路径。
- 只覆盖模板代表，不是所有114规范URL实例的视觉认证；未抓取GSC/GA4真实用户数据。
- 本地资源时长是热缓存，不是线上CWV；没有Lighthouse、LCP、INP、CLS分数。
- 截图为加载全部lazy图临时调整浏览器DOM，不改源码；不据此判断生产请求策略。固定浮条在拼接图只记录于其浏览器屏幕位置；遮挡结论也有真实点击失败与DOM证据，不只依赖全页图。
- 390/768/1440为Emulation viewport，图宽扣15px滚动条；负15px不是溢出。主metrics复采时compare已选两款，已标为compare-selected；空态PNG来自更早真实空状态。
- 上一轮线上文件比较确认一致，只含Cloudflare注入差异；本次视觉基线用相同构建，不声称重跑整个线上比较。

## 后续代表原型：内容与视觉

以下全是待执行，不得勾成通过。

- [ ] 选定A/B/C并记录哪些是正式约束；更新目标DESIGN.md与sidecar，不混搭三个世界。
- [ ] 选购/对比/检查文章分别设计；真实标题、原始摘要、最长表格与无亲测声明全部存在。
- [ ] 1440/768/390：标题后的第一个主要内容是当前问题答案；390×844在首个主要内容屏可见答案开头，不能先插图/促销/整屏目录。
- [ ] 768文章单列、无目录挤压；桌面正文约60–70ch；手机17–18px，必要说明/来源/动作清晰可读。
- [ ] 指南能通过静态品类/任务入口找到全部50文章；搜索无结果、reset与键盘均可恢复。
- [ ] 产品首屏有真实研究价值和未知状态；历史价格与当前价格区分，不新增假评分/测试奖章。
- [ ] 角色不同的CTA有明显层级：阅读/查证优先，比较次级，商家动作有披露并准确匹配型号。
- [ ] 桌面/平板/手机完整截图复看：首屏、所有表格、图注、来源、相关文章、footer，不能只看hero。

## 响应式、可访问性与交互矩阵

|组件|必须测的状态/操作|通过条件|
|---|---|---|
|导航|默认/手机展开/当前页/Tab/ShiftTab/Escape|有焦点，Escape关闭，焦点不丢；不遮标题/按钮|
|目录/锚点|展开/折叠/长标题/跳转/200%缩放|全部锚点可达且标题不被遮；手机答案先行|
|表格|两/三/多列、键盘、触摸、读屏表头|条件列均可访问；无全页横滚；横滚有提示，容器必要时可聚焦；不丢列关系|
|产品卡|长型号/缺链接/已选/选满/重复点|不截型号关键后缀；pressed反馈可见，动作44px舒适目标|
|比较|0/1/2/3款、第四款、跨类、移除、clear、刷新|3款上限与状态保留；字段对齐；小屏不需记忆整卡；tray不盖内容/按钮|
|比较失败|products.json网络失败、存储受限、无效旧ID|可理解提示与重试/恢复，不输出空白成功；保留可用上下文|
|finder|每类/每场景/更换类/返回|aria-pressed正确，结果与选择对应，不暗示算法测试保证|
|checklist|0–3勾选/reset/离页/返回/存储失败|progress文字同步；保存能力与说明一致，按ASIN隔离（若批准新增）|
|consent|首次/拒绝/接受/重开/撤回|默认无可选分析；拒绝与接受同等易用；不盖阅读与compare；撤回后停止|
|来源与商家|键盘打开/新窗口/精确ASIN|外链属性与提示正确；不得测试下单或产生未经授权对外行为|

- [ ] WCAG2.2AA对比：普通字≥4.5:1、大字≥3:1；控件/焦点相关非文本≥3:1按适用规则核实；B1分类色需实际computed重测。
- [ ] 目标尺寸分别记录：AA24×24及间距/inline等例外；舒适设计44×44。不能按44px计数虚报AA失败。
- [ ] 标题层级/landmarks/alt/label/aria-live/pressed/expanded逐项；完整NVDA或VoiceOver主路径另测。
- [ ] 200%缩放与320 CSS px重排；表格例外适用范围明确，正文不横滚。
- [ ] reduced-motion保留结果状态，默认内容可见；禁闪烁、强制视差、依赖hover或动画才能懂。
- [ ] 至少iOS Safari与Android Chrome真机一次；若设备不可用，明确标未测。

## SEO、GEO、商业与追踪回归

- [ ] URL集合与114canonical数量一致；文章page_id/url、产品slug/ASIN不改；旧锚点全部保留或提供同页兼容。
- [ ] 每页title/description/canonical/robots/OG/Twitter/JSON-LD与基线比对；结构数据与可见正文一致；一页一个H1。
- [ ] 不给未亲测文章生成Review/AggregateRating；没有可见内容不增加FAQ结构数据。
- [ ] 全部50正文/产品事实和31来源集合不意外丢失；文案重写差异需编辑审核，不仅比字数。
- [ ] 47个启用联盟CTA精确ASIN/URL/变体/网络和属性保持；不改变commission或链接来源。
- [ ] sponsor链接的data-product-id/data-placement与affiliate_click参数仍完整；GA/Clarity IDs不变；拒绝前无可选追踪。
- [ ] sitemap/robots、404 HTTP/noindex、canonical重定向、导航内链均查；本地http.server不能代表Cloudflare404状态。
- [ ] 答案为可抓取HTML、来源靠近事实、日期含义明确、未知明确；没有隐藏GEO关键词/虚构作者。

## 性能门槛（未来测量，非本次得分）

- [ ] 对首页/指南/文章/产品/比较做冷缓存与受限网络测试；记录设备、网络、版本与缓存条件。
- [ ] 以实测不回退为底线；参考目标LCP≤2.5s、INP≤200ms、CLS≤0.1须用适当工具/真实用户数据判断，不以localhost DCL替代。
- [ ] 新字体必要字重、授权、自托管、fallback与font-display；不要因三方向研究引入全部字体。
- [ ] 图片仅重点内容eager、其余lazy，有真实width/height和响应式尺寸；新图权利与来源记录齐全。
- [ ] JS不为排版引入框架；交互无长任务和布局读写循环；consent前无额外分析脚本请求。

## 发布门槛

方向批准→代表原型批准→全模板回归→SEO/商业零未解释差异→可回滚变更集→用户明确部署授权。任一P0/P1未解决不能标记“已完成改造”。Phase1交付可以包含公开问题，不能将其说成已修复。

开发服务器与临时证据收尾会记录在screenshots/before/README.md；只关闭本次创建的server/浏览器任务，不碰用户其他服务。

收尾结果：8765网站server、8400overlay server、Ego space18已关闭；拼接tiles及report/meta临时文件已清理，最终PNG与采集脚本保留。全站critique slug不可用，历史持久化按指令跳过（完整DESIGN-AUDIT.md不受影响）；技术快照保存于`.impeccable/audit/2026-12-12T13-31-27Z__project.md`。
