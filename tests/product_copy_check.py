from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CONTENT = REPO / "content"
LOCALES = REPO / "locales"
PLACEHOLDERS = {"变更内容", "所做更改", "────────────────────────────────────────"}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


class ProductCopyCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tutorial = load(CONTENT / "tutorial.json")
        cls.dev = load(CONTENT / "dev-docs.json")
        cls.zh = load(LOCALES / "ui.zh.json")
        cls.en = load(LOCALES / "ui.en.json")
        cls.tut_en = load(LOCALES / "tutorial.en.json")
        cls.pages = {page["id"]: page for page in cls.tutorial["pages"]}
        cls.mods = {mod["id"]: mod for mod in cls.tutorial["modules"]}

    def test_public_release_version_copy(self) -> None:
        self.assertIn("2.5.7 Beta", self.zh["pg.prv.nextD"])
        self.assertIn("2.5.6", self.zh["pg.prv.nextD"])
        self.assertIn("2.5.7 Beta", self.zh["pg.dl.o3.d"])
        self.assertNotIn("2.5.6-beta", self.zh["pg.dl.o3.d"])
        self.assertNotIn("2.5.6-beta", self.zh["pg.st.lead"])

    def test_data_boundary_copy(self) -> None:
        for key in ("stats.note", "adv.privacy.d", "pg.prv.lead", "pg.st.q1.d"):
            self.assertNotIn("所有数据", self.zh[key])
            self.assertNotIn("不上传任何云端", self.zh[key])
        self.assertIn("按需联网", self.zh["pg.res.lead"])
        self.assertIn("按需", self.zh["pg.prv.c2.d"])

    def test_tutorial_summary_facts(self) -> None:
        self.assertIn("五种", self.pages["m2p1"]["title"])
        for name in ("网格", "列表", "瀑布流", "时间线", "活动时间轴"):
            self.assertIn(name, self.pages["m2p1"]["desc"])
        self.assertIn("裁剪", self.pages["m2p5"]["desc"])
        self.assertIn("格式转换", self.pages["m2p5"]["desc"])
        self.assertNotIn("所有删除", self.mods["m6"]["desc"])
        self.assertIn("12 种语言", self.pages["m8p1"]["desc"])
        self.assertIn("跟随系统", self.pages["m8p1"]["desc"])
        self.assertIn("插件系统", self.pages["m8p6"]["desc"])
        self.assertNotIn("不可用", self.pages["m8p6"]["desc"])
        self.assertNotIn("所有删除都先进回收站", self.tutorial["home"])
        self.assertNotIn("双层回收站", self.tutorial["home"])
        self.assertIn("日常删除先进入软件回收站", self.tutorial["home"])
        self.assertNotIn("系统回收站里也还有一份", self.pages["m9p1"]["text"])
        self.assertIn("彻底删除不会进入 Windows 系统回收站", self.pages["m9p1"]["text"])

    def test_devdoc_summaries_are_complete(self) -> None:
        self.assertNotIn("所有数据保存在", self.dev["docs"]["doc001"]["desc"])
        self.assertIn("Windows", self.dev["docs"]["doc001"]["desc"])
        self.assertIn("5 种图库视图", self.dev["docs"]["doc043"]["desc"])
        self.assertIn("14 项基础调整", self.dev["docs"]["doc043"]["desc"])
        self.assertIn("不分组", self.dev["docs"]["doc043"]["desc"])
        remaining = [did for did, doc in self.dev["docs"].items() if doc.get("desc", "").strip() in PLACEHOLDERS]
        self.assertEqual(remaining, [])
        truncated = [
            did for did, doc in self.dev["docs"].items()
            if not doc.get("desc", "").strip().endswith(("。", "！", "？", "!", "?", "：", ":"))
        ]
        self.assertEqual(truncated, [], "DevDoc descriptions must end at a sentence or explicit lead-in")

    def test_english_tutorial_mirrors_changed_summaries(self) -> None:
        self.assertIn("five", self.tut_en["pages"]["m2p1"]["title"].lower())
        self.assertIn("trimming", self.tut_en["pages"]["m2p5"]["desc"].lower())
        self.assertIn("plugin system", self.tut_en["pages"]["m8p6"]["desc"].lower())
        self.assertNotIn("Unavailable", self.tut_en["pages"]["m8p6"]["desc"])
        self.assertNotIn("Every delete goes to the trash first", self.tut_en["home"])
        self.assertNotIn("Two-layer trash protection", self.tut_en["home"])
        self.assertIn("permanent deletion does not use the Windows Recycle Bin", self.tut_en["home"])
        self.assertEqual(len(re.findall(r"\{\{img\d+\}\}", json.dumps(self.tut_en, ensure_ascii=False))), 48)

    def test_marketing_locale_parity(self) -> None:
        bi_prefixes = ("doc.", "gate.", "top.", "tut.", "dev.", "search.", "notice.")
        base = {key for key in self.en if not key.startswith(bi_prefixes)}
        for lang in ("fr", "es", "ru", "ar"):
            pack = load(LOCALES / f"ui.{lang}.json")
            self.assertEqual(set(pack), base)
            self.assertTrue(all(isinstance(value, str) and value.strip() for value in pack.values()))


if __name__ == "__main__":
    unittest.main(verbosity=2)
