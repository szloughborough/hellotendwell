# Evidence Atlas — 改造后截图

**2026-12-14时效说明**：下列45张全页图是前轮快照。本次标题触达区、控件边线及导航焦点已修改；最新代表视口、源码指纹和限制见[verification](verification/README.md)，不将旧图冒称当前逐像素基准。

2026-12-12。本地分支redesign/evidence-atlas，未部署。1440/768/390×900，DPR1，Windows滚动条占15px；PNG内容宽1425/753/375。共45张全页图，components另存28张过程/状态图。

|页面/状态|1440|768|390|
|---|---|---|---|
|home|[1425×4091](home-1440.png)|[753×5434](home-768.png)|[375×6992](home-390.png)|
|guides|[1425×6983](guides-1440.png)|[753×11301](guides-768.png)|[375×14567](guides-390.png)|
|products|[1425×5818](products-1440.png)|[753×7305](products-768.png)|[375×10071](products-390.png)|
|category|[1425×6664](category-1440.png)|[753×9046](category-768.png)|[375×12783](category-390.png)|
|article-best|[1425×8783](article-best-1440.png)|[753×9247](article-best-768.png)|[375×12713](article-best-390.png)|
|article-versus|[1425×7889](article-versus-1440.png)|[753×8268](article-versus-768.png)|[375×11366](article-versus-390.png)|
|article-how|[1425×4257](article-how-1440.png)|[753×4674](article-how-768.png)|[375×6135](article-how-390.png)|
|product|[1425×6651](product-1440.png)|[753×7967](product-768.png)|[375×10250](product-390.png)|
|method|[1425×2114](method-1440.png)|[753×2114](method-768.png)|[375×3017](method-390.png)|
|privacy|[1425×1614](privacy-1440.png)|[753×1614](privacy-768.png)|[375×2127](privacy-390.png)|
|disclosure|[1425×1426](disclosure-1440.png)|[753×1426](disclosure-768.png)|[375×1947](disclosure-390.png)|
|404|[1425×961](404-1440.png)|[753×961](404-768.png)|[375×1210](404-390.png)|
|compare-empty|[1425×1216](compare-empty-1440.png)|[753×1216](compare-empty-768.png)|[375×1559](compare-empty-390.png)|
|compare-selected|[1425×2318](compare-selected-1440.png)|[753×2580](compare-selected-768.png)|[375×4051](compare-selected-390.png)|
|compare-three|[1425×2482](compare-three-1440.png)|[753×2897](compare-three-768.png)|[375×5000](compare-three-390.png)|

[改造前截图索引](../before/README.md) · [最终DOM指标](metrics.json) · [桌面概览](contact-1440.jpg) · [平板概览](contact-768.jpg) · [手机概览](contact-390.jpg)

全页长截图按6000px分段无损拼接；默认折叠的情景/插图/其他产品类别不展开，表示默认实际状态。所有原始正文、产品和链接仍在静态HTML，筛选会自动展开命中产品类别。

compare-selected为两款，与before可比；compare-three额外验证三款上限。components为实施过程，可能包含后续已经修复的问题；正式评审以本目录最终图为准。

限制：Chromium桌面引擎模拟视口，不是真触屏，不代表读屏/CWV认证。截图为了完整加载临时设置图片eager，不代表生产请求策略。
