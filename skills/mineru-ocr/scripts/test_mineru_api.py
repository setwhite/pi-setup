"""离线回归测试：不读取凭据，不安装 requests，不访问网络。"""

import traceback
import unittest
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch
from zipfile import ZipFile

with patch.dict("sys.modules", requests=Mock(RequestException=ConnectionError)):
    import mineru_api as api


class MinerUTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name) / "out"

    def test_reject_stale_output_before_submission(self):
        self.out.mkdir()
        (self.out / "full.md").write_text("old")
        with (
            patch.object(api, "read_token", return_value="fake"),
            patch.object(api, "parse_url") as submit,
            self.assertRaisesRegex(SystemExit, "空目录"),
        ):
            api.main(["https://example.invalid/doc.pdf", "-o", str(self.out)])
        submit.assert_not_called()

    def test_output_occupied_while_waiting(self):
        archive = BytesIO()
        with ZipFile(archive, "w") as zf:
            zf.writestr("full.md", "new")
        with patch.object(api, "transfer", return_value=archive.getvalue()):
            api.download("first", self.out)
            result = self.out / "full.md"
            self.assertEqual(result.read_text(), "new")
            result.write_text("edited")
            with self.assertRaises(SystemExit):
                api.download("second", self.out)
            self.assertEqual(result.read_text(), "edited")

    def test_signed_url_not_in_traceback(self):
        url = "https://example.invalid/file?signature=secret"
        errors = [ConnectionError(url), Mock(status_code=403, text=url)]
        with patch.object(api.requests, "request", side_effect=errors):
            for method, message in [("GET", "下载失败"), ("PUT", "上传失败 HTTP 403")]:
                with self.assertRaisesRegex(RuntimeError, message) as caught:
                    api.transfer(method, url)
                self.assertNotIn(url, "".join(traceback.format_exception(caught.exception)))


if __name__ == "__main__":
    unittest.main()
