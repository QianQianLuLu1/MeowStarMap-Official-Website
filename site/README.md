# Meow Star Map 官网部署版

在仓库根目录运行 `python perf/tools/build_site.py` 后，将本目录整体部署至静态站点。官网默认使用[AtomGit 发布页](https://atomgit.com/gcw_UrA9sdDn/MeowStarMap/releases)。下载菜单及 `#/download` 提供迅雷、百度和移动云盘作为备用入口。

## 预览与构建

在仓库根目录运行以下命令，访问 [本机预览](http://localhost:8080/) 或 [交互导览](http://localhost:8080/#/features)。本地预览和直接打开本地文件时跳过百度统计。

```bash
python -m http.server 8080 --directory site
```

单独分发或离线查看时可直接打开仓库根目录的 `Meow Star Map 官网.html`。单文件版内嵌字体、图片、词典、开发文档和 Mermaid。部署版的本地字体由浏览器按需加载，预览时建议使用 HTTP。

- 修改 `content/` 后先运行 `python perf/tools/build_content.py --write`。新增中文键时，按[翻译流程](../locales/README.md)同步词典。
- 修改译文后运行 `python perf/tools/build_i18n.py --write`。最后重建 `site/`。请在源文件维护内容，构建时会覆盖生成文件。
- `anniversary.html`、本说明和 `.nojekyll` 独立维护。构建时会把单文件版中的周年庆入口改写为相对路径。

## 资源大小

R74 的 `index.html` 与 `assets/site.css` 共 **773,528 B（0.74 MiB）**，两者分别使用 gzip -9 后合计 **257,034 B**，比 R73 减少 22,144 B（7.93%）。此项只统计 HTML 与 CSS。下表的资源组大小是全部文件合计。浏览器按语言、屏幕尺寸、字形和当前路由选取所需文件。

| 路径 | 原始大小 B | gzip -9 B | 用途与加载时机 |
| --- | ---: | ---: | --- |
| `index.html` | 466,469 | 172,576 | 首页文档，含导航、导览逻辑、中文文案和 FAQ |
| `assets/site.css` | 307,059 | 84,458 | 全站样式和图标，可独立缓存 |
| `assets/fonts/*.woff2`（4 个文件） | 507,200 | — | 按页面字形请求 Inter 和 Noto Sans SC 子集 |
| `assets/tour/*.webp`（17 个文件） | 925,230 | — | 首屏优先加载画廊截图及应用图标，其余按需取图 |
| `data/i18n.en.js` | 28,854 | 10,458 | 英文界面和工作区的英文回退 |
| `data/i18n.fr.js` | 26,732 | 9,542 | 法语界面 |
| `data/i18n.es.js` | 25,875 | 9,191 | 西班牙语界面 |
| `data/i18n.ru.js` | 38,106 | 11,010 | 俄语界面 |
| `data/i18n.ar.js` | 33,553 | 10,092 | 阿拉伯语界面 |
| `data/dev-docs.js` | 91,383 | 32,903 | 首次进入开发者工作区 |
| `assets/mermaid.min.js` | 2,757,867 | 790,164 | 首次打开含流程图的文档 doc004、doc005 或 doc006 |
| `faq.html` | 75,225 | 21,294 | 独立访问的静态问答页，含依据与结构化数据 |
| `llms.txt` | 11,979 | 4,765 | 产品定位、版本边界、插件清单及问答链接 |
| `assets/about-wx.jpg` | 238,007 | — | 展开关于板块的微信弹窗 |
| `data/tutorial.js` | 66,743 | 17,015 | 历史教程，入口已下架 |
| `data/i18n.tut-en.js` | 48,121 | 14,133 | 历史教程英文包 |
| `assets/shots/*.webp`（48 个文件） | 15,991,294 | — | 历史教程截图，不在导览中请求 |
| `anniversary.html` | 8,145,920 | 5,718,814 | 独立周年庆页面，手工维护 |

- 中文首页跳过外语包。英文只取 `en`，法、西、俄、阿另取当前语言包。打开语言菜单时预取其他词典。
- 3.0 导览共 8 张主图与 9 个缩小版本。普通浏览通过 `srcset` 和 `sizes` 选图，放大界面截图时读取完整版本。素材来源和隐私核对见 [R73 功能核对表](../docs/plans/R73-product-tour.md)。
- 站点根目录的 `robots.txt`、`sitemap.xml`、`faq.html` 和 `llms.txt` 随构建更新。主页面的 canonical、Open Graph、JSON-LD 和无脚本摘要与 FAQ 共用产品资料。

[交互动效与验证步骤](../docs/plans/R74-motion.md)涵盖两个版本的键盘、触摸、低动效和连续操作回归。周年庆页在同一目录手工维护，构建不会覆盖。

## 部署检查

1. 为 HTML、CSS、JS 和文本文件开启 gzip 或 Brotli。确保 WebP 和 WOFF2 的 MIME 分别是 `image/webp` 和 `font/woff2`。保留 [字体许可证](assets/fonts/OFL.txt)。
2. 静态文件名没有内容哈希。更新时让 `index.html`、样式、图片、字体和 `data/` 同步生效，使用 ETag 或 Last-Modified 配合缓存重验证，避免读到前一版的资源。
3. 从站点首页验证 AtomGit、三条网盘、周年庆入口和 `#/features@versions`。检查 FAQ 与开发者文档能独立打开，首次进入流程图文档时再请求 Mermaid。
