from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("build_site", REPO / "perf" / "tools" / "build_site.py")
build_site = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build_site)


class BuildSiteAvailability(unittest.TestCase):
    def test_crlf_writer_is_available(self) -> None:
        self.assertTrue(hasattr(build_site, "write_text_crlf"))


class BuildSiteCrlfCheck(unittest.TestCase):
    def test_writer_normalizes_mixed_newlines_and_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "out.txt"
            build_site.write_text_crlf(path, "a\nb\r\nc")
            self.assertEqual(path.read_bytes(), b"a\r\nb\r\nc")
            build_site.write_text_crlf(path, "a\r\nb\r\nc")
            self.assertEqual(path.read_bytes(), b"a\r\nb\r\nc")


if __name__ == "__main__":
    unittest.main(verbosity=2)
