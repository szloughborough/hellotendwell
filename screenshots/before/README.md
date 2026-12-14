# Before screenshots — 2026-12-12

基线提交86ed249；真实Ego Lite Chromium，localhost:8765。视口1440/768/390 × 900，DPR1；Windows垂直滚动条15px，因此PNG内容宽1425/753/375。所有均为完整页面，不是首屏。

初始截图包装器无法处理手机长页，改CDP按6000px高度采段并原位无损拼接，不改变网页源码。原始截图与DOM/资源指标分开，截图采集时为完整加载临时将图片设eager，不是生产加载性能测量。

比较空态先于真实选择采集；selected为两款通过按钮选择的真实状态。第三款点击被tray阻挡，未把失败伪造为三款成功。consent桌面图为初访状态，其他截图在拒绝可选分析后采集。

|模板/状态|1440|768|390|
|---|---|---|---|
|home|[1425×4694](home-1440.png)|[753×5252](home-768.png)|[375×6751](home-390.png)|
|guides|[1425×10055](guides-1440.png)|[753×10220](guides-768.png)|[375×24407](guides-390.png)|
|products|[1425×7878](products-1440.png)|[753×9953](products-768.png)|[375×13045](products-390.png)|
|category|[1425×6039](category-1440.png)|[753×7031](category-768.png)|[375×11347](category-390.png)|
|article-best|[1425×9753](article-best-1440.png)|[753×11220](article-best-768.png)|[375×13670](article-best-390.png)|
|article-versus|[1425×8915](article-versus-1440.png)|[753×10224](article-versus-768.png)|[375×12367](article-versus-390.png)|
|article-how|[1425×5215](article-how-1440.png)|[753×5643](article-how-768.png)|[375×7442](article-how-390.png)|
|product|[1425×6275](product-1440.png)|[753×7369](product-768.png)|[375×9320](product-390.png)|
|compare-empty|[1425×1148](compare-empty-1440.png)|[753×1138](compare-empty-768.png)|[375×1288](compare-empty-390.png)|
|compare-selected|[1425×2054](compare-selected-1440.png)|[753×2349](compare-selected-768.png)|[375×2945](compare-selected-390.png)|
|method|[1425×1964](method-1440.png)|[753×1953](method-768.png)|[375×2764](method-390.png)|
|privacy|[1425×1494](privacy-1440.png)|[753×1484](privacy-768.png)|[375×1884](privacy-390.png)|
|disclosure|[1425×1343](disclosure-1440.png)|[753×1332](disclosure-768.png)|[375×1750](disclosure-390.png)|
|404|[1425×925](404-1440.png)|[753×915](404-768.png)|[375×1044](404-390.png)|

[初访consent完整桌面图](home-consent-1440.png)。共43张。

[布局与资源指标](metrics.json)，比较状态指标为selected；性能仅localhost热缓存。

截图用于模板结构与阅读节奏审查；不代表逐URL、真触屏、读屏或跨浏览器全量验收。

收尾：本任务浏览器space18、8765静态服务器和8400 Impeccable overlay服务器均已关闭。原始分段tiles已清理；43张完整PNG、manifest与采集脚本保留供复核。
