# 两款型号续查与明确许可素材 — 2026-12-18

后续进展：用户另行授权对外发送后，Aiper 和 Garvee 申请均已通过 Gmail 实际发出。新增素材检索和发送证据摘要见 [BRAND-OUTREACH-AND-MEDIA.md](BRAND-OUTREACH-AND-MEDIA.md)。下文“未发送”为此前研究阶段的历史状态；不是当前发送状态。

本轮仅调研、素材归档与校验。全部 50 款保留；没有修改产品规格、网站渲染或生产部署。原有 144 条接受字段、48 款覆盖及两款隔离状态保持不变。

## 型号核验的新证据

### Aiper Scuba S1 2026 — B0HF51H3FS

直接读取的 [Aiper 美国商店页面](https://aiper.store/us/products/aiper-scuba-s1-cordless-robotic-pool-cleaner) 确实明确列出 2026 Upgrade，说明该名称有品牌来源。它同时描述 WavePath 2.0、双层过滤和应用程序清洁计划。但这不是该 Amazon ASIN 的准确型号对应证明。

同 ASIN 的 [第三方转售记录](https://www.u-buy.com.au/product/UB4SEVOFE-aiper-scuba-s1-2024-smart) 将商品名称写为 Scuba S1 2026，型号编号及制造商零件编号却都写为 X5 Pro 2026，构成实质对应冲突。其他导购页重复 ASIN 或标题，不能代替品牌型号确认。

本轮分别尝试读取 Amazon 的 `/dp/` 和 `/gp/product/` 公共页面，返回 404/错误页面。此访问结果不能证明全球下架，也不能据此推断停产或库存。不绕过访问限制。

**决定：** 保留目录入口，继续隔离该 ASIN 的候选规格。不能将品牌商店的 2026 资料直接套入有内部型号冲突的 Amazon 记录。需 Aiper 确认 ASIN、设备铭牌型号、年份/配置对应，并提供匹配手册；旧款时长、浅水条件和 X5 参数不能混用。

### GarveeLife countertop dishwasher — B0F83L872B

本轮成功读取 [准确 ASIN 的 Amazon 商品页](https://www.amazon.com/dp/B0F83L872B)。有价值的新发现是：可疑参数不只存在于转售镜像，准确 ASIN 的原商品页本身也相互矛盾。

页面参数表和主体项目描述给出两套不同外形尺寸，且表内还有不合理的噪声值。主体描述虽提及 5L 水箱、进水方式和 LED 操作，但没有足够可靠的厂商型号对应或匹配手册，不能据此宣告完整规格已通过。

第三方页面还把同一 UPC 及异常型号信息对应到另一个 ASIN B0F83GRJT5。因此 UPC 镜像记录也不能消除当前身份冲突。现有厂商候选 SKU `pho-15i7w1kj` 未被准确 ASIN 可靠关联；不借用 [Lowe's 存档中其他 Garvee 产品 ID 的手册](https://pdf.lowes.com/productdocuments/1e96eac2-e433-422b-a10b-c8dcfec48478/82694829.pdf)。该手册链接只是排除线索，本轮未将其内容用于规格。

**决定：** 保留型号和链接，不新增“已核验”卖点；继续隔离尺寸、噪声、电气、程序数量和包裹信息。需 Garvee 确认该 ASIN 对应的厂商 SKU/铭牌、准确手册，并解释商品页冲突。

## 找到并保存的明确许可高清素材

找到 Gandalf Distribution AB 发布的 **Dreame X50 Ultra Complete 欧洲地区新闻素材**。素材详情页有明确媒体许可，允许博客等媒体为报道、说明或评论相应发布内容而下载、使用、分享；要求完整且不修改，并按惯例标明创作者。不是无条件广告许可，不是 CC0，也不表示品牌背书本站。

| 原文件 | 实际尺寸 | 字节数 | 素材详情及许可 | 本地用途 |
|---|---|---:|---|---|
| proleap-system-original.jpg | 6000×4000 | 10,008,992 | [ProLeap 图片许可](https://www.mynewsdesk.com/se/gandalf-distribution-ab/images/proleap-system-6cm-punkt-jpg-3189453) | 可用于对该 X50 Ultra Complete 发布信息的说明/评论；保留完整厂商渲染图 |
| release-original.jpg | 2667×1500 | 666,295 | [新闻主图许可](https://www.mynewsdesk.com/se/gandalf-distribution-ab/images/mdn-dreame-x50-se-punkt-jpg-3189450) | 可用于该欧洲发布信息报道；有瑞典语标识，不删除、不裁去 |

两张均从详情页实际提供的原图下载链接取得，并检查 JPEG 可解码、尺寸及 SHA-256。图像完整查看后确认：第一张是厂商提供的越障场景渲染素材，不能叫本站实拍或独立性能验证；第二张为白色机身/基站的新闻视觉，带有原有瑞典语标识。原字节未修改，没有裁切、抠图、重编码、清除标识或增加产品部件。

原图及使用条件保存在 `research/media-cleared/`。该目录不进入 `public/`，两张图片没有自动成为美国 ASIN 的主图或比较卡图片。欧洲 Complete 版本、颜色、配件和美国卖家配置仍需区分。没有将其他 49 款的图片标为已获许可。

原始 JPG 仅保留在本机并从 Git 跟踪中排除，避免将限定媒体用途许可扩展成公开代码仓库的无条件素材分发。许可清单、来源、尺寸及哈希可随研究记录保存；后续在符合上下文和署名条件的页面使用前，仍需校对具体放置方式。

署名建议：Dreame / Gandalf Distribution AB, via Mynewsdesk（链接至素材详情页）。原页面没有单列摄影师姓名；如果后续取得新的作者信息，应相应补充，不虚构作者。引用对应的 [2025 年 X50 Ultra Complete 发布说明](https://www.mynewsdesk.com/se/gandalf-distribution-ab/pressreleases/dreame-x50-ultra-complete-hanterar-hoega-troesklar-och-laaga-moebler-helt-automatiskt-3369148)。

## 未取得通用产品图许可的渠道

- [Aiper 官方联盟 FAQ](https://aiper.store/us/affiliate-program/) 区分向获准联盟成员分发的数据源内容和逐案允许的官网图片。当前没有取得本站适用的具体数据源素材许可或逐案授权，不能把公开图片当作联盟许可。
- [Garvee 联盟页](https://www.garvee.com/pages/affiliate) 提供 UpPromote、AWIN、Impact、CJ 创意素材渠道，但公开页不证明本站已获准，也没有给出当前两款图片的转载授权。[通用条款](https://www.garvee.com/policies/terms-of-service) 不能作为转载许可，用户提交内容授予 Garvee 的权利也不能反过来理解成 Garvee 授权本站。
- Roborock 新闻资料库的旧媒体入口在本轮读取时返回 404，搜索缓存仍有入口文字。未把缓存文字当许可证明。
- 亦查找了开放许可及其他品牌新闻资料；未将不相关型号、限非商业作品、付费图库预览或其他地区素材当成当前两款产品图。

**当前两款的高清授权图仍缺失。** 已整理可直接发给品牌的事实与素材核验草稿：[BRAND-VERIFICATION-REQUESTS.md](BRAND-VERIFICATION-REQUESTS.md)。草稿未发送，也未注册新联盟账号、接受新协议或购买许可。

## 校验和发布状态

本轮没有改动网站输入数据或渲染代码；新增研究记录与许可素材不改变上一轮网站产物。重新运行已有测试、原站回归及当前全站静态 QA；对既有浏览器证据验证产物和输入哈希，未把旧浏览器记录称为本轮重新渲染。仍有两款资料缺口，发布门禁继续阻断。见当前 [FINAL-SITE-QA.md](FINAL-SITE-QA.md)。

没有推送 GitHub，没有部署 Cloudflare，没有对外发送消息。

访问限制：Ubuy 两个冲突记录的细节来自本轮可见的搜索索引/网页提取结果；追加的直接抓取只返回很短的商品标题摘要，没有相关型号参数表，HTTP 200 不能算完整页面验证。记录只用于提示对应冲突，不作为可发布参数依据。当前 SKU/ASIN 对应未因此获准。
