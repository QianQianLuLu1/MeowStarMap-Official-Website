#!/usr/bin/env python3
"""R60 主页五栏页脚结构、链接与响应式探针。"""

from __future__ import annotations

import argparse
import pathlib
import sys

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from i18n_pin import pin_browser

WIDTHS = (360, 390, 640, 641, 768, 850, 1440, 1920, 2560)
LANGS = ("zh", "en", "fr", "es", "ru", "ar")
HEADINGS = ["产品", "支持", "资源", "推荐", "鸣谢"]
ITEMS = [
    [("功能总览", "#/features"), ("共鸣录专题", "#/resonance"), ("开始使用", "#/download/start")],
    [("下载与支持", "#/download"), ("隐私与本地数据", "#/privacy"), ("问题反馈", "https://github.com/QianQianLuLu1/MeowStarMap/issues")],
    [("GitHub Releases", "https://github.com/QianQianLuLu1/MeowStarMap/releases"), ("使用教程", "#/tutorial"), ("开发者文档", "#/dev")],
    [("FlashGaze", "https://github.com/QianQianLuLu1/FlashGaze"), ("暖暖照相馆", "https://nikkigallery.vip/"), ("NikkiSync", "https://github.com/ToStardust/NikkiSync")],
    [("篝火计划", None), ("共创计划", None), ("星火计划", None)],
]
LEGACY_ITEMS = [
    [("功能总览", "#/features"), ("共鸣录专题", "#/resonance")],
    [("下载与支持", "#/download"), ("隐私与本地数据", "#/privacy")],
    [("GitHub Releases", "https://github.com/QianQianLuLu1/MeowStarMap/releases"), ("使用教程", "#/tutorial")],
]
SECONDARY_ROUTES = ("#/features", "#/resonance", "#/privacy", "#/download", "#/download/start")

PROBE = """() => {
  const nav = document.querySelector('.lp-footnav');
  const sections = nav ? [...nav.children] : [];
  const rows = sections.map(section => {
    const items = [...section.children].filter(e => e.matches('a,span'));
    const hs = getComputedStyle(section.querySelector('h3'));
    return {
      heading: section.querySelector('h3')?.textContent.trim(),
      items: items.map(e => {
        const s = getComputedStyle(e), r = e.getBoundingClientRect();
        return {tag:e.tagName,text:e.textContent.trim(),href:e.getAttribute('href'),target:e.getAttribute('target'),rel:e.getAttribute('rel'),
          tabindex:e.getAttribute('tabindex'),role:e.getAttribute('role'),cursor:s.cursor,textDecoration:s.textDecoration,
          font:s.fontFamily,fontSize:s.fontSize,fontWeight:s.fontWeight,lineHeight:s.lineHeight,color:s.color,
          display:s.display,alignItems:s.alignItems,minHeight:s.minHeight,marginTop:s.marginTop,marginBottom:s.marginBottom,
          left:r.left,right:r.right,top:r.top,bottom:r.bottom,width:r.width,height:r.height};
      }),
      width:section.getBoundingClientRect().width,height:section.getBoundingClientRect().height,
      headingSize:hs.fontSize,headingWeight:hs.fontWeight
    };
  });
  const s = nav ? getComputedStyle(nav) : null;
  return {rows,columns:s?.gridTemplateColumns.split(' ').length,columnGap:s?.columnGap,
    lastColumn:rows.length ? getComputedStyle(sections.at(-1)).gridColumn : null,
    dir:document.documentElement.dir,docOver:document.documentElement.scrollWidth-document.documentElement.clientWidth};
}"""


class Ledger:
    def __init__(self):
        self.rows = []

    def check(self, name, ok, expected="", actual=""):
        self.rows.append((bool(ok), name, expected, actual))

    def report(self):
        for ok, name, expected, actual in self.rows:
            print(f"[{'PASS' if ok else 'FAIL'}] {name}")
            if not ok:
                print(f"        期望: {expected}\n        实测: {actual}")
        passed = sum(ok for ok, *_ in self.rows)
        failed = len(self.rows) - passed
        print(f"\n合计 {len(self.rows)} 项：PASS {passed} / FAIL {failed}")
        return failed


def settle(page, lang, dark=False):
    page.evaluate("(l) => window.__i18n.set(l, true)", lang)
    page.evaluate("(d) => { if(d) document.documentElement.setAttribute('data-theme','dark'); else document.documentElement.removeAttribute('data-theme'); }", dark)
    page.evaluate("async () => { await document.fonts.ready; }")
    page.wait_for_timeout(50)


def geometry(ledger, data, width, lang, dark=False):
    tag = f"{width}/{lang}/{'dark' if dark else 'light'}"
    ledger.check(f"{tag} 五栏顺序", [r["heading"] for r in data["rows"]] == HEADINGS if lang == "zh" else len(data["rows"]) == 5,
                 HEADINGS if lang == "zh" else "5 栏", [r["heading"] for r in data["rows"]])
    ledger.check(f"{tag} 每栏三条", all(len(r["items"]) == 3 for r in data["rows"]), "每栏 3 条", [len(r["items"]) for r in data["rows"]])
    expected_columns = 5 if width >= 641 else 2
    ledger.check(f"{tag} 响应式列数", data["columns"] == expected_columns, expected_columns, data["columns"])
    ledger.check(f"{tag} 移动端末栏通栏", width >= 641 or data["lastColumn"] == "1 / -1", "1 / -1", data["lastColumn"])
    ledger.check(f"{tag} 页面无横向溢出", data["docOver"] <= 1, "<=1px", data["docOver"])
    if len(data["rows"]) != 5:
        return
    rec, ack = data["rows"][3], data["rows"][4]
    if width >= 641:
        ledger.check(f"{tag} 推荐与鸣谢栏宽一致", abs(rec["width"] - ack["width"]) <= 1, "差<=1px", (rec["width"], ack["width"]))
    else:
        ledger.check(f"{tag} 移动端推荐栏宽与资源栏一致", abs(rec["width"] - data["rows"][2]["width"]) <= 1 and ack["width"] > rec["width"],
                     "推荐=资源 / 鸣谢通栏", (rec["width"], data["rows"][2]["width"], ack["width"]))
    style_keys = ("font", "fontSize", "fontWeight", "lineHeight", "color", "display", "alignItems", "minHeight", "textDecoration")
    differences = [(i, key, rec["items"][i][key], ack["items"][i][key]) for i in range(3) for key in style_keys if rec["items"][i][key] != ack["items"][i][key]]
    ledger.check(f"{tag} 推荐与鸣谢条目样式一致", not differences, "计算样式相同", differences)
    ledger.check(f"{tag} 仅推荐显示指针光标", all(i["cursor"] == "pointer" for i in rec["items"]) and all(i["cursor"] != "pointer" for i in ack["items"]),
                 "推荐 pointer / 鸣谢非 pointer", (rec["items"], ack["items"]))
    ledger.check(f"{tag} 标题字重排版一致", len({r["headingSize"] for r in data["rows"]}) == 1 and len({r["headingWeight"] for r in data["rows"]}) == 1,
                 "全部 13px/700", [(r["headingSize"], r["headingWeight"]) for r in data["rows"]])


def content(ledger, page, data, errors):
    tag = "内容/交互"
    actual = [[(i["text"], i["href"]) for i in r["items"]] for r in data["rows"]]
    ledger.check(f"{tag} 中文文案与链接顺序", actual == ITEMS, ITEMS, actual)
    links = [i for r in data["rows"] for i in r["items"] if i["href"]]
    expected_external = {url for rows in ITEMS for _, url in rows if url and url.startswith("https://")}
    external_ok = all(i["target"] == "_blank" and set((i["rel"] or "").split()) == {"noopener", "noreferrer"} for i in links if i["href"] in expected_external)
    ledger.check(f"{tag} 出站链接安全属性", external_ok, "target=_blank / noopener noreferrer", links)
    if len(data["rows"]) != 5:
        return
    ack = data["rows"][4]["items"]
    plain = all(i["tag"] == "SPAN" and i["href"] is None and i["tabindex"] is None and i["role"] is None and i["cursor"] != "pointer" and i["textDecoration"] == "none" for i in ack)
    ledger.check(f"{tag} 鸣谢无链接或焦点交互", plain, "纯文本 span", ack)
    before = page.url
    page.locator(".lp-footnav>section:last-child>span").first.click()
    page.wait_for_timeout(50)
    ledger.check(f"{tag} 点击鸣谢不跳转", page.url == before, before, page.url)
    page.locator('.lp-footnav a[href="#/dev"]').click()
    page.wait_for_timeout(80)
    ledger.check(f"{tag} 开发者文档内部跳转", page.url.endswith("#/dev"), "#/dev", page.url)
    ledger.check(f"{tag} 控制台与请求无错误", not errors, "0 错误", errors)


def secondary(ledger, page, target):
    for route in SECONDARY_ROUTES:
        for width in (1440, 390):
            page.goto(target.as_uri() + route, wait_until="load")
            page.set_viewport_size({"width": width, "height": 900})
            settle(page, "zh")
            data = page.evaluate(PROBE)
            tag = f"二级页{route}/{width}"
            actual = [[(i["text"], i["href"]) for i in r["items"]] for r in data["rows"]]
            ledger.check(f"{tag} 保留原三栏两条目", [r["heading"] for r in data["rows"]] == HEADINGS[:3] and actual == LEGACY_ITEMS,
                         HEADINGS[:3], (data["rows"], actual))
            ledger.check(f"{tag} 保留原响应式列数", data["columns"] == (3 if width >= 641 else 1), "3 / 1", data["columns"])
            ledger.check(f"{tag} 不含鸣谢纯文本节点", not page.locator(".lp-footnav>section>span").count(), "0", page.locator(".lp-footnav>section>span").count())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--site", action="store_true", help="检查生成的 site/index.html")
    args = parser.parse_args()
    target = ROOT / ("site/index.html" if args.site else "Meow Star Map 官网.html")
    ledger = Ledger()
    errors = []
    with sync_playwright() as p:
        edge = pathlib.Path("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe")
        browser = p.chromium.launch(executable_path=str(edge)) if edge.exists() else p.chromium.launch()
        context = pin_browser(browser.new_context(), "zh")
        page = context.new_page()
        page.on("console", lambda msg: errors.append(f"console:{msg.text}") if msg.type == "error" else None)
        page.on("pageerror", lambda exc: errors.append(f"pageerror:{exc}"))
        page.on("requestfailed", lambda req: errors.append(f"requestfailed:{req.url}"))
        page.goto(target.as_uri() + "#/", wait_until="load")
        settle(page, "zh")
        for width in WIDTHS:
            page.set_viewport_size({"width": width, "height": 900})
            geometry(ledger, page.evaluate(PROBE), width, "zh")
        page.set_viewport_size({"width": 1440, "height": 900})
        content(ledger, page, page.evaluate(PROBE), errors)
        secondary(ledger, page, target)
        for lang in LANGS:
            for width in (390, 641, 1440):
                page.goto(target.as_uri() + "#/", wait_until="load")
                page.set_viewport_size({"width": width, "height": 900})
                settle(page, lang)
                geometry(ledger, page.evaluate(PROBE), width, lang)
        page.goto(target.as_uri() + "#/", wait_until="load")
        page.set_viewport_size({"width": 1440, "height": 900})
        settle(page, "zh", True)
        geometry(ledger, page.evaluate(PROBE), 1440, "zh", True)
        ledger.check("全流程 控制台/pageerror/requestfailed 为 0", not errors, "0 错误", errors)
        context.close()
        browser.close()
    return ledger.report()


if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)
