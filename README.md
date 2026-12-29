# Meow Star Map 官网（MeowStarMap-official-website）

喵星图是为《无限暖暖》玩家设计的 Windows 本地相册。本仓库维护[官网](https://meow.qianqianlulu.cn/)和开发者文档。[客户端源码](https://github.com/QianQianLuLu1/MeowStarMap)与[官网源码](https://github.com/QianQianLuLu1/MeowStarMap-Official-Website)分别维护。

**[从 AtomGit 下载正式版](https://atomgit.com/gcw_UrA9sdDn/MeowStarMap/releases)** · [网盘备用入口](https://meow.qianqianlulu.cn/#/download) · [功能总览](https://meow.qianqianlulu.cn/#/features) · [常见问题](https://meow.qianqianlulu.cn/faq.html) · [更新记录](CHANGELOG.md)

## 喵星图 3.0

| 状态 | 可以做什么 |
| --- | --- |
| 3.0.0 正式版 · 2026-12-19 | 自动识别游戏相册和录屏，迁移旧图库，切换四种视图，按账号、套装和评分选片。内置解码器 1.1.0 可读取原图参数。 |
| [插件市场](https://plugin.qianqianlulu.cn/) · 2026-12-28 | 13 个条目含已内置的解码器。按需选装足迹地图、时光绘卷、相册查重、FlashGaze、大喵相机工坊、跨网分享等工具。 |
| 3.0.1 开发中 | 解码器 1.2.0 增加二维码、分享历史、ParamBox 与 v2 归档。插件包、单文件及解压总量上限提高到 200 MB。启动时静默检查更新。 |
| 规划中 | 共鸣录、通用修图、视频调速、独立局域网传输与整库备份。 |

客户端支持 Windows 10（1803 及以上）和 Windows 11 x64，界面目前使用中文。官网界面有中、英、法、西、俄、阿六种语言。插件版本号与客户端版本号各自独立。版本依据和维护要点见 [R73 功能核对表](docs/plans/R73-product-tour.md)。

## 官网入口

| 路由 | 内容 |
| --- | --- |
| `#/` | 3.0 客户端界面截图、AtomGit 下载、迅雷 / 百度 / 移动云盘、交互示例与关于 |
| `#/features` | 扫描、画廊、整理、照片参数、插件、外观、安装与更新、版本进展 |
| `#/features@gallery` · `@decoder` · `@plugins` · `@versions` | 直接打开对应章节。图库和插件仅使用随站示例，不读取访客文件 |
| `#/resonance` · `#/privacy` | 共鸣录规划、共享授权与诊断说明 |
| `#/download` · `#/download/start` | 安装包来源、系统要求和首次扫描 |
| `#/faq` | 8 组 42 条问答及依据，另提供 [静态 FAQ](site/faq.html) |
| `#/identity` · `#/dev` | 身份选择与开发者工作区，含 22 篇文档和 3 张 Mermaid 图 |
| `#/tutorial` · `#/mX` · `#/mX/mYpZ` · `#/all` | 历史教程已下架，旧链接返回首页 |

## 交互与动效

首页、功能演示、导航、弹窗和开发者工作区使用同一套交互节奏。图库支持在移动途中再次切换布局。切换语言时保留展开的内容，系统开启减少动态效果后直接显示最终状态。周年庆仍由访客点击进入，普通模式保留原有演出。

实现边界、组件维护和验证步骤见 [R74 交互动效](docs/plans/R74-motion.md)。

## 交付与维护

- 单文件源 `Meow Star Map 官网.html` 约 **26.17 MiB**，内嵌导览、字体、词典、FAQ、历史教程素材和 Mermaid 运行时，可离线双击。直接打开本地文件或通过回环地址预览时跳过百度统计。
- [部署目录](site/README.md)由 `perf/tools/build_site.py` 生成。HTML 与 CSS 合计 **0.74 MiB**，字体与演示图片从本站按需加载，开发文档和 Mermaid 独立加载。48 张历史教程截图与 3.0 导览分开管理。
- [FAQ 和产品资料](content/faq.json)、[开发文档](content/dev-docs.json)、[历史教程](content/tutorial.json)由 `build_content.py` 注入单文件。[外语词典](locales/README.md)由 `build_i18n.py` 注入。

## 本地运行

无需安装任何依赖、无需构建：

1. 直接用浏览器打开 `Meow Star Map 官网.html` 即可（`file://` 协议完整可用）。
2. 线上部署请用多文件版 `site/`（HTML 与 CSS 合计 0.74 MiB，开发者文档与 Mermaid 运行时按需加载）：
   `python perf/tools/build_site.py` 重新生成，或直接部署已入库的 `site/`。
3. 如需 HTTP 方式访问，在本目录起静态服务器即可，例如：

   ```bash
   python -m http.server 8080
   # 单文件版：http://localhost:8080/Meow%20Star%20Map%20官网.html
   # 多文件版：http://localhost:8080/site/index.html
   ```

## 部署

`site/` 是线上产物（由 `perf/tools/build_site.py` 生成并入库）。推送到 `main` 且改动命中 `site/` 时，[`deploy-site.yml`](.github/workflows/deploy-site.yml) 会通过 FTPS（explicit TLS）把 `site/` 同步到站点根目录 `/www/wwwroot/meow.qianqianlulu.cn`；也可在 Actions 页手动触发。

在仓库 Settings → Secrets and variables → Actions（或 `production` Environment）中配置：

| Secret | 说明 |
| --- | --- |
| `FTP_HOST` | FTP 地址（`106.54.247.49` 或 `meow.qianqianlulu.cn`） |
| `FTP_USER` | FTP 账号（`meow`） |
| `FTP_PASSWORD` | FTP 密码 |
| `FTP_PORT` | FTP 端口，缺省 `21` |

未配置必需 Secret 时，工作流不会失败：`校验部署配置` 步骤会输出警告与运行摘要、列出缺失的变量名，并跳过后续检出、安装与同步步骤（不发起任何 FTP 连接）；配置齐全后重新运行即恢复自动部署。

同步按文件大小跳过未变文件（避免每次全量重传）。站点根目录**不执行** `--delete`：宝塔的 `.user.ini`、证书签发的 `.well-known/`、手工上传的安装包与其它静态下载文件都放在根目录，CI 只增改不删除；只有仓库管理的 `assets/`、`data/` 子目录会清理远端多余文件。需要从站点根目录提供下载的静态文件可直接用宝塔上传，不会被后续部署删除。服务器需保持 Pure-FTPd 的 `PassivePortRange 39000 40000`、`ForcePassiveIP` 与对应安全组放行，否则被动模式数据通道连不上。

`build_site.py` 同时生成 `site/robots.txt`（允许 `*` 搜索引擎及 GPTBot / OAI-SearchBot / ClaudeBot / PerplexityBot / Google-Extended 等主流 AI 爬虫抓取，并注释指引 `llms.txt` / `faq.html`）、`site/sitemap.xml`（首页、FAQ 页与两周年页，含 `lastmod` / `changefreq` / `priority`）、`site/faq.html` 与 `site/llms.txt`，随 `site/` 一起部署。

## 构建与回归工具链

`perf/` 收录构建与回归脚本，`tests/` 收录专项回归（浏览器回归 + 抓取策略校验）。常规构建使用 Python 标准库和 Node.js，历史 PNG 转换另需 Pillow；测试零 npm 依赖，需 Node.js ≥ 22，其中浏览器回归需本机 Chrome/Chromium/Edge（可通过 `CHROME` 环境变量指定路径）。

| 脚本 | 用途 |
|---|---|
| `perf/tools/build_content.py` | canonical 数据（教程 / 开发者文档 / 长尾 FAQ）：`--check` 校验 / `--write` 注入 HTML 三个数据块 |
| `perf/tools/build_i18n.py` | 六语 i18n：`--extract` 抽键表快照 → `--check` 校验 parity / 占位 → `--write` 注入单文件 |
| `perf/tools/build_site.py` | 由单文件生成多文件版 `site/`。拆出数据、字体、导览、教程图片和 Mermaid，生成 robots.txt、sitemap.xml、faq.html、llms.txt |
| `perf/tools/test_i18n.mjs` | 六语全场景回归（首帧/切换/RTL/复数/布局；直接驱动本机 Chrome） |
| `tests/persistent_nav_check.mjs` | 导航、FAQ、移动菜单、产品演示和下载回归，可用 `--tour-only` 单测导览 |
| `tests/motion_check.mjs` | 动效中断、焦点、触屏、语言切换、减少动态效果、静态 FAQ 与周年庆回归 |
| `tests/look_menu_glass_check.mjs` | 顶栏「视觉风格」弹窗 iOS 毛玻璃回归（视觉/交互/降级；`--target site\|single`） |
| `tests/mermaid_render_check.mjs` | 开发者文档 Mermaid 渲染回归（渲染/交互/失败回退；`--target site\|single`） |
| `tests/robots_sitemap_check.mjs` | AI 爬虫抓取策略回归（robots 放行 / sitemap 校验 / 生成器一致性；`node --test`） |
| `tests/ai_faq_check.mjs` | AI 定位与长尾 FAQ 回归（`content/faq.json` 校验 / `faq.html` 与 `FAQPage` 一致 / `llms.txt` / 首页 head / 生成器一致性 / 边界拒绝；`node --test`） |
| `perf/tools/extract_shots.py` | 历史 PNG 输入工具；当前 `#tut-data` 已是 WebP，不能从当前源提取 PNG |
| `perf/tools/convert_shots.py` | PNG → 无损 WebP（`method=6, exact`）+ 逐像素复核 |
| `perf/tools/build_lossless.py` | 历史 PNG→WebP 重建工具；当前 WebP 源不适用 |

重建顺序（先 canonical 数据、再 i18n、最后建站与回归）：

```bash
pip install -r perf/requirements.txt
python perf/tools/build_content.py --check   # 校验 canonical JSON 与 HTML 数据块
python perf/tools/build_content.py --write   # 有数据改动时注入
python perf/tools/build_i18n.py --extract    # 中文默认值有改动时刷新键表
python perf/tools/build_i18n.py --check      # 校验译文与锚点
python perf/tools/build_i18n.py --write      # 注入单文件
python perf/tools/build_site.py              # 再生 site/
node --test tests/robots_sitemap_check.mjs
node --test tests/ai_faq_check.mjs
node tests/motion_check.mjs --target site
node tests/motion_check.mjs --target single
node tests/motion_check.mjs --target site --standalone-only --webgl --full-intro  # 软件 WebGL 与原速开场
node tests/look_menu_glass_check.mjs --target site
node tests/look_menu_glass_check.mjs --target single
node tests/persistent_nav_check.mjs --target site
node tests/persistent_nav_check.mjs --target single
node tests/mermaid_render_check.mjs --target site
node tests/mermaid_render_check.mjs --target single
node perf/tools/test_i18n.mjs                # 六语全场景回归（单文件 + 多文件）
```

`perf/assets/`、`perf/dist/` 为可重建产物，已 gitignore。

## 技术要点

- **单文件自包含**：站内资源以 `data:` 内联，图标与字体子集均为 `data:`；Mermaid 11.12.2 运行时内嵌为 `<script id="mermaid-bundle">`；部署到公开站点后按原配置加载百度统计。
- **数据块由脚本注入**：`content/tutorial.json` / `content/dev-docs.json` / `content/faq.json` 是 canonical source，`#tut-data` / `#dev-data` / `#faq-data` 由 `build_content.py --write` 注入；六语词典块 `#i18n-*` 由 `build_i18n.py` 维护。FAQ 每条问答必须带可访问的依据链接（白名单域名校验），由 `build_content.py --check` 与 `tests/ai_faq_check.mjs` 双重约束。
- **AI 定位**：`<head>` 的 `@graph` JSON-LD（`WebSite` + `Organization` + `SoftwareApplication`，含版本、发布日期、下载地址、许可与功能列表）；多文件版由 `build_site.py` 注入 `canonical`、`og:*`、`llms.txt` alternate 与 `<noscript>` 定位摘要；静态 `site/faq.html` 带 `FAQPage` / `BreadcrumbList` 结构化数据，`site/llms.txt` 汇总关键事实、功能边界与页面链接。
- **语言包按需加载**：单文件版六语内联（离线自包含）；多文件版由 `build_site.py` 拆成 `site/data/i18n.<lang>.js`，`<head>` 的 `I18N-BOOT` 按判定链首帧只取「en + 当前语种」，其余语种在语言菜单打开时预取。`t()` 仍是同步取值，切换语言不闪、不露键名。
- **Mermaid 流程图按需渲染**：开发者文档中 `figure.d-mermaid` 在单文件版直接用内嵌运行时渲染，多文件版经 `window.__loadMermaidAsset()` 按需取 `assets/mermaid.min.js`；渲染失败时给出错误提示并完整保留原始源码。
- **注释对组织**：活动 CSS/JS 层按 `RNN:BEGIN/END` 注释对组织，便于整体回滚；定位用 grep 锚点。
- **中文字体子集**：Noto Sans SC 分为首页常用字、文档字形和 3.0 补充字形。部署版通过 `unicode-range` 按需请求本地 WOFF2。Inter 子集之外的字符按系统字体回落。
- **主题与偏好存于浏览器 `localStorage`**（`nikki_theme` / `nikki_look` / `nikki_flow` / `nikki_lp_theme` / `nikki_role` / `nikki_lang`）。示例只操作随站样图。线上官网使用百度统计，客户端的诊断上报另见隐私页。

## 目录结构

```
content/                  教程 / 开发者数据 / 长尾 FAQ canonical source
  tutorial.json            9 模块 / 36 页 / 48 张图（入口下架，资产保留）
  dev-docs.json            6 板块 / 2 子分类 / 22 篇（3.0 文档集，含 3 张 Mermaid 图）
  faq.json                 产品资料、13 项市场目录、8 组 42 条问答及依据
Meow Star Map 官网.html   单文件交付源（数据块由 build_content.py 注入）
site/                     多文件线上版（外壳 + 按需加载资源 + faq.html / llms.txt / robots.txt / sitemap.xml）
locales/                  六语译文（唯一编辑入口：ui.{zh,en,fr,es,ru,ar}.json + tutorial.en.json）
perf/                     构建与回归工具链
tests/                    专项回归（常驻任务栏 / 毛玻璃弹窗 / Mermaid 渲染 / 抓取策略 / AI 定位与 FAQ）
docs/plans/               当前轮次实施计划与验证记录
README.md                 本文件
CHANGELOG.md              基线 / 版本变化记录
LICENSE                   授权（MIT）
CONTRIBUTING.md           贡献指引
SECURITY.md               安全问题披露指引
CODE_OF_CONDUCT.md        行为准则
.github/                  Issue / PR 模板与部署工作流
```

## 第三方资产与授权

站点内嵌/外置了以下第三方资产，**各自保留其原许可证**（依据源文件内注释）：

| 资产 | 来源 | 许可证 |
|------|------|--------|
| GSAP 3.13.0（核心） | GreenSock | [GreenSock Standard License](https://gsap.com/standard-license) |
| morphdom 2.7.8（UMD 内嵌） | [patrick-steele-idem/morphdom](https://github.com/patrick-steele-idem/morphdom) | [MIT](https://github.com/patrick-steele-idem/morphdom/blob/v2.7.8/LICENSE) |
| i18next 23.16.8（UMD 内嵌） | i18next（unpkg `i18next@23.16.8`） | MIT |
| Mermaid 11.12.2（单文件内嵌 / 多文件 `assets/mermaid.min.js`） | mermaid-js/mermaid | MIT |
| Inter v4.1 可变字体 | rsms/inter | [SIL OFL 1.1](site/assets/fonts/OFL.txt) |
| Noto Sans SC 可变字体子集 | google/fonts（ofl/notosanssc） | [SIL OFL 1.1](site/assets/fonts/OFL.txt) |
| Feather v4.29.2 图标（内联 SVG） | feathericons.com | MIT |
| 网盘图标图形 | [Arcticons](https://github.com/Donnnno/Arcticons) | CC BY-SA 4.0（本表即署名；图形副本以相同许可提供） |
| QQ / 微信 / 抖音图标字形 | [Simple Icons](https://github.com/simple-icons/simple-icons)（tencentqq / wechat / tiktok，路径经逐字比对核实） | CC0 1.0（图标公有领域；品牌商标归原权利方，使用时须尊重） |
| GitHub 图标 | [Octicons](https://github.com/primer/octicons) mark-github-16 | MIT |

3.0 导览中的界面截图、应用图标和示例照片来自项目更新资料。《无限暖暖》的游戏美术版权归叠纸游戏所有。

本项目自身代码采用 [MIT](LICENSE) 许可证（版权行 QianQianLuLu1，经项目所有者确认）。第三方资产的许可证不受本项目 LICENSE 覆盖；再分发时请保留 Arcticons 图形的署名与 CC BY-SA 4.0 许可声明。

## 贡献与联系

- 贡献方式见 [CONTRIBUTING.md](CONTRIBUTING.md)；安全问题见 [SECURITY.md](SECURITY.md)；协作请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。
- 译文改动见 [`locales/README.md`](locales/README.md)。
- 问题反馈：按 `.github/` 内 Issue 模板提交；也可经站内「关于」板块的社交入口（QQ 群 / 微信 / 抖音）联系。
- 维护者：[QianQianLuLu1](https://github.com/QianQianLuLu1)（GitHub 主页）；安全问题请走 [SECURITY.md](SECURITY.md) 的私下披露渠道。
