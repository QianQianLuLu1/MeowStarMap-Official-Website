from __future__ import annotations

import copy
import json
import re
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "perf" / "tools"))

try:
    import build_content
except ImportError:
    build_content = None

HTML = REPO / "Meow Star Map 官网.html"


class BuildContentAvailability(unittest.TestCase):
    def test_module_available(self) -> None:
        self.assertIsNotNone(build_content, "build_content.py must exist before content migration")


@unittest.skipIf(build_content is None, "build_content.py is not implemented yet")
class BuildContentCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.html = HTML.read_text(encoding="utf-8")
        cls.tutorial, cls.dev_docs = build_content.extract_content(cls.html)

    def test_real_content_contract(self) -> None:
        build_content.validate_content(self.tutorial, self.dev_docs)
        self.assertEqual(len(self.tutorial["modules"]), 9)
        self.assertEqual(len(self.tutorial["pages"]), 36)
        self.assertEqual(len(self.dev_docs["cats"]), 12)
        self.assertEqual(sum(len(c.get("groups", [])) for c in self.dev_docs["cats"]), 12)
        self.assertEqual(len(self.dev_docs["docs"]), 104)
        image_count = len(re.findall(r"<img\b", json.dumps(self.tutorial, ensure_ascii=False)))
        self.assertEqual(image_count, 48)

    def test_validation_rejects_missing_page(self) -> None:
        broken = copy.deepcopy(self.tutorial)
        broken["pages"].pop()
        with self.assertRaises(ValueError):
            build_content.validate_content(broken, self.dev_docs)

    def test_validation_rejects_cross_module_page_swap(self) -> None:
        broken = copy.deepcopy(self.tutorial)
        broken["modules"][0]["pages"][0], broken["modules"][1]["pages"][0] = (
            broken["modules"][1]["pages"][0],
            broken["modules"][0]["pages"][0],
        )
        with self.assertRaises(ValueError):
            build_content.validate_content(broken, self.dev_docs)

    def test_validation_rejects_broken_relations(self) -> None:
        broken = copy.deepcopy(self.tutorial)
        broken["modules"][0]["rel"].append("missing-module")
        broken["pages"][0]["rel"].append("missing-page")
        with self.assertRaises(ValueError):
            build_content.validate_content(broken, self.dev_docs)

    def test_extract_rejects_duplicate_data_blocks(self) -> None:
        for block_id in ("tut-data", "dev-data"):
            pattern = re.compile(rf'<script id="{block_id}"[^>]*>.*?</script>', re.S)
            block = pattern.search(self.html)
            self.assertIsNotNone(block)
            duplicated = self.html.replace(block.group(0), block.group(0) + block.group(0), 1)
            with self.assertRaises(ValueError):
                build_content.extract_content(duplicated)

    def test_serialize_escapes_script_terminators(self) -> None:
        payload = build_content.serialize_block({"value": "</script>\u2028\u2029"})
        self.assertNotIn("</script", payload)
        self.assertIn("<\\/script", payload)
        self.assertIn("\\u2028", payload)
        self.assertIn("\\u2029", payload)

    def test_inject_only_changes_data_blocks(self) -> None:
        changed = copy.deepcopy(self.tutorial)
        changed["home"] = changed["home"].replace("喵星图", "喵星图测试")
        injected = build_content.inject_content(self.html, changed, self.dev_docs)
        tut_pattern = re.compile(r'<script id="tut-data" type="application/json">.*?</script>', re.S)
        dev_pattern = re.compile(r'<script id="dev-data" type="application/json">.*?</script>', re.S)
        before_tut = tut_pattern.search(self.html)
        before_dev = dev_pattern.search(self.html)
        after_tut = tut_pattern.search(injected)
        after_dev = dev_pattern.search(injected)
        self.assertIsNotNone(before_tut)
        self.assertIsNotNone(before_dev)
        self.assertIsNotNone(after_tut)
        self.assertIsNotNone(after_dev)
        self.assertEqual(self.html[: before_tut.start()], injected[: after_tut.start()])
        self.assertEqual(self.html[before_tut.end() : before_dev.start()], injected[after_tut.end() : after_dev.start()])
        self.assertEqual(self.html[before_dev.end() :], injected[after_dev.end() :])
        round_trip, dev_round_trip = build_content.extract_content(injected)
        self.assertEqual(round_trip, changed)
        self.assertEqual(dev_round_trip, self.dev_docs)


if __name__ == "__main__":
    unittest.main(verbosity=2)
