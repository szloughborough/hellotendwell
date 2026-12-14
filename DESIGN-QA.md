# Tendwell — Current Design QA

2026-12-14。已批准 A / Evidence Atlas；第一目标是 SEO 流量与文章阅读。此文件记录当前验收状态，旧清单保存在 [.design-review/phase2/qa-before-followup.md](.design-review/phase2/qa-before-followup.md)。未部署。

|检查|当前状态与证据|
|---|---|
|设计与业务|PRODUCT.md、DESIGN.md 记录已批准方向；不新增亲测、实时价格或评分主张|
|全模板视觉|前轮15模板/状态×3视口共45全页图；组件过程图独立标为历史，不能当最终验收图|
|实际交互|前轮21项通过，含比较上限/持久化/失败重试、筛选、finder、清单重置、同意/撤回及阻止外跳的联盟事件；见 interactions.json|
|SEO与商业保护|regression_check.py 动态统计，逐页比对116路径、metadata、JSON-LD、联盟属性和正文来源；新增站内资源/跨页片段、sitemap与canonical对应、404 noindex|
|本地性能|5模板、禁缓存、150ms RTT、1.6Mbps下载、4倍CPU；[实测与限制](.design-review/phase2/performance-followup.md)，不当作线上CWV|
|技能版本|选定插件4.13.8；另有本机4.12.0，见 [.impeccable/README.md](.impeccable/README.md)；未安装自动hooks|
|独立评估|A与B前轮报告均存在；B为15/20有界评估，不是完整AA或性能认证；495检测建议需按上下文裁定|

本次补验、代码修正和契约状态以 [QA-FOLLOWUP.md](QA-FOLLOWUP.md) 为当前收尾记录；它补充前轮报告，不追溯伪造前轮未执行的门槛。

继续验收后的最新状态见 [NEXT-VALIDATION.md](NEXT-VALIDATION.md)：首屏工具、多模板overlay、合成滚动和生产HTTP已补齐；另修复正文、比较与分析偏好的键盘焦点路径。真机、读屏及原生200%缩放仍未通过验收。

仍需外部环境完成：NVDA/VoiceOver完整阅读路径、iOS Safari及Android Chrome真机、生产Cloudflare路由/404响应头、真实用户CWV/INP。合成触控和缩放模拟不能替代真机。规定工具若失败，必须保留失败记录，不把替代工具写成同一门槛通过。

发布前必须确认：最新本地构建及保护回归通过，实际P0/P1已关闭，变更可回滚，并取得用户明确部署授权。用户没有批准新增检查清单持久化，本次维持离页重置。
