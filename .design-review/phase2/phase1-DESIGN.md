---
name: Tendwell — incumbent system
description: Phase 1 observed baseline; target direction is pending approval
colors:
  paper: "#f8f6ef"
  ink: "#223c36"
  green: "#193e38"
  muted: "#506158"
  line: "#d8dcd1"
  sand: "#e9e5d9"
  peach: "#efd6bc"
  white: "#fffefb"
  focus: "#995021"
typography:
  body:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "16px"
    lineHeight: 1.6
  reading:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "18px"
    lineHeight: 1.8
  heading:
    fontFamily: "Georgia, 'Times New Roman', serif"
    fontWeight: 400
    letterSpacing: "-0.03em"
rounded:
  button: "3px"
  card: "5px"
  callout: "12px"
components:
  button-primary:
    backgroundColor: "{colors.green}"
    textColor: "#ffffff"
    rounded: "{rounded.button}"
    padding: "16px 22px"
    height: "48px minimum"
---

# Design System: Tendwell

## Overview

**状态：现有规范记录，不是目标设计批准。** 2026-12-12，基线86ed249，来源为src/style.css最终cascade及真实浏览器截图。下文“现有”是可观察事实；“目标候选”是本次建议。当前没有替换视觉世界，没有执行全站polish。

现有视觉可描述为“安静的家居编辑页”（审查者命名，未获用户品牌确认）：暖纸底、深绿文字、Georgia标题、细线与淡色卡面。首页以圆顶产品舞台和大号斜体口号引导，内页以资料与文章支撑。优点是克制、跨页连贯；不足是相同插画、同权网格和微小标签，让内容差异不够醒目。

**Key Characteristics:**

- 现有：浅色基底、有限投影，产品白底图与大标题。
- 现有：文章 Read，目录/比较 Operate，首页含 Persuade；不能以营销页规则控制全站。
- 待确认：A“证据图谱”、B“家居实景”、C“维护手册”，详见DESIGN-REFERENCES.md。用户优先级已确定为SEO与阅读，方向尚未选定。

## Colors

现有颜色以frontmatter为准。最终muted为#506158，覆盖早期#64716a；部分产品分类仍硬编码#788371，这是已测对比问题，不能误记为muted token。paper用于页面，white用于产品卡，green用于主动作与品牌区域，line用于结构分隔，focus用于键盘焦点。

目标候选色板只在DESIGN-REFERENCES.md记录，**不进入当前规范token**。后续先按语义建立text-primary、text-secondary、surface、border、action、focus、evidence-status；未知/已核验必须同时有文字，不能只靠色彩。

## Typography

现有：Arial正文16px/1.6，文章18px/1.8，760px及以下文章17px/1.8；Georgia用于h1/h2和部分卡片标题。h1基础clamp(44px,5.5vw,78px)，首页另有68–101px规则，移动覆盖42–64px；文章手机标题34–46px。h2基础32–52px，文章27–38px。卡片辅助信息最低7–11px，列为需改造问题，不应继续复制。

目标候选（未批准）：文章正文18px/1.65–1.8、手机17–18px，60–70ch左右；导航/来源/必要商业说明14px左右，分类不低于12px；标题按真实长标题测试，不以人为换行锁死。字体替换须验证授权、字重、fallback与加载预算；禁止为三种方案加载三套字体到生产。

## Layout

现有容器max1320px、桌面calc(100% - 96px)，760px及以下calc(100% - 40px)。桌面产品4列、指南3列；768仍有指南3列和文章侧栏双栏。文章70ch上限；390文章已经单列且目录容器max-height240px。表格在局部横滚容器内，手机table min-width560px。断点700/760等多处累积，存在维护漂移。

目标候选：文章答案在标题/摘要/简要披露后先出现；800–900px附近由内容实测决定侧栏折叠，768必须正文单列。桌面允许目录rail但不挤压正文；手机先答案再折叠目录。指南按品类和任务分组；CSS列数以卡片真实最小可读宽度决定，不能照抄设备名称。表格手机按行变场景卡，或明确滚动提示并保留列标题与键盘访问。

## Elevation & Depth

现有主体近乎平面，淡底区分模块；早期hover抬升已被最终规则取消。consent仍有0 4px 24px #0003投影；比较浮条为固定覆盖层。

目标候选：层级来自内容结构和背景，不靠每卡投影。浮层只表达临时任务，不能覆盖正文与底部控件；比较页采用页内状态栏。当前没有授权引入玻璃、视差、WebGL或滚动动画。

## Shapes

现有按钮3px、产品卡5px、部分callout12px，hero顶部170px圆顶；pill锚点20px。不同历史补丁造成6/8/10/12/14px并存。

目标待方向确认后归为少量角色；不能在Phase1把所有圆角统一并发布。品牌形状必须服务“条件/证据/场景”的区别，而非给所有容器同一种装饰。

## Components

|组件|现有结构与状态|目标候选；待批准|
|---|---|---|
|导航|logo、4主链接，手机Menu、aria-expanded、Escape关闭|文章/品类优先层级；保留原URL、键盘和当前页状态|
|指南卡|插画、品类、h3、dek、Read the guide|任务分组、紧凑索引与重点文章两种密度；目录h2语义|
|产品卡|白底产品图、名称、历史预算、profile、compare pressed|新增有来源的适配摘要；保留预算日期与ASIN；禁止虚构评分|
|文章|居中标题、meta、目录、插画、决策表、短答案、情景、正文、来源|答案先行，来源摘要就近，原文不删；三个文章意图共享系统但可有不同正文顺序|
|比较|最多3款、本地存储、独立长卡、固定tray|按维度对齐；手机逐维度比较；通用check与型号差异分开|
|CTA|绿主按钮、细文本链接、compare toggle|阅读/来源/比较/商家明确分级；保留data-product-id/data-placement及sponsored关系|
|表单|原生select/input，48px高；reset、结果count和空态|保持原生与状态公告；筛选只作辅助，静态分组链接同样可抓取|
|checklist|3项原生checkbox、progress、reset；离页丢进度|是否按型号保存需另评范围和隐私；当前功能不可误宣称已保存|
|consent|固定左下550px上限；accept/reject；footer重开|手机不压住主内容和tray；两种选择同等可读；保持默认关闭追踪|

状态规范现有：hover下划线、focus-visible 3px、pressed文本/边框、过滤无结果、比较失败提示。未验证所有disabled/loading/error组合；不将不存在的状态写成已实现。目标状态矩阵见DESIGN-QA.md。

## Do's and Don'ts

### Do:

- **Do** 保留原有内容事实、来源、精确型号和商业关系。
- **Do** 用真实长标题、未知数据、无联盟链接等困难状态评审模板。
- **Do** 在目标方向批准后更新token与sidecar，再逐模板实施。

### Don't:

- **Don't** 把候选色板、字体与布局当成已确认的生产规范。
- **Don't** 把研究型导购包装为亲测实验室，或以假奖章填补信任。
- **Don't** 为视觉整齐删除限制、重复看似相似但含义不同的型号信息。
- **Don't** 用首页大hero和CTA节奏套用搜索文章。
