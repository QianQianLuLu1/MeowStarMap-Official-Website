# R74 交互动效

## 使用和维护

主站从 [Meow Star Map 官网.html](../../Meow%20Star%20Map%20官网.html) 构建。动效样式在 `R74:BEGIN` 区块，主控制器在 `R74-MOTION`。修改单文件后运行 `python -B perf/tools/build_site.py`。静态问答样式由该脚本的 `faq_page_html` 生成。[周年庆页](../../site/anniversary.html) 独立维护。

主站内嵌 GSAP 3.13.0 核心和 [morphdom 2.7.8](https://github.com/patrick-steele-idem/morphdom) 的 UMD 发行文件。前者编排首页开场，后者按键更新演示区。原许可证随脚本保留。无 CDN、额外构建依赖或新的图片请求。浏览器原生 Web Animations API 负责可打断的局部动画。缺少动画能力时直接显示终态，缺少 morphdom 时演示区可以重新生成内容。

## 交互节奏

| 场景 | CSS 变量 | 时长 |
| --- | --- | ---: |
| 按下 | `--motion-press` | 90 ms |
| 反馈、切换状态 | `--motion-state` | 160 ms |
| 退出 | `--motion-exit` | 180 ms |
| 打开、复位 | `--motion-enter` | 230 ms |
| 跨页标题、移动抽屉 | `--motion-route` | 280 ms |
| 图库布局 | `--motion-move` | 360 ms |
| 放大截图 | `--motion-zoom` | 410 ms |

- 主站样式与脚本共用 `--motion-ease` 和 `--motion-settle`。控件先写入语义和最终状态，再从当前画面过渡。替换动画时释放旧实例。按键和触摸目标在首帧即可使用。
- `R74-VIEW` 区分初访、切页、切换语言与同页锚点。首次进入首页有一次短开场，指针或键盘操作可以提前结束。长文档仅过渡标题。常驻导航保留同一组节点。切换语言前先记录展开状态与阅读位置，切换书写方向时也能回到原条目。连续切换语言时只应用最后一次选择。用键盘选定语言后，焦点回到触发按钮，页面保持原阅读位置。
- `tourActivate` 更新当前演示区。同一张照片以 `data-photo` 对应，时间线改组也复用原图。先记录可见位置与裁切，再更新布局并反向补偿位移和等比缩放。筛掉的照片短暂保留为不可交互的副本。控件焦点和读屏内容始终以新状态为准。
- 截图使用原生 `dialog`，原图解码前保留缩略图。关闭时重新测量来源位置。菜单和抽屉使用 `R74-SPATIAL-UI`，退出时面板立即停止接收点击和焦点。手指横向拖动可收起，纵向滚动与双指缩放交给浏览器。横滑结束后可立即点按下一枚按钮，取消手势恢复原状态。低动效保留横滑关闭，面板在手势期间保持静止。
- FAQ、功能说明和移动目录使用原生 `details`。支持 `::details-content` 与固有尺寸插值的浏览器会过渡高度。直接打开答案和查找正文即时可用。开发者工作区保留筛选焦点，流程图按钮和按键有短过渡，拖动和捏合直接跟手。
- 首屏和图片占位只做三次短暂的明暗变化。部署版首次请求开发文档时保留导航，快速返回时省略加载提示。失败可就地重试，保留深链和键盘位置。回包仅在仍处于工作区时更新正文。
- 系统启用减少动态效果、页面隐藏或打印时清理临时变换。恢复偏好后只响应新操作。保留用户主动启用的背景流光，低动效时使用静态背景。减少透明度、强制配色、深色和 RTL 沿用原有适配。

## 周年庆

默认开场、卡片、剧情、音频资源和许愿流程保留。开启减少动态效果仍需点击进入，开场播放中切换偏好会直接进入蛋糕场景。3D 与 2D 两种模式均在交互、视口或语言变化时按需重绘。恢复正常偏好后继续实时绘制。信件支持 Tab、Shift+Tab、Esc 和返回原按钮。音乐与语言菜单在 Shadow DOM 中使用同一组时长变量。动效偏好变化时，菜单组件会更新状态并结束当前过渡。

## 验证

在仓库根目录运行。浏览器测试使用 Node.js 22 及本地 Chromium，必要时通过 `CHROME` 指定路径。

```powershell
python -B perf/tools/build_content.py --check
python -B perf/tools/build_i18n.py --check
python -B perf/tools/build_site.py
node --test tests/robots_sitemap_check.mjs tests/ai_faq_check.mjs
$env:CHROME = node --input-type=module -e "import { CHROME } from './tests/browser_session.mjs'; console.log(CHROME)"
node tests/motion_check.mjs --target site --full-intro
node tests/motion_check.mjs --target single
foreach ($target in "site", "single") {
    node tests/persistent_nav_check.mjs --target $target
    node tests/look_menu_glass_check.mjs --target $target
    node tests/mermaid_render_check.mjs --target $target
}
node tests/motion_check.mjs --target site --standalone-only --webgl --full-intro
node perf/tools/test_i18n.mjs
```

`--webgl` 使用 Chromium 的软件 WebGL 路径，仅用于本地测试。`--full-intro` 会额外按原速播放一次完整开场，验证解锁后能正常许愿。静态 FAQ 和周年庆仅随部署版测试。测试覆盖 DOM 身份、动画取消和落位、深链、菜单切换、焦点、触摸、偏好变化与绘制次数。桌面 Chromium 的移动视口和触摸模拟不能替代真机帧率、触感与浏览器兼容性验收。

## R74 本地验收记录

| 验证内容 | 结果 |
| --- | --- |
| 部署版动效（含 `--full-intro`）与单文件动效 | 55 / 55 与 42 / 42 |
| 软件 WebGL 与独立页（含 `--full-intro`） | 10 / 10 |
| 两个版本的导航导览、外观菜单和流程图 | 225 / 225、50 / 50、64 / 64 |
| 六语首帧、切换、回退和布局 | 332 / 332 |
| 静态问答、站点地图和抓取规则 | 27 / 27 |
| 本机 HTTP 补测，Playwright WebKit 和 Firefox | 共 42 / 42 |

各套件独立计数，部分用例跨版本重复。补测覆盖截图、布局中断、FAQ 键盘、跨语言焦点与阅读位置、移动菜单、文档抽屉、周年庆信件和低动效许愿。桌面与窄屏各连续切换 48 次图库布局，停稳后没有残留动画与临时节点。隔离重建得到的 87 个生成文件逐字节一致。资源大小见[部署说明](../../site/README.md)。

通用视觉模板仍有 62 条发现。其中 19 条把哈希路由按静态锚点检查。首页 21 个内部入口对应的 13 个目标在两个视口均可到达。其余提示涉及品牌和版式、整屏高度、错落照片排列、旋转图片尺寸及地图图例等。已核对实际画面，保留现有产品设计。性能检查未发现请求失败，首屏字体约 235 KiB，设备负载会影响本机计时。
