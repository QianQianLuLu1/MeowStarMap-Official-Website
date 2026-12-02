# site/ — Meow Star Map 多文件版站点

`perf/tools/build_site.py` 从根目录的 `Meow Star Map 官网.html`（无损 WebP + 六语词典版）生成。
用于**线上部署**：落地页只加载约 1.38 MiB 的 shell（`index.html` + `assets/site.css`），教程图片与开发者文档按需加载。

> 根目录的单文件版仍保留为「离线双击」交付形态；`site/` 是同一份站点的网络优化版。

## 体积（Windows CRLF 工作树实测，2026-11-28）

| 文件 | 原始 | gzip -9 | brotli q11 | 加载时机 |
|---|---|---|---|---|
| `index.html` | 556,307 B（543.3 KiB） | 189,960 | 163,865 | 首屏阻塞 |
| `assets/site.css` | 906,614 B（885.4 KiB） | 575,024 | 552,068 | 首屏阻塞（与 index 并行，可独立缓存） |
| `data/tutorial.js` | 66,743 B（65.2 KiB） | 17,015 | 14,367 | 教程路由（空闲/悬停时预取） |
| `data/dev-docs.js` | 2,095,892 B（2.00 MiB） | 480,742 | 331,093 | 首次进入 `#/dev` |
| `assets/shots/*.webp`（48 张） | 15,991,294 B | — | — | 每页 1–3 张，`loading="lazy"` |
| `assets/about-wx.jpg` | 238,007 B（232.4 KiB） | 199,337 | 194,831 | 打开「关于 → 微信」时懒加载 |

首屏阻塞（本地 HTTP、无压缩）：`index.html` + `assets/site.css` = **1,462,921 B（1.40 MiB）**；
若计入空闲预取的 `tutorial.js`，首屏窗口合计 **1,529,664 B（1.46 MiB）**。
原单文件版是 **25,261,876 B（24.09 MiB）**，与含预取口径相差约 **17×**。
单文件版压缩后 gzip-9 为 17,632,604 B、brotli q11 为 17,191,102 B（base64 + WebP 熵高，收益有限）。

## 运行

HTTP（推荐，方便开压缩与缓存）：

```bash
cd site
python -m http.server 8080
# http://localhost:8080/
```

`file://` 也可直接双击 `index.html`：字体与图标内联，教程/开发者数据用 classic script
加载，不触发 CORS。

## 部署建议

- 开 gzip 或 brotli：首屏阻塞 1,462,921 B → gzip-9 764,984 B（约 0.73 MiB）/ brotli q11 715,933 B（约 0.68 MiB）；`dev-docs.js` 2,095,892 B → 480,742 / 331,093 B。
- 缓存：`assets/shots/*` 内容随截图更新，`assets/site.css` 内容随样式更新；文件名均未带内容哈希，部署时应让 `index.html` 与 `assets/site.css` 同步失效。`data/*` 建议较短缓存或 `no-cache`。
- 服务器需要能返回 `.webp` 的正确 MIME（`image/webp`）；字体与图标以 `data:` 内联，无独立 `.woff2` 请求。
- `.nojekyll` 已放置：GitHub Pages 部署时不会走 Jekyll 处理。

## 结构

```
site/
  index.html            单页应用 shell（CSS 外链 assets/site.css；JS/字体/图标/六语词典内联）
  assets/site.css       全站样式（字体子集与图标仍以 data: 内联）
  data/tutorial.js      window.__TUT__ = {...}   教程数据（图片为相对路径）
  data/dev-docs.js      window.__DEV__  = {...}  开发者文档
  assets/shots/*.webp   48 张 1400×900 截图（无损 WebP，逐像素等同原 PNG）
  assets/about-wx.jpg   关于板块微信二维码
  anniversary.html      两周年庆独立静态页（手工放置；单文件自包含，已移除原 dist 的 file:// 重定向）
  README.md             本文件
  .nojekyll
```

> `anniversary.html` 是手工放置的独立静态页（8.14 MiB，资产全部内联），**不由** `build_site.py` 生成、也不会被重建覆盖。首页入口按钮在单文件源里写 `site/anniversary.html`（仓库根 `file://` 可直接点），`build_site.py` 在步骤 11.1 把它改写为同级 `anniversary.html`。

在仓库根目录重新生成：`python perf/tools/build_site.py`（数据、CSS、图片、图标、词典均由单文件版重建）。
若改动了译文，**先**跑 `python perf/tools/build_i18n.py --write` 注入单文件，**再**跑本脚本，否则 `site/` 会缺词典。
