# 剩余型号与素材复核 — 2026-12-18

范围：仅本地 `dist-research-preview/`，全部 50 个型号保留。没有推送或部署。原始产品、文章、路由、发布配置和图片文件保留。

## 五款型号的逐项结论

| 目录 ASIN | 型号与决定 | 可用于本地的字段 | 继续隔离 |
|---|---|---|---|
| B0CX518TCS | Midea MLC27N3AWW；型号级对应通过 | 2.7 cu. ft.（IEC 3.1）洗涤容量、单机洗烘、小量轻污 Quick Wash | 蒸汽描述冲突；单独烘干载荷、当前卖家配置和库存未知 |
| B0BJ6ZCHWX | Midea MLE25H7BWW；型号级对应通过，不是 MLHE27H7BWW | 无外排风管热泵设计、湿度感应、匹配洗衣机及合适支架下的叠放 | 官方页容量、尺寸等数值相互冲突；不确认当前包裹含支架 |
| B08JWZZ7QG | hOmeLabs HME030286N；型号级对应通过 | 标称 18 英寸嵌入式、剩余时间显示、最长 24 小时且按小时递增的预约 | 第三方存档手册不是当前品牌支持承诺；安装尺寸须以准确手册与现场核对 |
| B0HF51H3FS | Aiper Scuba S1 2026：仍待确认 | 无新增规格 | 基础款 S1 资料未确认 2026 代；X5 推荐区域的履带描述不能借用 |
| B0F83L872B | GarveeLife：仍待确认 | 无新增规格 | 厂商候选 SKU 未与此 ASIN 建立可靠对应；第三方页的 SBV6ZCX49E/随机型号疑似污染，不采用 |

本轮实际重新检索五个 ASIN，并读取 Midea 官方 PDF、烘干机官方页面及 hOmeLabs 手册存档。身份判断采用跨来源对应，而非仅凭标题容量或外观。三款的 9 条字段在委托核验权限下接受为本地资料；这不等于确认当前 Amazon 卖家包裹。现有本地事实库共 **144 条、48 款覆盖；2 款的 6 条候选仍隔离**。

证据及审核记录：[model-identity-review.json](../research/model-identity-review.json)、[字段决定](../research/field-review-decisions.tsv)、[逐字段台账](../research/field-review-ledger.json)。检索条目、来源 URL、检索文件 SHA 和判断理由保存在身份记录；完整抓取保留本地 `research/raw/`，不把包含第三方页面内容的完整抓取发布到网站。

主要来源：

- [Midea MLC27N3AWW 官方页面](https://www.midea.com/us/laundry/Washer-Dryer-Combo/combo-washer-dryer-2-7-cu-ft.mlc27n3aww)、[官方使用手册](https://www.midea.com/content/dam/midea-aem/us/laundry/all-in-one/mlc27n3aww/User-manual-English.pdf)、[ASIN 对应的手册条目](https://manuals.plus/m/7065b4fed9ed249fe699f79bdfa2b02e61467481535c20b3a7f8875510f0c007)。
- [Midea MLE25H7BWW 官方页面](https://www.midea.com/us/laundry/dryers-electric/midea-4-4-cu-ft-front-load-dryer-stackable.mle25h7bww)、[索引到的同 ASIN 型号条目](https://www.amazon.de/-/en/Midea-MLE25H7BWW-Unvented-Stackable-Efficient/dp/B0BJ6ZCHWX)。德国站索引仅用于型号对应，不据此推断美国销售配置。
- [HME030286N 手册存档](https://www.manualslib.com/manual/2365753/Home-Hme030286n.html)、[包含 ASIN 的设备型号索引](https://device.report/homelabs/hme030286n)。后者本轮使用可见索引摘要交叉核对，没有绕过该站抓取限制。

## 图片处理

按 affiliate-site-builder 的 media-policy 执行：官方可公开访问并不代表拥有转载许可。现有 50 张图都没有归档原始来源 URL 和明确许可凭证。可用连接器及资料库没有找到能够提供本账号素材许可证明的 PartnerBoost 数据接口；没有冒充取得授权，也没有联系第三方索要许可。

- 逐一记录原文件 SHA、尺寸、来源及许可缺口。源文件全部保留，未放大、伪造或替换成 AI 产品外观。
- Aiper Scuba V3 `B0GY8DDHTN` 的 60×40 文件实际为 “No image available” 占位图，标为拒用。
- GarveeLife `B0F83L872B`、hOmeLabs `B08JWZZ7QG` 都只有 60×60 小图，标为低清拒用。
- 三对跨型号共用文件继续保留待核，不把哈希相同视为图片型号正确。
- 全部未获许可图片在本地预览中停止渲染，且不复制进最终预览文件集；原始素材仍在 `public/products/`。卡片、分类、详情及动态比较使用文字缺图状态。
- 详情布局改为先读摘要与事实，再显示缺图说明；取消无效大图入口及“一张图片可用”的误导描述。
- 本地预览去掉对应的 `og:image`、`twitter:image` 与 JSON-LD `image` 字段。其他 SEO Metadata、Canonical、实体结构和链接继续保护。原站 `dist/` 的头部不因本地隔离而重写。

记录：[media-manifest.json](../data/media-manifest.json)。许可门槛要求来源、许可依据、许可证明、型号核对及素材质量同时通过；当前没有任何一张被自批为可用。

要恢复真机图片，需要逐图取得适用本网站的品牌/联盟素材许可证明及对应高分辨率原图。需要多个实拍视角时也必须分别有依据，不能复制同一张图充数。此项是未解决的素材供给缺口；停止展示只解决当前预览的不当使用和低清放大。

## 验收

当前全站结果见 [FINAL-SITE-QA.md](FINAL-SITE-QA.md)。本轮截图以 `screenshots/after/model-media-` 开头，原有 `final-` 截图作为上一轮证据保留，未覆盖。原始受保护的四个数据文件和联盟链接继续通过回归检查。
