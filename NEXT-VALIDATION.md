# 下一步验收 — 2026-12-14

继续本地验收及生产只读检查；未推送、未部署。

## 新增修复

- 正文 landmark 增加 `tabindex="-1"`，Skip to content 能真正移动键盘焦点，且不增加常规 Tab 停靠点。
- 比较列表删除后，焦点移至剩余型号的移除按钮；清空及旧型号恢复后移至可用正文/控制。比较栏清空后返回可见产品控制。
- 分析偏好关闭后返回打开它的按钮；初访没有来源控制时返回正文。未改变同意、撤回、联盟事件或统计ID。

## 实际验收

|项目|结果|
|---|---|
|规定 first-viewport|实际成功运行。`.hero-copy` 主张区：390×844可见81%，1440×900可见100%；主要阅读CTA完整可见且可点击。首次选整个`.atlas-hero`（还包含后续文章索引）手机仅39%，此容器检查仍为失败，不把它写成整个hero首屏可见。没有为了通过而隐藏内容或改小字体。|
|多页面overlay|指南390、文章390、产品1440均成功注入；日志均出现`[impeccable] No anti-patterns found.`。未产生问题高亮节点，因此不声称存在可见缺陷框；只证明这三个页面/视口的本次运行。|
|键盘路径|实际Enter/Space/Tab验收指南搜索空态/恢复、比较添加/删除/清空、清单/重置、FAQ、偏好拒绝和finder选择，共16条状态记录。禁缓存复验Skip焦点为main，删除为剩余Remove按钮，清空为main，偏好关闭为原按钮，焦点环为3px。不是所有114URL的穷尽验收。|
|分析/联盟回归|键盘接受后原GA/Clarity ID仍初始化；阻止第三方请求与商家导航，仅观察到Dreame ASIN `B0DM5J52GC`、`product_summary`的affiliate_click；撤回后无可选脚本。|
|合成触控|CDP touchStart/move/end使页面实际滚动435px，390 CSS px无横溢。关闭前轮“合成滚动未得到证据”的局部缺口，不替代真机。|
|生产HTTP|首页与代表文章200，www及HTTP均301到HTTPS非www；robots允许抓取且指向站点sitemap，sitemap200；随机不存在路径404且HTML noindex。直接`/404/`为200但noindex，不能把此展示页当缺失URL响应。|
|本地保护|构建和回归通过：116HTML、114canonical/sitemap、50文章、47联盟页面、7,557站内引用无错误；本次changed源码detector为`[]`。|

原始记录：[键盘](.design-review/phase2/keyboard-next.json)、[同意与触控](.design-review/phase2/input-next.json)、[overlay日志](.design-review/phase2/overlay-next.json)、[HTTP](.design-review/phase2/http-next.json)。脚本保留相邻目录，浏览器task ID仅代表实际会话，重跑需换成新任务。

## 证据与限制

首屏工具图和三张overlay图已保存至[screenshots/after/verification](screenshots/after/verification/README.md)。图像采集发生在本轮焦点行为修复之前，排版未改；不作为修复后焦点环截图。焦点截图的高级API及一次CDP替代均超时，故没有伪造截图；焦点验证依据实际键盘与computed记录。

原生浏览器200%缩放、NVDA/VoiceOver、真实iOS/Android及Safari、真实用户CWV仍开放。本次没有新增证据证明这些项目通过。浏览器space8、静态server8765及overlay server8401已关闭；未修改生产配置。

下一步是上述外部设备/读屏验收及用户审阅本地版本；生产发布仍需单独确认。
