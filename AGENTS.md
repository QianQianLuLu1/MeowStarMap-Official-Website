# AGENTS.md — Meow Star Map 开发者网页

## 全局执行约束（所有任务必读）

本节规定所有任务的执行与验收流程，不得据此放宽单文件离线自包含、零外链、数据/词典保护等既有硬契约。纯文档改动不涉及站点验收项时，须明确写“不适用”及原因，不得静默跳过。

### 一、改动范围

- 最小化改动：只修改与本次需求直接相关的文件，禁止顺手重构或修改无关代码。
- 优先检索 GitHub 等成熟开源实现，避免重复造轮子；采用方案仍须遵守项目硬契约。必须自行实现时，代码量压到最低，优先复用项目内已有样式、模板和脚本。
- CDN/外链资源默认禁止。只有先修订硬契约，并取得用户对具体 URL、锁定版本及离线影响的明确批准，才可引入；计划声明不等于批准。无新增依赖时写“无”。

### 二、先出计划，再动手

动手前先输出 Markdown 实施计划，至少包含：

1. **依赖声明**：新增 CDN（默认“无”；特批时列完整 URL 和锁定版本）、第三方依赖、本地文件引用及定位锚点。
2. **打开方式**：注明直接打开或本地服务器及具体操作。单文件版可直接以 `file://` 打开 `Meow Star Map 官网.html`；需要 HTTP 时在仓库根目录运行 `python -m http.server 8080`，访问 `http://localhost:8080/site/index.html`。
3. **兼容性**：写明目标浏览器/引擎及最低版本。项目整体最低要求为 Safari 15.4（`:has()`）；WebP 单独要求 Safari 14+，但不降低整体下限。Chrome/Edge/Firefox 须记录本次实测版本，未实测不宣称支持；真实 iOS/Safari 未实测时如实注明。响应式直接引用本文「响应式断点」及其审计视口，不重复维护。
4. **表单/交互校验**：只写真实存在的必填项、格式规则和错误提示文案；无表单时写“表单：不适用”，不得编造校验规则。
5. **验收清单**：逐条列出可手动验证的功能点、预期结果和验证环境。

### 三、分步验证

- 每完成一个功能模块，输出该模块的完整可运行代码、集成位置及验证结果，并确认无语法错误；涉及 JS 逻辑时附 console 测试或简单断言，并执行变更 JS 块的 `node --check`。
- “完整可运行代码”以集成后的唯一源文件为准；回复中给出本次模块的完整代码或精确 diff，不重复粘贴整文件及未修改的数据、字体载荷，不另建多份 HTML/站点副本。

### 四、质量检查

- 按本文「环境装配与工具链」执行 `python perf/tools/build_i18n.py --check`、变更 JS 块的 `node --check` 和受影响探针；跳过项显式记 NOT-RUN，交付前补跑，NOT-RUN 不算通过。
- 修改 HTML 时优先进行 W3C HTML 校验，HTML 错误必须为 0。在线 W3C Nu 因原文件体积或超时无法使用时，校验仅剥离 `#tut-data`/`#dev-data` 及字体 base64 的结构副本并明确标注，同时用 html5lib strict 检查原件；结构副本不替代原件，既有 CSS 校验误报须单独说明。
- 新增或修改的外部资源及出站链接逐项检查可访问性、状态码和最终跳转；外部资源默认禁止，`data:` 内联资源豁免，并用既有零外链探针复核。
- 用现有 Playwright 探针核查目标路由与视口的 console error、pageerror、requestfailed，三者均为 0 才算通过。
- 纯文档、配置或不涉及 HTML/JS 的改动，对应站点验收项写“不适用”及原因，不声称已执行。

### 五、禁止事项

- 不得引用不存在的 CDN 地址或本地文件路径；计划引用先核验。
- 不得使用未声明、未获批准的外部依赖；无依赖时明确写“无”。
- 不得跳过兼容性说明，不得不适用项静默留空。
- 不得手改 `#tut-data`、`#dev-data` 或 `I18N-DATA`，不得新增 npm/Make 平行入口。

## 当前基线与仓库边界

- 当前基线：**R60**。R56 起 `site/` 的样式表外链为 `assets/site.css`；R57 页脚备案号；R58 背景流光 `#r58-flow` 由 `html[data-flow="on"]` 独立控制；R59 彩色卡片材质与玻璃效果仍只挂 `html[data-look="color"]`；R60 主页页脚为“产品、支持、资源、推荐、鸣谢”五栏，每栏三条，≤640px 保持两列且末栏通栏。源码中的 R61/R62 是 R59 合并前的卡片材质与玻璃子层标记，不代表独立发布基线。站点本体为原生 HTML/CSS/JavaScript，无框架、无包管理器入口；Python/Node 仅用于构建、i18n 与验收工具链。
- 仓库根：`MeowStarMap-Official-Website/`。当前 `main` 的已提交 HEAD 与 `origin/main` 同步；工作树可能有未提交文档改动，以 `git status` 为准。
- 单文件源：`Meow Star Map 官网.html`，当前 **25,261,876 B / 6,108 个 CRLF 换行**，内嵌全部 HTML/CSS/JS、教程与开发者数据、六语词典、字体子集、图标和 48 张无损 WebP 截图（唯一外部请求为百度统计脚本，见硬契约例外）。
- 多文件线上版（Windows CRLF 工作树口径）：`site/index.html` **556,307 B（543.3 KiB）** + `site/assets/site.css` **906,614 B（885.4 KiB）**，首屏阻塞合计 **1,462,921 B（1.40 MiB）**；计入空闲预取的 `site/data/tutorial.js` 66,743 B 后为 **1,529,664 B（1.46 MiB）**。由 `perf/tools/build_site.py` 从单文件源生成（`site/anniversary.html` 为手工放置的独立静态页，不参与生成）；开发者文档与截图按路由加载。
- 教程数据：9 模块、36 页、48 张图；开发者文档：12 板块、12 子分类、104 篇。
- i18n：370 键（MKT 283 / BI 87）；营销侧 zh/en/fr/es/ru/ar，工作区侧 zh/en，开发者文档正文永久不译。
- 本仓库现有 `.md` 共 **11 份**（含 `CHANGELOG.md`）；临时计划、逐轮报告和一次性取证产物不入库。

## 目录、工具链与探针

```text
content/                 教程/开发者数据 canonical source
  tutorial.json           9 模块 / 36 页 / 48 张图
  dev-docs.json           12 板块 / 12 子分类 / 104 篇
Meow Star Map 官网.html  单文件交付源（数据块由 build_content.py 注入）
site/                    多文件线上版（build_site.py 生成）
  index.html              应用 shell；CSS 外链 assets/site.css，JS/字体/图标/词典内联
  assets/site.css         全站样式（字体子集与图标仍以 data: 内联在此文件）
  data/tutorial.js        教程数据（截图为相对路径）
  data/dev-docs.js        开发者文档数据
  assets/shots/*.webp     48 张 1400×900 无损 WebP
  assets/about-wx.jpg     微信二维码
  anniversary.html        两周年庆独立静态页（手工放置，单文件自包含，不参与 build_site 生成）
  .nojekyll / README.md
locales/                 六语译文唯一编辑入口
  ui.zh.json              键表快照（build_i18n.py --extract 生成，勿手改）
  ui.{en,fr,es,ru,ar}.json 译文
  tutorial.en.json        教程英文包
  README.md              翻译流程与键归属
perf/tools/              构建与取证脚本
  build_content.py / build_i18n.py / build_site.py
  extract_shots.py / convert_shots.py / build_lossless.py / compare_shots.py / common.py
  smoke_site.mjs / interact_site.mjs / measure_network.mjs / shoot_compare.mjs
perf/reports/            构建元数据、网络实测、截图差异、探针日志
tests/                   常驻探针 + canonical 数据检查 + 基线 JSON + 截图归档
AGENTS.md / README.md / CHANGELOG.md / CONTRIBUTING.md / SECURITY.md / CODE_OF_CONDUCT.md / LICENSE
.github/                  Issue / PR 模板
```

### 环境装配

| 入口 | 命令 | 说明 |
|---|---|---|
| 探针依赖 | `pip install playwright html5lib` + `playwright install chromium` | 9 支 Python 探针的第三方依赖；本仓库无锁文件 |
| 构建依赖 | `pip install -r perf/requirements.txt` | Python 构建脚本仅依赖 Pillow |
| Python | 3.13+（运行 r51） | `perf/` 类型注解要求 3.10+；`r51_i18n_check.py` 的 `Path.read_text(..., newline="")` 需 3.13+，3.12 不可直跑，仓库内无兼容包装 |
| Node | 现代版本 | 用于 `node --check` 与 `.mjs` 取证脚本；无 `package.json`/锁文件 |

探针一律 `python tests/<脚本>.py` 直跑，不建 venv。不得新增 npm scripts、Makefile 或平行工具入口。

### 常用命令

| 任务 | 命令 |
|---|---|
| 校验 canonical 数据与 HTML 数据块一致 | `python perf/tools/build_content.py --check` |
| 注入 canonical 数据到单文件 | `python perf/tools/build_content.py --write` |
| 校验译文/键表/零外链/build_site 锚点 | `python perf/tools/build_i18n.py --check` |
| 刷新键表快照 | `python perf/tools/build_i18n.py --extract` |
| 注入译文到单文件 | `python perf/tools/build_i18n.py --write` |
| 再生多文件版 | `python perf/tools/build_site.py` |
| 常驻探针 | `python tests/<脚本>.py` |

### 常驻探针

| 探针 | 覆盖 |
|---|---|
| `tests/r37_bento_check.py` | Bento Grid、配色、圆角、零外链、功能基线 |
| `tests/r38_visual_check.py` | 三态外观、菜单、AA 对比度、多路由溢出 |
| `tests/r39_type_check.py` | 苹果式排版阶梯 |
| `tests/r41_cards_detail_check.py` | landing 卡片行尾详情展开 |
| `tests/r42_migration_check.py` | 二级页内容迁移、GitHub 入口、断点矩阵 |
| `tests/r43_icon_check.py` | 软件图标单点内联、六槽位、溢出矩阵 |
| `tests/r45_theme_scope_check.py` | landing 暗底色彩作用域、AA、折叠配色入口 |
| `tests/r51_i18n_check.py` | 六语 i18n 源码级/运行时级/溢出 |
| `tests/r54_nav_actions_check.py` | 常驻导航七入口布局、间距、路由可达性 |
| `tests/r60_footer_check.py` | 主页五栏页脚、链接/纯文本、六语 RTL、明暗主题、响应式与几何一致性 |

`tests/i18n_pin.py` 是探针共用的语言钉住辅助模块。基线 JSON 与 `tests/*-shots/` 是有意入库的验收证据，勿删。

## 源码导航与硬契约

定位一律使用 grep 锚点，不依赖绝对行号；grep 巨型数据行时必须截断输出。

| 区域 | 定位锚点 | 说明 |
|---|---|---|
| 头部防闪烁与图标 | `THEME:BEGIN` / `R43-ICON:BEGIN` | 主题首帧脚本 + 两枚 `data:` 图标 link |
| 全量 CSS | `<style>` / `</style>` | 基础样式与 R18–R59 基线覆盖的活动增量层；源码另保留 R61/R62 子层标记（已并入 R59） |
| 一级导航 | `LP-NAV:BEGIN` | `.lp-brand` + `.lp-routes` + `.lp-actions` + GitHub 圆钮 |
| 教程/开发者数据 | `content/tutorial.json` / `content/dev-docs.json`；生成锚点 `#tut-data` / `#dev-data` | canonical source 由 `build_content.py --write` 注入，数据块禁止手改 |
| 六语词典 | `I18N-DATA:BEGIN` | 由 `build_i18n.py --write` 生成，勿手改 |
| i18n 运行时 | `I18N:BEGIN` | i18next 23.16.8 UMD + `window.__i18n` + `T/TN` |
| 动画运行时 | `MOTION:BEGIN` | GSAP 3.13.0 核心 + ScrollTrigger |
| 主脚本 | `R46:BEGIN` / `function render()` | 惰性教程解析、hash 路由、视图渲染 |
| 交互增强 | `ENHANCE:BEGIN` / `THEME-UI:BEGIN` / `ABOUT-UI:BEGIN` | 交互精修、主题、关于板块 |
| 下载与按钮动效 | `R21-UI:BEGIN` | 下载面板状态机 + 按压回弹/涟漪 |
| 导航玻璃 | `R26-SVG:BEGIN` / `R26-UI:BEGIN` | 折射滤镜 + 滚动 tone |
| 面板动效 | `R28-UI:BEGIN` / `R29-UI:BEGIN` | FLIP/残影 + 液态玻璃 |
| 卡片视效 | `R31C-UI:BEGIN` / `R31A-UI:BEGIN` / `R31B-UI:BEGIN` | 门卡环、3D 倾斜、Fluid Morph |
| 外观与配色 | `R36-UI:BEGIN` / `R37-UI:BEGIN` / `R38-UI:BEGIN` / `R45-UI:BEGIN` | 配色主题、比例圆角、三态外观、折叠入口 |
| 二级页与详情 | `R40-VIEW:BEGIN` / `R40-UI:BEGIN` / `R41-UI:BEGIN` | 二级页模板、导航高亮、卡片详情 |
| 首页节奏与导航 | `R53-HOME-RHYTHM:BEGIN` / `R54:BEGIN` / `R55:BEGIN` | 首页排版、导航分组、七入口间距 |
| 主页页脚 | `function lpFooterView()` / R53 landing `.lp-footnav` 规则 | 五栏内容、推荐出站链接、鸣谢纯文本与响应式网格 |
| 彩色视觉 | `R58:BEGIN` / `R61:BEGIN` / `R62:BEGIN` | 流光由 data-flow 独立控制；玻璃卡仅 color 态；R61/R62 为合并前子层标记 |
| 两周年庆入口 | `R63:BEGIN` / `R63:END`（样式表末尾）/ `a.lp-cta-anniv`（lpView） | 粉→杏→金节庆渐变 + `#4a1030` 文字；`!important` 覆写 R26–R55 增量层对 `.lp-cta` 的暗态/landing 主题覆写 |

硬契约：

- **单文件源零外部资源**：非 `data:` 的 `<link>`、`<script src>`、外链 img、`iframe`、`url(http)`、CSS `@import` 规则恒为 0；图标 link 恰 2 枚且均 `data:`，`@font-face{` 恰 2 处且均 `data:`。全文 4 处 `@import` 文本均在开发者文档正文，不是活动 CSS 规则。
- **唯一获准的外部脚本：百度统计**（用户批准，2026-12-02）：`https://hm.baidu.com/hm.js?40a483c3be263a530cc85b93c7b007c1`，以 `document.createElement('script')` 动态注入，位于 `</body>` 前；离线、被墙或被拦截时静默失败，不影响任何功能；除该 host 外任何新外链仍须按「先修订硬契约 + 明确 URL/版本/离线影响」流程批准。`tests/r37_bento_check.py` 的 S5a 对 `src="http` 扣除这一处，S5d 正向钉死 host 与站点 ID 各 1 处。
- **两条巨型数据行禁止手改**：`content/tutorial.json` 与 `content/dev-docs.json` 是 canonical source；`#tut-data` / `#dev-data` 仅由 `python perf/tools/build_content.py --write` 注入。
- **数据行长度是生成结果基线**：本轮生成后整行字符数为 `tut=21357365`、`dev=1549081`，仅供 `build_i18n.py` / r45 / r51 的块外防漂移守卫；canonical content 改动后先重新生成，再将实测值同步到这三处，不把长度当作内容真值。
- **站点文本产物保持 CRLF**：`build_site.py` 统一输出 `index.html` / CSS / 数据脚本 / 构建报告；`tests/build_site_check.py` 锁定混合换行归一化与幂等写入。
- **六语词典块勿手改**：译文改 `locales/*.json`，走 `build_i18n.py --extract/check/write` 单向流程。
- **跨轮次选择器串不改名**：R21 `SEL`、R31A `TILT` 宿主串、GSAP 入场/clearProps 串等。
- **HTML 注释内禁止连续双连字符**。
- **新增可见中文必须重建 Noto Sans SC 子集**；当前工作树不含可复现的子集化脚本，不得引用 `.zcode/r36-font/`。需要新增字符时先在仓库外准备 fonttools/brotli 工具链并完成覆盖验证。当前子集为 **1463 码位**（R60 的 1462 + 两周年庆按钮的「庆」），重建设备与命令见本轮记录：`fonttools+brotli`，用 `python -m fontTools.subset NotoSansSC-VF.ttf --unicodes=<现有 cmap + 新字> --flavor=woff2 --layout-features=*`，保留 `wght` 轴。
- **Inter 子集当前 381 码位**；超出范围的西文、西里尔、阿拉伯文按字形回落系统字体。
- **不得新增 npm/Make 平行入口**；不得把历史父仓库工具链写成本仓库可用命令。

## 当前路由与界面架构

| Hash | data-view | 内容 |
|---|---|---|
| `#/` | `landing` | 一级首页：产品介绍、资源下载、关于；未知 hash 也回落至此 |
| `#/features` | `landing` | 功能总览 |
| `#/resonance` | `landing` | 共鸣录 |
| `#/privacy` | `landing` | 隐私与本地数据 |
| `#/download` | `landing` | 下载与支持 |
| `#/download/start` | `landing` | 开始使用；支持 `#/download/start@faq` |
| `#/identity` | `identity` | 用户/开发者身份选择门 |
| `#/tutorial` | `home` | 教程首页 |
| `#/all` | `all` | 连续阅读 |
| `#/mX` | `module` | 教程模块页 |
| `#/mX/mYpZ` | `page` | 教程详情页 |
| `#/dev` | `dev` | 开发者工作台 |
| `#/dev/<cat>` | `dev` | 开发者板块 |
| `#/dev/<cat>/<group>` | `dev` | 开发者子分类 |
| `#/dev/<cat>/<group>/<doc>` | `dev` | 开发者文档详情 |

语言切换使用 `?lang=` 或 `localStorage.nikki_lang`，不新增路由。`html[lang]` / `html[data-lang]` 驱动文案与字体栈，`html[dir="rtl"]` 驱动阿拉伯语镜像层。

## 关键开发约定

### 软件图标

- 母图在 `:root{--app-icon:url("data:image/webp;base64,…")}`，全文件仅一份。
- 六处通过 `<span class="app-ic">` 消费，`width/height:1em` 自适应槽位字号。
- 换图时替换 favicon PNG 64²、apple-touch-icon PNG 180²、母图 WebP 256² 三段 base64；六处标记无需改动。
- 不得新增 `assets/` 真实图标文件、`og:image` 或外部图标链接。

### 主题与偏好

- `nikki_theme`：`light/dark/auto`；`light` 态不设 `data-theme`，dark 态设 `html[data-theme="dark"]`。
- `nikki_look`：`neutral/color/plain`，落点 `html[data-look]`。
- `nikki_lp_theme`：`slim/spectrum/energy/deep`，落点 `.lp-root.lp-theme-*`。
- `nikki_role`：`user/dev`。
- `nikki_lang`：`zh/en/fr/es/ru/ar`；判定链为 `__i18nPin > ?lang= > localStorage.nikki_lang > navigator.languages > zh`。
- `__i18nPin` 仅供探针确定性钉住语言。

### landing 色彩与布局作用域

- `energy/deep` 会把 landing 底刷成暗底。新板块文字与表面必须走 `.lp-root` 已翻转的 `--tx/--mut/--bd/--card` 或 landing 墨口 token。
- 不得在 `.lp-root` 上翻 `--card/--ac/--ac-soft`；`#lp-nav` 与 `#look-menu` 在 `.lp-root` 之外，需要各自单点覆写。
- `plain` 态下 `.lp-theme-*` 类仍挂在 `.lp-root`，暗底适配规则必须排除 `plain`。
- R53 首页节奏只作用于 `body[data-view="landing"] #app .lp-root:has(.lpx-stats)`；二级页走 `.pg-*`，不命中该作用域。

### 常驻导航与下载

- `#lp-nav` = `.lp-brand` + `.lp-links`（`.lp-routes` 四条产品路由 + `.lp-actions` 三个主动作）+ `.lp-gh`。
- 三个主动作不得加 `.lp-nav-link`，避免被 `syncNav()` 当作路由项。
- 网盘行在 `lpView()` 与 `pgDownloadView()` 两处重复；更换链接/提取码必须同步修改两处。

## 响应式断点

| 断点 | 源码行为 |
|---|---|
| `1101–1365px` | 开发者文档单列；桌面 TOC 隐藏，移动 TOC 显示 |
| `1024–1279px` | 侧栏宽 246px，`#app` 左留白 288px |
| `961–1023px` | 侧栏宽 230px，`#app` 左留白 262px |
| `768–1023px` | 文档单列/TOC 移动化；封面 2 列；触控目标与内边距调整 |
| `≤1279px` | landing 导航链接 gap 22px |
| `≤1100px` | 开发者文档单列；桌面 TOC 隐藏，移动 TOC 显示 |
| `≤960px` | 侧栏改抽屉；封面/卡片网格 2 列；主内容内边距收紧 |
| `769–900px` | landing 配色色点收起为折叠圆钮 |
| `≤900px` | landing 配色色点隐藏 |
| `≤768px` | landing hero/下载面板收紧；该档无 landing 配色入口 |
| `≤767px` | 顶栏/主内容移动端压缩；R37 首项跨列复位；外观按钮只显示图标 |
| `≤640px` | landing 统计/卡片网格单列；页脚两列且末栏通栏；隐藏重复下载按钮；导航主动作按内容宽度 |
| `≤600px` | 封面网格与骨架单列 |
| `≤560px` | 顶栏/导航紧凑，骨架单列，导航字号 12.5px |
| `≤520px` | 页脚 ICP 备案号换行 |
| `≤480px` | 关于板块窄屏压缩 |
| `≤400px` | 导航 gap 4px、品牌 basis 104px；语言/外观悬浮按钮缩小 |
| `≥641px` | 导航主动作等分布局基线；主页页脚五列 |
| `≥961px` | landing 大屏导航/hero 留白 |
| `≥1440px` | R37 封面 4 列；正文/内容宽度升档 |
| `≥1920px` | 超宽屏宽度、字号、间距升档 |
| `max-height:720px` | landing 首屏与页脚留白压缩 |
| `prefers-reduced-motion` | 全局禁用或缩短动画 |
| `prefers-reduced-transparency` | 玻璃层降级 |
| `pointer:coarse` / `hover:hover` | 触屏与精确指针分支 |

以上区间规则会叠加生效，不是互斥选项。

审计视口：现有自动探针覆盖 390 / 768 / 1440 / 1920 / 2560px；R51/R54 另覆盖 360 / 640 / 641 / 850px；R60 覆盖 360 / 390 / 640 / 641 / 768 / 850 / 1440 / 1920 / 2560px。源码断点边界还包括 520 / 900 / 960 / 1023 / 1100 / 1279 / 1365px，未自动覆盖项如需验收应手动或补探针，不宣称已自动覆盖。

## 注释对与安全回滚

- 活动 CSS/JS 层尽量按 `RNN:BEGIN/END` 注释对组织，可独立回滚。
- 非纯追加项必须保留逐字还原说明：R37 两处底色令牌、R43 六处图标、R44 下载卡单行替换、R54 `LP-NAV` 两个包裹 `div`、R60 页脚三处结构/样式替换。
- R60 回滚：`lpFooterView(expanded=false)` 恢复为无参数的三栏函数，`lpView()` 移除 `lpFooterView(true)` 的 `true`，`pgShell()` 继续使用默认三栏；删除新增三条链接、推荐/鸣谢两栏及九个 `foot.*` 键；landing `.lp-footnav` 恢复 `width:min(880px,100%);grid-template-columns:repeat(3,minmax(0,1fr))`，条目选择器恢复为 `a` 与 `a+a` 且移除共享颜色/换行声明；Noto 子集恢复 R59 的 1460 码位载荷；重建 i18n 与 `site/`。
- R47–R50 为载荷型改动，无独立注释对；当前截图已是无损 WebP。
- 当前工作树没有正式整文件快照目录；`.i18n-tmp/` 是被忽略的一次性工作区，不作为回滚依据。
- 禁止使用“删除 `site/` 与 `perf/`”作为回滚方案；`perf/` 当前包含 i18n 与建站工具链。

## 验证状态与已知限制

- `python perf/tools/build_i18n.py --check` 当前通过：370 键，MKT 283 / BI 87。
- R60：`r60_footer_check.py` 单文件源与 `site/` 各 289 PASS / 0 FAIL（含五个产品二级页原三栏回归）；24 个 inline script `node --check` 通过；Edge 157.0.4341.42 HTTP 实测桌面五列、移动两列且末栏通栏，console/pageerror/requestfailed 为 0；四个新增出站链接均返回 200；原件与剥离数据/字体载荷的结构副本 html5lib strict 均为 0 错误（25MB 原件未上传在线 W3C Nu）。
- 最新实测（2026-12-02，含百度统计例外与两周年庆入口）：r37 **35 PASS / 0 FAIL / 1 NOT-RUN**（新增 S5d 外部脚本钉子；landing `bodyTextLen` 基线 716 → **722**，已在 `tests/r37-baseline.json` 更新，旧值留在 `tests/r37-baseline.pre-r60.json`）；r38 **33 PASS / 1 FAIL（U5 菜单滚动关闭）/ 1 NOT-RUN**——该 U5 为既有失败，`git stash` 掉相关改动后同样复现；r42 39/0；r43 25/0/1；r45 72/0；r60 289/0；r51 NOT-RUN（Python 3.12 无 `newline=` 参数）。
- 两周年庆入口实测（Chromium，2026-12-02）：`site/index.html` 与仓库根单文件源点「进入两周年庆」均跳到 `anniversary.html` / `site/anniversary.html`，落地标题「祝苏暖暖生日快乐」，console/pageerror 均为 0；HTTP 与 `file://` 两种打开方式都验证过。该页唯一外部请求是它自带的 favicon `data:`，无第三方资源。
- r39 T8 为既有失败（会话备份同样复现），T13 通过；r51 当前 Python 3.12 环境为 NOT-RUN，不得概括为“全部通过”。
- 4 个 `.mjs` 写死 `C:/Users/henji/.../playwright`，不可直接移植；本次只记录限制，不修代码。
- `extract_shots.py` / `convert_shots.py` / `build_lossless.py` 是历史 PNG→WebP 基线工具，不能直接处理当前 WebP 源。
- 当前机器 Python 3.12；r51 的 `Path.read_text(newline=...)` 需 3.13+，3.12 不可直跑，仓库内没有兼容包装。
- R60 浏览器实测仅覆盖 Edge 157.0.4341.42；Chrome、Firefox、真实 Safari/iOS 未实测，不宣称已验证。
- `≤768px` 无 landing 配色入口；极窄屏产品路由在 `.lp-routes` 内横滑。

## 文档清单与维护口径

| 文件 | 定位 | 维护口径 |
|---|---|---|
| `AGENTS.md` | 当前约束、源码导航、路由、断点、回滚、验证状态 | 架构或契约变化时同步当前状态，不追加逐轮报告 |
| `README.md` | 项目入口、运行、测试、构建、体积、授权 | 数值实测，命令与当前工具链一致 |
| `CHANGELOG.md` | 基线 / 版本变化 | 只记录可验证的 R 基线变化，不追加逐轮报告 |
| `CONTRIBUTING.md` | 贡献流程 | 与 AGENTS.md 当前约定同步 |
| `SECURITY.md` | 安全披露 | 资源模型或部署边界变化时同步 |
| `CODE_OF_CONDUCT.md` | 行为准则 | 极少变动 |
| `locales/README.md` | i18n 编辑流程 | 键表/语种范围变化时同步 |
| `site/README.md` | 多文件版部署 | 重建后同步体积与产物 |
| `.github/ISSUE_TEMPLATE/*.md`、`.github/PULL_REQUEST_TEMPLATE.md` | GitHub 协作模板 | 探针、契约或维护口径变化时同步 |

新增文档门槛：临时计划、轮次报告、一次性取证脚本产物不入库；需要留证的结论写入当前文档或 `perf/reports/`。`CHANGELOG.md` 用于记录固定 R 编号的基线变化。
