# R73 · 喵星图 3.0 功能核对表

核对日期为 2026-12-28。安装后能直接使用的能力以发布标签为准。开发分支、插件市场和规划各自标注状态。后续发布新版本时需要重新核对这四类资料。

## 版本与来源

| 范围 | 公开依据 | 官网说明 |
| --- | --- | --- |
| 3.0.0 beta · 12 月 12 日 | [测试版源码](https://github.com/QianQianLuLu1/MeowStarMap/tree/MeowStarMap-3.0.0-beta) | 图库重建、旧版数据迁移、四种视图、插件平台与 Windows 安装向导。保留在时间线中。 |
| 3.0.0 · 12 月 19 日 | [正式发布记录](https://github.com/QianQianLuLu1/MeowStarMap/releases/tag/MeowStarMap-3.0.0) · [内置解码器清单](https://github.com/QianQianLuLu1/MeowStarMap/blob/MeowStarMap-3.0.0/meow-star-map/plugins/nikki-decoder-plugin/manifest.json) · [宿主限制](https://github.com/QianQianLuLu1/MeowStarMap/blob/MeowStarMap-3.0.0/meow-star-map/src/shared/contracts/domains/plugins.ts) | 正式版内置 1.1.0。照片参数卡、搭配码、家园码、配饰解析和 v1 归档可用。ZIP 与单文件各限 20 MB，解压总量限 100 MB。 |
| 市场插件 · 12 月 28 日 | [插件市场](https://plugin.qianqianlulu.cn/) · [公开目录](https://plugin.qianqianlulu.cn/api/plugins) | 13 项含已内置的离线解码器。客户端、市场插件和仓库工程分别版本化。大喵相机助手提供局域网同步，仓库的 NikkiSync 只读参考插件需自行构建。 |
| 3.0.1 开发中 | [开发代码快照](https://github.com/QianQianLuLu1/MeowStarMap/tree/b5aacc4f280c2716db4bbcfcc6c481edc90083ea) · [解码器说明](https://github.com/QianQianLuLu1/MeowStarMap/blob/b5aacc4f280c2716db4bbcfcc6c481edc90083ea/meow-star-map/plugins/nikki-decoder-plugin/README.md) | 1.2.0 扩展普通、打卡、拼图与 DIY 照片解析，新增独立相机码、二维码、分享历史、ParamBox、默认脱敏的 v2 归档。三项容量限制均提高至 200 MB，启动时检查更新，并改进柔和玻璃。尚无正式安装包。 |
| 规划中 | [项目说明](https://github.com/QianQianLuLu1/MeowStarMap/blob/b5aacc4f280c2716db4bbcfcc6c481edc90083ea/README.md) · [开发文档](https://github.com/QianQianLuLu1/MeowStarMap/blob/b5aacc4f280c2716db4bbcfcc6c481edc90083ea/docs/DEVELOPMENT.md) | 共鸣录、通用修图、视频调速、独立局域网传输和整库备份仍在规划中。市场已提供相册查重、跨网分享和视频模板合成。 |

下载默认指向 [AtomGit 发布页](https://atomgit.com/gcw_UrA9sdDn/MeowStarMap/releases)。核对时正式附件 `MeowStarMap-Installer-3.0.0.exe` 的发布记录为 186,496,017 字节。旧官网直链指向大小不一致的文件，已从所有下载入口和搜索摘要中撤下。迅雷、百度及移动云盘保留为备用入口。发布记录的文件大小仅供排查，不能替代安装包签名验证。

## 在官网复核

| 入口 | 操作和预期 |
| --- | --- |
| `#/` | 放大画廊截图，按 Esc 关闭并返回原按钮。点击主按钮打开 AtomGit，展开旁边的菜单查看备用网盘及提取码。 |
| `#/features@import` | 切换自动发现、自选目录和 2.x 迁移，检查国服与国际服、增量扫描、目录缺失和备份合并说明。 |
| `#/features@gallery` | 在瀑布流、网格、列表、时间线中切换，收藏、筛选和多选同一批照片。展开说明查看排序、账号、套装、评分、详情、幻灯片和视频。 |
| `#/features@manage` | 对照树形分类、文件操作、主动删除与移除来源。检查模板导出、操作历史、图库回收站和系统回收站的区别。 |
| `#/features@decoder` | 在游戏原图和普通截图之间切换，确认只有原图显示示例字段。打开客户端详情截图，展开说明查看 1.1.0 与 1.2.0 的差异。 |
| `#/features@plugins` | 遍历五类市场条目。试选地图位置、查重保留项和拼图样式。展开安装与授权，核对 13 项权限和宿主限额链接。 |
| `#/features@look` | 对同一张图切换日夜、真实、自然、柔和，确认不影响官网主题。展开说明查看字号、侧栏、点触光感和四档动效。 |
| `#/features@setup` · `@versions` | 放大安装向导，查看更新、诊断、时间线及插件容量对照。正式版仅手动检查更新。 |
| `#/@local` · `#/privacy` | 切换本机存储、联网授权、统计与诊断。确认说明失败路径可能包含用户名，并给出关闭上报的环境变量。 |
| `#/faq` · `#/dev/d-host/doc012` | 检查问答依据、主机权限与调用限额。市场目录和开发文档均能从产品介绍进入。 |

## 维护与验证

- [产品资料和 FAQ](../../content/faq.json)统一维护正式版、下载地址、市场日期、插件 ID、版本、分组和内置关系。市场变动时同时更新单文件中的 `tourCatalog`、`tourOutput`、各语言文案、FAQ 和 [开发文档](../../content/dev-docs.json)。HTML 的 `SoftwareApplication` 只描述当前正式版。
- `#tour-assets` 包含 3.0 更新资料中的应用图标、画廊、参数详情、安装向导和 4 张演示样图，共 8 张主图与 9 张缩小版本。发布前检查界面中的账号、路径和个人信息，去除图像元数据。示例使用固定数据，网页无需读取访客的文件。历史教程仍独立保存。
- 运行 [构建与回归命令](../../README.md#构建与回归工具链)。`tests/ai_faq_check.mjs` 检查数据和部署产物。用 `tests/persistent_nav_check.mjs --target site --tour-only` 验证交互，再把目标改为 `single`。完整回归另覆盖六语、常驻导航、外观菜单、Mermaid 及抓取配置。
