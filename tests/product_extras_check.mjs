#!/usr/bin/env node
/** R75 交互导览。node tests/product_extras_check.mjs --target site|single */
import { BASE_URL, closeBrowser, evaluate, goto, launch, send, target, viewport, waitRoute } from "./browser_session.mjs";

let passed = 0, failed = 0;

// 通过页面控件操作随站示例，避免直接写 tourState 而遗漏按钮或事件绑定问题。
function controls() {
  const all = selector => [...document.querySelectorAll(selector)];
  const get = selector => {
    const element = document.querySelector(selector);
    if (!element) throw Error("缺少 " + selector);
    return element;
  };
  const expect = (ok, message) => { if (!ok) throw Error(message); };
  const pick = (key, value) => get('[data-tour="' + key + '"][data-value="' + value + '"]').click();
  const input = (selector, value, event = "input") => {
    const field = get(selector);
    field.value = value;
    field.dispatchEvent(new Event(event, { bubbles: true }));
  };
  const slide = (name, value) => input('[data-p75-range="' + name + '"]', value);
  const distinct = (key, values, selector) => {
    const results = values.map(value => {
      pick(key, value);
      return get(selector).textContent.trim();
    });
    expect(!results.includes("") && new Set(results).size === values.length, key + " 说明区未更新");
  };
  return { all, get, expect, pick, input, slide, distinct };
}

async function check(name, fn, ...args) {
  try {
    await evaluate("(async () => { await (" + fn + ")((" + controls + ")(),..." + JSON.stringify(args) +
      "); if (window.__pageErrors.length) throw Error(window.__pageErrors.join(' / ')); })()");
    console.log("PASS", name);
    passed++;
  } catch (err) {
    console.error("FAIL", name, err.message.slice(0, 550));
    failed++;
  }
}

// 站点用哈希路由导航。逐个点击首页入口，既看 URL，也看实际渲染的目标和章节。
async function landingRoutes() {
  const selector = ':is(#lp-nav, #app) a[href^="#/"]';
  const links = await evaluate("Array.from(document.querySelectorAll(" + JSON.stringify(selector) + "), a => a.hash)");
  if (!links.length) throw Error("首页缺少站内入口");
  for (const [index, hash] of links.entries()) {
    await evaluate("document.querySelectorAll(" + JSON.stringify(selector) + ")[" + index + "].click()");
    await waitRoute(hash);
    const anchor = hash.split("@")[1];
    if (anchor) {
      const visible = await evaluate("(() => { const el = document.getElementById(" + JSON.stringify(anchor) +
        "); return el && el.getBoundingClientRect().top < innerHeight && el.getBoundingClientRect().bottom > 52; })()");
      if (!visible) throw Error("未滚动至章节 " + hash);
    }
    if (hash !== "#/") await goto("#/");
  }
  console.log("PASS 首页 " + links.length + " 个导航、正文与页脚入口在浏览器中可达");
  passed++;
}

async function gallery() {
  await check("账号、套装和最低星级叠加，空结果可重置", ({ get, all, expect, pick, input }) => {
    const filter = (key, v) => input("[data-g75-select=" + key + "]", v, "change");
    filter("gAccount", "A");
    filter("gOutfit", "II");
    expect(all(".tour-tile").length === 1 && get(".tour-tile").dataset.photo === "prism", "筛选结果应只有 prism");
    filter("gRating", 5);
    get(".tour-empty");
    pick("gReset", "reset");
    expect(all(".tour-tile").length === 4, "重置后没有恢复四张照片");
  });
  await check("选片联动参数、命名模板、重名编号和插件信息卡", ({ get, expect, pick, input }) => {
    pick("photo", "prism");
    pick("gGroup", "camera");
    expect(get(".tour-decode dl").textContent.includes("35 mm"), "未联动示例焦距");
    pick("file", "rename");
    input("#g75-template", "{date}_{name}{ext}");
    const name = get(".g75-export output").textContent;
    expect(/^20261218_.+\.jpg$/.test(name), name);
    pick("gConflict", "toggle");
    expect(get(".g75-export output").textContent === name.replace(".jpg", " (1).jpg"), "文件重名未编号");
    pick("group", "create");
    pick("plugin", "nikki.decoder");
    expect(get(".tour-output .art-prism") && get(".tour-output").textContent.includes("35 mm"), "插件参数未同步");
  });
  await check("五组参数、低清副本回退和归档版本对照", ({ get, all, pick, expect, distinct }) => {
    distinct("gGroup", ["location", "time", "camera", "motion", "exif"], ".tour-decode dl");
    pick("source", "low");
    get(".g75-recover");
    pick("gMatch", "toggle");
    get(".tour-decode .tour-missing");
    expect(!all(".tour-decode dd").length, "原片缺失时仍显示拍摄数据");
    pick("source", "original");
    distinct("gDiff", ["codes", "photo", "archive"], ".g75-compare");
    expect(get(".g75-compare").textContent.includes("ParamBox"), "缺少开发中的归档能力");
  });
  await check("录屏示意拖动至末尾，删除和移除导入源结果可区分", ({ get, expect, input, pick }) => {
    input(".g75-clip input[type=range]", 12);
    get(".g75-monitor .art-spark");
    expect(get(".g75-monitor bdi").textContent.startsWith("00:12"), "录屏进度未同步");
    const results = new Set();
    for (const mode of ["trash", "hide"]) {
      pick("file", mode);
      for (const action of ["empty", "return"]) {
        pick("gBin", action);
        results.add(get(".g75-outcome .tour-flow").textContent);
      }
    }
    expect(results.size === 4, "回收与隐藏示意没有区分四种路径");
  });
}

async function plugins() {
  await check("市场版报告月份、封面、查重和写星预览均可切换", ({ get, all, pick, slide, expect }) => {
    pick("p75Channel", "market");
    pick("group", "record");
    pick("plugin", "nikki.report");
    slide("month", 4);
    expect(all(".tour-bars i")[3].classList.contains("active"), "趋势图未高亮所选月份");
    pick("p75Report", "cover");
    get(".p75-cover .art-prism");
    pick("group", "organize");
    pick("keep", "right");
    const before = get(".tour-dedupe").textContent;
    pick("p75Bin", "toggle");
    expect(get(".tour-dedupe").textContent !== before, "回收预览没有变化");
    pick("p75Bin", "toggle");
    expect(get(".tour-dedupe").textContent === before, "撤销后未恢复");
    pick("plugin", "flashgaze");
    pick("p75Stars", "toggle");
    expect(all(".p75-score b svg").length > 0, "未显示星级");
  });
  await check("独立包和参考插件不计入市场，不提供虚假下载", ({ get, all, pick, expect }) => {
    const site = JSON.parse(get("#faq-data").textContent).site;
    expect(site.marketPlugins.length === 13 && site.extraPlugins.length === 4, "市场与其他渠道数量不符");
    pick("p75Channel", "extra");
    expect(all(".tour-choice [data-tour=p75Extra]").length === 4, "独立包缺少入口");
    for (const plugin of site.extraPlugins) {
      pick("p75Extra", plugin.id);
      const copy = get(".tour-plugin-copy");
      expect(get(".tour-id").textContent === plugin.id && copy.textContent.includes("v" + plugin.version), plugin.id);
      expect([...copy.querySelectorAll("a")].every(a => a.getAttribute("href").startsWith("#/")), "非市场条目含外部链接");
      if (plugin.requires200) expect(/200.*3\.0\.0/.test(get(".p75-limit").textContent), "缺少容量条件");
    }
  });
  await check("编辑器对比滑杆、人像选区、海报、混剪播放头和暂存恢复", ({ get, all, pick, expect, slide }) => {
    pick("p75Extra", "meow.editor");
    pick("p75Edit", "tone");
    slide("split", 27);
    pick("p75Effect", "ink");
    expect(get(".p75-compare.p75-ink").style.getPropertyValue("--cut") === "27%", "切换效果后对比位置丢失");
    pick("p75Edit", "portrait");
    pick("p75Zone", "eyes");
    get(".p75-portrait .zone-eyes");
    pick("p75Edit", "poster");
    pick("p75Poster", "diptych");
    get(".p75-diptych .art-prism");
    pick("p75Edit", "film");
    const captions = [0, 4, 9].map(t => {
      slide("head", t);
      const visible = all(".p75-screen > span:not([hidden])");
      expect(visible.length === 1, "混剪预览同时显示多帧");
      return visible[0].textContent;
    });
    expect(new Set(captions).size === 3, "字幕没有跟随时间变化");
    pick("p75Edit", "draft");
    pick("p75Draft", "toggle");
    get(".p75-draft.loaded");
  });
  await check("独立评分入选线、局域网配对撤销和跨网重连", ({ all, get, pick, expect, slide, distinct }) => {
    pick("p75Extra", "flashgaze");
    for (const [limit, count] of [[0, 4], [80, 2], [100, 0]]) {
      slide("threshold", limit);
      expect(all(".p75-contact .in").length === count, "入选数错误 " + limit);
    }
    for (const id of ["local.damiaocamera", "nikkisync.companion"]) {
      pick("p75Extra", id);
      distinct("p75Sync", ["pairing", "linked", "revoke"], ".p75-pairing");
      expect(!all(".phone .tour-photo").length, "撤销后仍向设备展示图片");
    }
    pick("p75Channel", "market");
    pick("group", "share");
    pick("plugin", "meowstarmap.share");
    pick("p75Send", "known");
    get(".phone .art-prism");
  });
}

async function responsive() {
  for (const [width, lang] of [[320, "fr"], [390, "zh"], [768, "es"], [820, "ar"], [1024, "ru"], [1440, "en"]]) {
    await viewport(width, 900);
    const hash = "#/features@plugins";
    await send("Page.navigate", { url: BASE_URL + "?lang=" + lang + hash });
    await waitRoute(hash);
    await check(width + "px · " + lang + " 编辑器各面板可操作且无横向裁切", async ({ get, all, pick, expect }, locale) => {
      await document.fonts.ready;
      expect(document.documentElement.dataset.lang === locale, "界面语言未切换");
      pick("p75Channel", "extra");
      pick("p75Extra", "meow.editor");
      for (const mode of ["tone", "portrait", "poster", "film", "draft"]) {
        pick("p75Edit", mode);
        const bad = all(".tour-market,.tour-output,.p75-stage,.p75-workbench .tour-options")
          .filter(el => el.scrollWidth > el.clientWidth + 2 || el.clientWidth === 0);
        expect(!bad.length, mode + " 溢出 " + bad.map(n => n.className + " " + n.clientWidth + "/" + n.scrollWidth));
        expect(get(".p75-stage").clientHeight > 100, mode + " 预览区域塌陷");
      }
    }, lang);
  }
}

try {
  await launch();
  await send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: "reduce" }] });
  await viewport(1440, 900);
  await goto("#/");
  await check("首屏三幅截图可切换且能离线解码", async ({ get, expect, pick }, single) => {
    for (const key of ["selection", "camera", "gallery"]) {
      pick("screen", key);
      const image = get('.tour-hero [data-enlarge="' + key + '"] img');
      await image.decode();
      expect(image.naturalWidth > 0 && (!single || image.currentSrc.startsWith("data:")), "截图不可用 " + key);
    }
  }, target === "single");
  await landingRoutes();
  await goto("#/features");
  await gallery();
  await plugins();
  await check("外观示例切换四档动效与点触光感，尊重系统低动效偏好", ({ get, expect, pick, distinct }) => {
    const before = document.documentElement.dataset.theme;
    distinct("pace", ["auto", "full", "reduced", "off"], ".tour-glass span b");
    const toggle = () => get(".r75-touch").getAttribute("aria-checked");
    const initial = toggle();
    pick("glint", "toggle");
    expect(toggle() !== initial, "点触光感开关没有变化");
    pick("glint", "toggle");
    pick("pace", "full");
    pick("tryMotion", "play");
    expect(!get(".tour-glass").getAnimations({ subtree: true }).length, "系统低动效下仍播放预览");
    expect(toggle() === initial && document.documentElement.dataset.theme === before, "外观预览改变了官网设置");
  });
  await check("安装场景、版本时间线、三项容量的数值和比例", ({ all, expect, distinct }) => {
    distinct("wizard", ["install", "upgrade", "update", "remove"], ".r75-explain p");
    distinct("release", ["beta", "stable", "dev", "planned"], ".r75-release p");
    const limits = all(".tour-limits>div").map(row => [...row.querySelectorAll(":scope>span")].map(cell => {
      const value = parseInt(cell.querySelector("bdi").textContent);
      expect(parseFloat(cell.querySelector("i").style.getPropertyValue("--amount")) === value / 2, cell.textContent);
      return value;
    }));
    expect(JSON.stringify(limits) === "[[20,20,100],[200,200,200]]", "容量与版本不匹配 " + JSON.stringify(limits));
  });
  await goto("#/download/start");
  await check("首次下载、安装、扫描的配图和操作入口同步切换", ({ get, pick, expect }) => {
    for (const [step, image, route] of [
      ["download", "setup", "#/download"], ["install", "options", "#/features@setup"], ["scan", "gallery", "#/features@import"]
    ]) {
      pick("first", step);
      expect(get(".r75-art [data-enlarge]").dataset.enlarge === image, "步骤配图不符 " + step);
      expect(get(".r75-explain a").hash === route, "步骤链接不符 " + step);
    }
  });
  await goto("#/dev/d-host/doc012");
  await check("宿主文档的七个插槽、十三项权限和两个累计上传阈值", ({ all, get, pick, expect }) => {
    const slots = all(".r75-slots button").map(button => button.dataset.value);
    expect(new Set(slots).size === 7, "插槽数有误");
    for (const id of slots) {
      pick("slot", id);
      expect(get(".r75-slots code").textContent === id, "插槽未切换 " + id);
    }
    const permissions = ["media", "files", "network", "handlers", "identity"].flatMap(key => {
      pick("permission", key);
      return all(".tour-api code").map(item => item.textContent);
    });
    expect(new Set(permissions).size === 13, "权限未完整覆盖");
    expect(all(".r75-meter").length === 2, "缺少上传阈值图");
  });
  await responsive();
} finally {
  await closeBrowser();
}
console.log("R75", target, "PASS", passed, "FAIL", failed);
if (failed) process.exitCode = 1;
