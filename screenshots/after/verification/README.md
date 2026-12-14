# 2026-12-14 补验截图

后续补验增加`first-viewport-{mobile,desktop}.png`（规定工具生成的全页采集）及`overlay-{guides,article,product}-*.png`。它们在后续焦点行为修复前采集，排版相同；不是修复后焦点环证据。最新验收及截图失败限制见[NEXT-VALIDATION.md](../../../NEXT-VALIDATION.md)。

- `guides-{1440,768,390}.png`、`products-{1440,768,390}.png`：标题触达区44px、控件边线调深后的最新视口截图，非完整长页。
- `finish-home-mobile.png`、`finish-article-mobile.png`、`finish-product-desktop.png`：独立finish评审的首屏截图，采集于最后一次控件边线调深之前；用于构图判断，不作为最终颜色基准。
- `source-fingerprint.json`：本次收尾源码和最新六张截图的SHA256，供后续识别过时证据。

旧after根目录45张完整页面截图仍展示前轮全模板改造。其后标题触达区和边线有调整，不能把旧图当本次源码逐像素基准。过程目录components单独保留历史标签。

所有图使用Windows Chromium视口模拟；真实输入方式、缩放及限制见 [verification-followup.md](../../../.design-review/phase2/verification-followup.md)。
