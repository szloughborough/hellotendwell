# A 方向技术补验 — 2026-12-14

本轮使用 Windows Chromium 158、Ego 独立 space 2、localhost:8765，未部署。

## 实际修复

- 手机导航在链接有焦点时按 Escape，原实现隐藏导航却没有把焦点移回可见控制。现将焦点恢复至 Menu；Enter→Tab→Escape 实际键盘复验，3px蓝色焦点环可见。
- 指南及产品独立标题链接由约32–33px单行目标扩大至至少44px。正文内联链接保留阅读流；44px是舒适目标，不将内联链接例外误判为 AA 违规。
- 提取 `pending-surface`、`control-line`、`control-line-inverse`，替换重复硬编码颜色。输入框边界原 `#869ba7` 对白2.89:1，调深为 `#7a8f9b`，对白3.37:1、对subtle3.10:1；保持 A 方向。反色边界仅用于navy背景，不用对白比较。

## 测量结果

`verification-measure.json`：首页、指南、产品目录、宠物毛发文章、Dreame X50 产品、空比较，共6模板×1440/390/320共18态。对直接文本节点计算实际字体大小/字重、前景颜色与祖先背景 alpha 合成，普通字4.5:1/大字3:1：所测文本未发现不达标；无整页横向溢出，无未关联标签的input/select。透明度/背景图片复杂情况独立记录，不以此替代全部状态和像素级审查。未认证 WCAG。

文章决策表具有列 `scope=col` 与行 `scope=row`；产品规格表行头 `scope=row`。比较页当前为空态，所测语义不代表选中比较的读屏验证。

`verification-final.json`：导航键盘通过；5模板 CSS `zoom:2` 无整页溢出。浏览器 Ctrl++ 尝试未改变 innerWidth/DPR，故不标称原生浏览器200%缩放通过。CSS zoom 是补充重排证据。320 CSS px 已独立测量。

合成 touch tap 成功打开 Menu；CDP 合成滚动后 scrollY 仍为0，工具未提供有效滚动证据，故滚动触控保持未验，不能据此判断网站滚动坏了。未实际使用 iOS/Android 真机、NVDA/VoiceOver；没有声称读屏完成。

## 截图与时效

`screenshots/after/verification/` 保存指南和产品目录1440/768/390六张当前视口截图。已实际查看指南390与产品1440，构图保持 A。旧45张完整截图是前轮组件改造证据；本轮标题链接44px会改变局部行高，旧图不等于当前源码精确视觉快照。`verification-input.json` 是首次实验原始记录，包含缓存旧脚本、无效Ctrl++和无效scroll，不作为通过结果；以禁缓存 `verification-final.json` 为最终交互依据。

## 边界

本轮不是完整屏幕阅读器/全部键盘任务链验收。既有21项交互测试仍见 interactions.json，本报告只补上述路径。非文本边界、disabled/hover全状态与实际触控滚动仍需专项设备验收；无生产网络、CWV证明。
