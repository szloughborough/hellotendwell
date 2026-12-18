# 品牌申请已发送与其他型号素材续查

2026-12-18。没有推送或部署，没有修改网站渲染、受保护原始数据或联盟链接，全部 50 个型号保留。

## 已实际发送

| 品牌 | 收件人 | 主题 | 核验结果 |
|---|---|---|---|
| Aiper | service@aiper.com | Confirm Scuba S1 2026 ASIN identity and editorial image permission for hellotendwell.com | Gmail 显示发送成功，准确主题和收件人出现在“已发送”，随后打开会话核对 |
| Garvee | branding@garvee.com；抄送 support@garvee.com | Confirm dishwasher ASIN B0F83L872B specifications and licensed product images | Gmail 显示发送成功，“已发送”记录包含媒体邮箱与客服，随后打开会话核对 |

收件地址分别来自 [Aiper 官方 FAQ](https://aiper.com/us/faq/) 和 [Garvee 官方联系页](https://www.garvee.com/pages/contact)。Aiper 邮件请求转交型号文件及媒体/联盟素材权限负责人；Garvee 使用官方列出的媒体合作邮箱并抄送客服。

使用的是浏览器中已有的 Gmail 登录会话，没有新增邮箱权限或代建邮箱。最初只检查连接器及打开的页面，误以为需要另行连接；随后直接打开 Gmail 发现现有会话可用，已按用户授权发送，无需再次确认正文。

发送范围是两款准确 ASIN 对应、官方手册、型号冲突解释、原图及使用许可。没有签署协议、购买图片、接受费用、承诺品牌背书或宣称亲测。发送正文来自已准备草稿，仅增加转交负责人请求及 Tendwell 网站署名。

**发送成功不是已送达/已阅读，更不是已获许可。** 当前未核验品牌回复，两款规格继续隔离。公开发送状态在 [queue.json](../research/outreach/queue.json)；私人发件地址及 Gmail 会话链接仅保存在本机被 Git 忽略的回执文件。不得自动重发；本地 .eml 保留为正文模板，不是新待发任务。

## 新增可用范围明确的素材

新增一份 Dreame 基站类型完整合成图，实际 **1920×1080、878,829 字节**。已检查原图可解码、尺寸、SHA-256 及完整画面。素材是三种机器人/基站构成的合成画面，原有 Dreame 标识保留，没有裁切、抠图或重新编码。

[素材详情及媒体许可](https://www.mynewsdesk.com/se/gandalf-distribution-ab/images/dreame-standalone-autoddock-punkt-jpg-3136724) 明确允许媒体及博客在报道、说明或评论发布方信息时使用完整、未修改的内容，并按惯例署名。可用于讨论其 [基站类型说明文章](https://www.mynewsdesk.com/se/gandalf-distribution-ab/news/hitta-den-perfekta-robotdammsugaren-foer-ditt-hushaall-490372?site=se)，不是无条件商业广告授权。

原文提到 X40 Ultra 和其他设备，但图内没有逐台型号标记。因此本轮没有把其中一格认定为 X40，也没有裁出来放入任何准确 ASIN 商品卡。**新增的是上下文素材，不是新增一款已核准商品主图。**

结合上一轮，现有本地限定用途媒体库共三份原图：X50 欧洲发布主图、X50 越障渲染图和本轮基站类型合成图。均保留本地、从 Git 二进制分发中排除、未接入网站。许可清单见 [media-manifest.json](../research/media-cleared/media-manifest.json)。

## 其他型号的准确素材入口

| 型号 | 找到的来源 | 许可门槛 | 当前决定 |
|---|---|---|---|
| Beatbot AquaSense 2，B0DPMDQ2RD | [准确命名的新闻素材包 169691](https://competition.adesignaward.com/press-kit.php?KIT=169691) | 版权所有者为 Beijing Fromd Design Consulting Co.,Ltd；明确授权已认证媒体在报道获奖作品时使用 | 没有本站媒体认证凭证，未下载高清原图、未采用 |
| Beatbot Sora 30，B0GS65PVHY | [准确命名的新闻素材包 179740](https://competition.adesignaward.com/press-kit.php?KIT=179740) | 同样限制于已认证媒体及相关报道，不能仅因页面有预览便取得使用权 | 仅保存许可与型号线索，未采用 |
| Dreame X40 Ultra | 分销商基站说明及关联媒体图 | 许可存在，但三格画面没有逐台型号对应 | 只能作为上下文图，不能替代准确商品照 |
| Dreame D20 Pro Plus | 分销商 D20 系列公告 | 公告描述 D20、D20 Plus、D20 Ultra，未确认 Pro Plus 变体 | 排除代际/变体借用 |

同时检索了 Dreame L50、H15 Pro、H14 Pro、Roborock Saros/Qrevo、ECOVACS X8/X9 等资料。产品页、新闻图片、独立测评照片的公开访问或署名本身，不构成转载授权，本轮没有新批准它们的准确型号主图。没有把整个 50 款素材清单描述为已完成许可核准。

素材入口、排除理由及许可限制见 [search-ledger.json](../research/media-cleared/search-ledger.json)。A' Design 的 [媒体入口说明](https://competition.adesignaward.com/press.html) 要求先申请媒体认证；当前没有替用户注册新身份、提交认证或接受相关条款，也没有绕过访问条件。

## 验证及下一依赖

本轮仅更新研究/发送记录及本地媒体库，网站产物和输入哈希仍与上一轮完整 QA 证据一致，不重复声称做过新的 348 状态浏览器检查。新增原图的哈希与尺寸已实查；邮件正文、准确收件人和两条成功发送记录已实查。

下一步依赖真实回复：核验 Aiper/Garvee 的型号与授权内容；获准素材必须检查准确型号、清晰度、使用场景、署名、托管/缓存、裁剪/修改及到期/撤销规则。Beatbot 的认证条件未满足前不采用其高清素材。无新参数、评分、库存或授权信息被编造。部署仍未授权。
