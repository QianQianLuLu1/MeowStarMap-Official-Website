# R72 上游仓库最新状态同步（3.0.0 正式版 + 3.0.1 开发线）实施计划

- 日期：2026-12-28
- 范围：`C:/项目/官网`（`QianQianLuLu1/MeowStarMap-Official-Website`）
- 事实来源（唯一口径）：`https://github.com/QianQianLuLu1/MeowStarMap` 默认分支 HEAD `b5aacc4`（2026-12-27）、最新 Release `MeowStarMap-3.0.0`（2026-12-19）、仓库 `README.md` / `CHANGELOG.md` / `docs/*.md`、`meow-star-map/plugins/*/manifest.json` 与源码、插件市场 `https://plugin.qianqianlulu.cn/`（2026-12-27 最近更新）。
- 目标：把一级页面（首页、功能、共鸣录、隐私、下载与支持、开始使用）、二级页面与附属模块（导航/卡片/FAQ/页脚/关于/JSON-LD/llms.txt/faq.html/开发者文档）中所有“上游项目描述”对齐到上述最新状态。

## 1. 版本口径（重要）

| 来源 | 版本 | 说明 |
|---|---|---|
| GitHub 最新 Release | `MeowStarMap-3.0.0`（2026-12-19，正式版） | 官网唯一下载地址 `MeowStarMap-Installer-3.0.0.exe`，JSON-LD `softwareVersion` / `datePublished` 保持 3.0.0 / 2026-12-19 |
| 仓库默认分支 `meow-star-map/package.json`、`installer/package.json` | `3.0.1` | 尚未发布 3.0.1 Release 与安装包；不编造下载链接/发布说明 |
| 仓库 `CHANGELOG.md` | 仍写“当前版本 3.0.0 beta” | 上游自身滞后，不作为口径 |

处理原则：官网“当前版本 / 下载 / softwareVersion”仍为 3.0.0；在 FAQ、llms.txt、开发者文档中明确写明“默认分支已升至 3.0.1（尚未发布安装包）”，并列出 3.0.0 之后进入默认分支的能力变化（内置解码器 1.2.0、插件包上限 200MB、启动静默检查更新并提示、柔和材质修复）。不出现 `3.0.0-beta` 死链（`site.downloadUrl`、`llms.txt` 禁止）。

## 2. 核对差异清单（上游最新 → 本地待改）

| # | 主题 | 上游最新事实 | 本地过时表述 | 处理 |
|---|---|---|---|---|
| 1 | 定位 | README：`专为「无限暖暖」玩家打造的本地桌面相册管理器`；`Windows 桌面相册管理软件：自动扫描游戏截图与录屏，提供浏览、整理、检索与分享能力；照片与图库数据始终只保存在本机` | `桌面相册与媒体管理工具`、`相册工具`、`媒体管理工具` | 统一为“面向《无限暖暖》玩家的 Windows 桌面相册管理软件 / 本地桌面相册管理器”，去掉“媒体管理工具” |
| 2 | 分类层级 | `DEVELOPMENT.md` / `core-ui/CategoriesPage.tsx`：分类管理为树形父子（任意深度） | `三级分类` / `三级自定义分类` | 改为“树形分类 / 树形自定义分类” |
| 3 | 内置解码器 | `nikki.decoder` 1.2.0（默认分支）：离线解析照片、相机码、搭配与家园参数、二维码与分享历史，支持参数归档 v1/v2 与 ParamBox 备份；3.0.0 正式版内置 1.1.0 | `1.1.0` / 无 1.2.0 能力 | FAQ 事实/答案、JSON-LD、llms.txt、开发者文档补 1.2.0；新增 1 条 FAQ（分享码二维码 / 分享历史 / ParamBox） |
| 4 | 分包上限 | `plugins.ts`：`MAX_INSTALL_PACKAGE_BYTES = 200MB`、条目 ≤ 1000、入口源码 ≤ 10MB；3.0.0 为 20MB / 100MB | `zip ≤ 20MB、解压 ≤ 100MB` | FAQ `install-plugin-zip`、开发者文档 doc008 改为 200MB（注明 3.0.0 旧值） |
| 5 | 插件市场 | 市场 API/页面共 13 款：插件市场、自定义更新源、故障诊断、足迹地图、大喵相机工坊、时光绘卷、离线解码器、相册查重、C 盘清理、大喵相机助手、FlashGaze、跨网分享、暖立方；官方仓库 `plugins/` 8 个官方工程（含内置解码器与 NikkiSync 参考插件） | `8 款官方插件` 列表含 FlashGaze/暖立方/跨网分享且缺插件市场/更新源/诊断；`访问插件市场` 卡片写“图片解码按需安装” | 保留“8 款官方插件”统计（官方仓库工程口径），重写插件列表；市场写 13 款（截至 2026-12-27）；卡片/FAQ 改“离线解码器已内置” |
| 6 | 相册查重 | 市场已上架 `meow.album-dedupe` v1.1.1（单图全库查找、文件/完整像素/相似图片与视频比对、空文件/大文件筛选、离线、仅移入图库回收站） | `重复检测 · 规划中` | 功能页/卡片/FAQ/llms 改为“相册查重已上架插件市场”；宿主核心仍不内置 |
| 7 | 分享 | 市场已上架 `meowstarmap.share`（设备互传，跨网络分享，不经过服务器）；分享不进入宿主核心 | `分享 · 规划中（局域网分享与传输）` | 功能页/FAQ/llms 改为“插件提供，已上架跨网分享；局域网分享与备份仍规划为插件” |
| 8 | NikkiSync | 仓库参考插件 `nikkisync.companion` 1.0.0（hybrid，NikkiSync Protocol v1，只读局域网同步）；不在市场列表，不随客户端内置 | FAQ：`需要先在插件市场安装` | 改为“仓库参考插件，需自行构建 zip 并手动安装；不随客户端内置”；卡片保持“按需安装/默认关闭”的高层描述 |
| 9 | 时光绘卷 | `nikki.report` 1.0.5 界面：年度/月度人设与关键词、奇迹大陆年度小档案、月度趋势/排行、《奇迹周刊》年度封面 PNG | “出片量、活跃天数、场景与套装排行以及月度趋势等” | FAQ `annual-report`、llms.txt、doc021 按新版功能重写；依据链接改指向 manifest / 源码 |
| 10 | 上报口径 | README：客户端日活计数（随机设备标识，不含硬件指纹/路径/账号）+ 安装器安装/卸载/安装失败诊断（失败带安装目录、错误摘要、日志末行；默认 `%LOCALAPPDATA%\Programs\MeowStarMap` 可能含用户名，未脱敏）；`MSM_TELEMETRY_DISABLED=1` 关闭全部；**客户端没有设置开关** | `匿名启动事件…可在设置中关闭`、`匿名统计可关闭` | 去掉“匿名统计/设置中关闭”，改为环境变量关闭；隐私页文案同步 |
| 11 | 参考图片 | 上游 README/文档/代码均无“参考图片按需联网” | `部分参考图片按需联网`、`衣橱图片按需联网加载` | 删除该表述 |
| 12 | 启动静默更新 | `ade83d8`（2026-12-27）：启动静默调用 `update:check`，仅发现新版本时右下角浮出提示（发现新版本 vX / 当前 vY · 大小；稍后 / 下载并安装 / 忽略） | 未提及 | FAQ `latest-version-300`、llms、doc016 补充 |
| 13 | 视频 | 客户端 README：视频卡片用原生 video 首帧缩略图、详情读取时长 | `视频预览与调速，后续以插件提供` | 功能页 e2 改为“视频调速等处理能力后续以插件提供”；FAQ 说明视频浏览已支持 |
| 14 | 主题/外观 | DEVELOPMENT：两套内置主题支持跟随系统；三档玻璃材质默认自然 + 点触光感；交互动效四档；3.0.0 发布说明“13 个内置入口”；`36851cf` 减轻柔和材质暗沉/过度模糊 | 未提跟随系统与 13 个入口 | FAQ `ui-language-theme`、`latest-version-300`、llms 补充 |
| 15 | 2.x 生命周期 | README：2.x 维护结束、冻结 `legacy/`（只读），3.0 稳定后删除 | `当前 3.0 为主力版本`（未提删除计划） | FAQ `is-it-open-source`、`latest-version-300` 补充 |
| 16 | 文档/来源 | 新增 `docs/MATERIAL-MOTION-PLUGIN-GUIDE.md`；`HOST-CAPABILITIES.md` / `PLUGIN-DEVELOPMENT.md` 的 20MB/100MB 为文档滞后，以源码为准 | doc022 “对外最新包为 3.0.0 beta”；doc007 “五类”；doc021 年度报告/解码器 1.1.0 描述；doc011 网络限额未提市场 200MB | 更新 doc001/007/008/011/016/021/022 |

## 3. 依赖声明

- 运行/构建：无新增第三方依赖。沿用现有 Python 3.10+ 标准库脚本 `perf/tools/build_content.py`、`perf/tools/build_i18n.py`、`perf/tools/build_site.py`。
- 测试：Node.js ≥ 22，零 npm 依赖（`node:test`）；浏览器回归复用本机 Edge/Chrome（CDP，`CHROME` 可覆盖）。
- 内容事实不引入运行时抓取；核对信息来自本地克隆 `C:/Users/QIANLU~1/AppData/Local/Temp/upstream-msm`（HEAD `b5aacc4`）与插件市场公开页面/API（2026-12-27/28 读取）。

## 4. 启动说明

```bash
cd "C:/项目/官网"

# 1) 改 canonical 数据（content/faq.json、content/dev-docs.json）
python perf/tools/build_content.py --check      # 改动前：应与内嵌块一致
python perf/tools/build_content.py --write      # 注入 #tut-data / #dev-data / #faq-data

# 2) 改单文件 T() 默认值后刷新键表快照
python perf/tools/build_i18n.py --extract       # 生成 locales/ui.zh.json
# 补齐/修改 locales/ui.{en,fr,es,ru,ar}.json 对应键
python perf/tools/build_i18n.py --check
python perf/tools/build_i18n.py --write         # 注入 #i18n-*

# 3) 改 build_site.py 后重建多文件版
python perf/tools/build_site.py

# 4) 回归
node --test tests/ai_faq_check.mjs
node --test tests/robots_sitemap_check.mjs
python perf/tools/build_content.py --check
python perf/tools/build_i18n.py --check
python -m py_compile perf/tools/build_content.py perf/tools/build_i18n.py perf/tools/build_site.py
node tests/persistent_nav_check.mjs --target site
node tests/persistent_nav_check.mjs --target single
node tests/look_menu_glass_check.mjs --target site
node tests/mermaid_render_check.mjs --target site
node perf/tools/test_i18n.mjs
```

## 5. 错误处理与参数校验规范

- `content/faq.json`：沿用 `build_content.py` 与 `tests/ai_faq_check.mjs` 双重校验——`site` 必填字段与白名单 https 地址、`downloadUrl` 不含 `3.0.0-beta`、`facts` 6–14 条且每条 8–240 字符、问答 36–44 条（本轮 42）、每条答案 40–600 字符、问题以问号结尾、`keywords` 1–8 个（每个 2–24 字符）、`sources` 至少 1 条且 URL 在白名单（github.com 须以 `/QianQianLuLu1/MeowStarMap` 开头）、禁用词（免费/最强/永久免费/破解/万能）与不安全字符（`<` `>` 等）。任一项失败 `build_content.py --write/--check` 以非 0 退出并打印具体字段。
- `content/dev-docs.json`：保持 6 板块 / 2 子分类 / 22 篇；修改后同步每个 doc 的 `words` 与 `stats.words`（= 各 doc 之和）；`builtAt` 更新为 2026-12-28。
- i18n：五个语言包键集合必须与 `ui.en.json`（MKT 全集 + BI + 12 条复数键）一致；占位符集合与中文默认值一致；不得含 `</script`、U+2028/2029、NUL、`undefined`；非中文包不得残留汉字（`pg.dl.o1.d` 例外）。`--extract` 遇同名键不同默认值直接失败。
- `build_site.py`：源文件锚点缺失、`problems` 非空（含 llms.txt 缺必要链接/版本词、出现 `3.0.0-beta`）即非 0 退出；`faq.html` / `llms.txt` 只由脚本生成，不手改。
- 所有改动写入均为 UTF-8 + LF（canonical JSON 用 `indent=1`），`build_content.py` 的 `data_envelope_hash` 保证数据块之外文本不变。

## 6. 测试用例（覆盖三类场景）

| 类别 | 用例 | 预期 |
|---|---|---|
| 正常路径 | `node --test tests/ai_faq_check.mjs` A1–A6 | FAQ 结构合法、`site/faq.html` 与 canonical 一致、`llms.txt` 含版本/链接、首页 JSON-LD `softwareVersion`/`downloadUrl` 与 `site.*` 一致、sitemap/robots 覆盖 |
| 正常路径 | `node --test tests/robots_sitemap_check.mjs` | robots 放行、sitemap 含首页 / faq.html / anniversary.html |
| 正常路径 | `build_content.py --check`、`build_i18n.py --check` | zero exit；i18n 完整度 100%；数据行长度基线匹配（更新后无 WARN） |
| 正常路径 | `node tests/persistent_nav_check.mjs --target site` / `--target single` | `#/faq` 渲染 42 条问答、8 组目录、`src >= 42`，390px 无溢出；全部路由与交互通过 |
| 正常路径 | `node perf/tools/test_i18n.mjs` | 六语首帧/切换/RTL/复数/布局通过 |
| 正常路径 | `node tests/look_menu_glass_check.mjs`、`node tests/mermaid_render_check.mjs` | 毛玻璃弹窗与 Mermaid 渲染回归通过 |
| 边界与失败 | `tests/ai_faq_check.mjs` C1–C4 | 缺依据/重复 id/非法 URL/HTML 注入/禁用词/非问句/条目不足、FAQPage 数量不符、llms 缺链接或版本词、静态页缺条目均被拒绝 |
| 边界与失败 | 本轮新增：`content/faq.json` 新问答 `share-qr-history` 通过长度/依据/问号校验；`install-plugin-zip` 含 `200MB` 不含 `20MB` 限制旧值；`disable-telemetry` 不再出现“设置中关闭”；`--check` 能发现 canonical 与内嵌块不一致（改一处后运行应失败，再注入恢复） |
| 交互/渲染 | `tests/persistent_nav_check.mjs` 的 `#/faq` 锚点点击、页脚入口、390px 抽屉 | 锚点跳转 `#/faq@faq-g-basics` 不冲突、无 pageErrors、无横向溢出 |

红灯→修复→绿灯：本轮无法先写“失败测试”覆盖所有文案（文案本身不是断言目标），但按缺陷闭环执行：先运行现有测试确认基线为绿；对“canonical 与内嵌块不一致”做一次人为改动确认 `build_content.py --check` 失败（红灯），再 `--write` 恢复（绿灯）；新增 FAQ 条数后先跑 `persistent_nav_check.mjs` 预期在 `items === 41` 处失败（红灯），再更新断言为 42 并复跑通过（绿灯）。

## 7. 子任务

### T1 计划文档（本文件）
- 文件：`C:/项目/官网/docs/plans/R72-upstream-sync.md`
- 输入：上游核对结论；输出：本计划；验收：含依赖/启动/错误处理/校验/三类测试/子任务。

### T2 `content/faq.json`
- 文件：`C:/项目/官网/content/faq.json`
- 输入：上游 README / CHANGELOG / 插件 manifest / 源码 / 市场 API；输出：更新后的 canonical FAQ（`updatedAt=2026-12-28`，8 组 42 条）。
- 修改点：`site.tagline` / `site.summary` / `site.facts`（10 条）/ `page.note`；`what-is-meowstarmap`、`platforms-supported`、`is-it-open-source`、`latest-version-300`、`does-it-upload-photos`、`download-installer`、`planned-features`、`decode-camera-params`、`why-no-params`、`parse-outfit-code`、`parse-home-code`、`params-archive`、新增 `share-qr-history`、`install-plugin-zip`、`plugin-market-list`、`annual-report`、`nikkisync-sync`、`disable-telemetry`、`cloud-or-mobile`、`video-and-journal-support`、`ui-language-theme`、`decoder` 组 `desc`；相关 `sources`（补源码/清单链接）与 `keywords`。
- 验收：`build_content.py --check` 通过；`ai_faq_check.mjs` A1–A6 通过；所有改写答案 40–600 字符。

### T3 `content/dev-docs.json`
- 文件：`C:/项目/官网/content/dev-docs.json`
- 输入：上游 docs / README / 源码；输出：更新后的 dev docs（`builtAt=2026-12-28`，6 板块 / 2 子分类 / 22 篇）。
- 修改点：
  - `doc001`：定位与内置能力（去除“本地同步”内置、年度报告→时光绘卷、树形分类说明）、能力边界（查重/分享已由插件市场提供，规划中列表更新）、上报口径（非匿名统称）。
  - `doc007`：文档变化“五类”→“六类（含交互动效）”；NikkiSync 表述。
  - `doc008`：zip 200MB / 解压 200MB / 条目 ≤ 1000 / 入口源码 ≤ 10MB（3.0.0 为 20MB / 100MB）。
  - `doc011`：net.request 限额补充“插件市场安装包下载上限 200MB，其余响应 20MB”。
  - `doc016`：更新源段补“启动时 Shell 静默检查一次更新，发现新版本时浮出提示”。
  - `doc021`：官方扩展插件版本说明、年度报告 → 时光绘卷（1.0.5 新版功能）、解码器 1.2.0（14 个处理器、二维码/分享历史/ParamBox/归档 v2）。
  - `doc022`：当前版本改为“最新 Release 3.0.0（2026-12-19）；仓库默认分支客户端与安装器版本号已升至 3.0.1，尚未发布安装包与对应条目；CHANGELOG 的当前版本字段仍滞后为 3.0.0 beta”。
- 验收：`build_content.py --check` 通过；文档数/分类引用不变；`words`/`stats.words` 与实际同步。

### T4 单文件 HTML + 六语 i18n
- 文件：`C:/项目/官网/Meow Star Map 官网.html`、`C:/项目/官网/locales/ui.{zh,en,fr,es,ru,ar}.json`
- 输入：T2/T3 口径；输出：`<head>` meta/og/twitter/JSON-LD 更新；20 个 `T()` 默认中文值更新；`var DATA` 的 `edit`/`org` 卡片详情同步；五语译文更新。
- 修改键：`adv.privacy.d`、`feat.edit.d`、`feat.org.d`、`dt.org.b1`、`dt.edit.b2`、`pg.features.lead`、`pg.features.e2.d`、`pg.features.o2.t`、`pg.features.o2.d`、`pg.features.s4.t`、`pg.features.sh1.t`、`pg.features.sh1.d`、`pg.features.c2.d`、`pg.features.nextD`、`pg.features.o1.d`、`pg.prv.lead`、`pg.prv.s1.d`、`pg.prv.c5.t`、`pg.prv.c5.d`、`pg.dl.o2.d`。
- 验收：`build_i18n.py --extract` 键数不变（375，MKT 284）；`--check` 无 FAIL、无汉字残留新增；`--write` 成功。

### T5 构建脚本与测试断言
- 文件：`C:/项目/官网/perf/tools/build_site.py`、`C:/项目/官网/perf/tools/build_i18n.py`、`C:/项目/官网/tests/persistent_nav_check.mjs`
- 修改点：
  - `build_site.py`：`faq_page_html()` 的 `featureList` 与 JSON-LD 对齐、页脚 `下载 {version} 安装包`；`llms_txt()` 功能与边界（3.0.0 与 3.0.1 开发线）、插件生态（13 款市场 / 8 个官方工程）、版本下载说明、引用说明；`noscript` 摘要中的下载文案；自检 needle 保持。
  - `build_i18n.py`：`sizes` 期望值更新为重建后的 `tut` / `dev` 行长度。
  - `tests/persistent_nav_check.mjs`：FAQ 断言 41 → 42（含标题字符串与 `src >= 42`、移动端 `items === 42`）。
- 验收：`build_site.py` 退出 0；`ai_faq_check.mjs`、`robots_sitemap_check.mjs` 全绿；`persistent_nav_check.mjs` 通过。

### T6 产物与文档同步
- 文件：`site/**`（由脚本重建）、`README.md`、`CHANGELOG.md`、`site/README.md`
- 修改点：重建 `site/`；README 基线/计数（8 组 42 条、体积）；CHANGELOG 新增 R72 条目；`site/README.md` 体积表更新为实测值。
- 验收：全部回归命令通过；`git status` 仅包含预期改动。
