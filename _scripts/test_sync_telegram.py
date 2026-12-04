import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from sync_telegram import make_post, collect


class TelegramTests(unittest.TestCase):
    def message(self, **kw):
        base = {"chat": {"type": "channel", "username": "Foroughi_Abolfazl"},
                "date": 1796400000, "message_id": 42,
                "text": "Linux VRF\nA technical note.\n\n{{ site.secret }} <script>\n#blog"}
        base.update(kw)
        return base

    def test_explicit_opt_in(self):
        self.assertIsNone(make_post(self.message(text="Linux\nNo marker")))
        self.assertIsNone(make_post(self.message(text="Linux\n#blog\nNot last")))
        self.assertIsNone(make_post(self.message(chat={"type": "channel", "username": "other"})))
        self.assertIsNone(make_post(self.message(forward_origin={"type": "channel"})))
        self.assertIsNone(make_post(self.message(text=None, caption="Caption\n#blog")))

    def test_safe_content(self):
        name, content = make_post(self.message())
        self.assertTrue(name.endswith("-telegram-42.md"))
        self.assertIn("https://t.me/Foroughi_Abolfazl/42", content)
        self.assertNotIn("{{ site.secret }}", content)
        self.assertNotIn("<script>", content)
        self.assertNotIn("#blog", content)

    def test_persian(self):
        self.assertIn('lang: "fa"', make_post(self.message(text="مسیریابی\nتوضیح فنی\n#blog"))[1])

    @patch("sync_telegram.api")
    def test_idempotent(self, api):
        api.return_value = [{"update_id": 123, "channel_post": self.message()}]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            posts = root / "_posts"
            posts.mkdir()
            state = root / "offset"
            collect(posts, state)
            self.assertEqual(state.read_text(), "124")
            self.assertEqual(len(list(posts.iterdir())), 1)
            target = next(posts.iterdir())
            target.write_text("manual edit")
            collect(posts, state)
            self.assertEqual(target.read_text(), "manual edit")
            self.assertEqual(api.call_count, 2)


if __name__ == "__main__":
    unittest.main()
