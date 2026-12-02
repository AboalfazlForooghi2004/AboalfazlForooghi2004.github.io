import unittest
from unittest.mock import patch
from sync_github import USER, clean_repo, clean_pr, collect


class SyncTests(unittest.TestCase):
    def repo(self, **changes):
        item = {"private": False, "visibility": "public", "owner": {"login": USER},
                "name": "sample", "html_url": f"https://github.com/{USER}/sample",
                "updated_at": "2026-01-01T00:00:00Z"}
        item.update(changes)
        return item

    def pr(self, **changes):
        item = {"html_url": "https://github.com/example/project/pull/42",
                "pull_request": {"merged_at": "2026-01-01"}, "user": {"login": USER},
                "title": "Sample change", "number": 42, "state": "closed",
                "updated_at": "2026-01-01T00:00:00Z"}
        item.update(changes)
        return item

    def test_public_only(self):
        self.assertIsNotNone(clean_repo(self.repo()))
        self.assertIsNone(clean_repo(self.repo(private=True)))
        self.assertIsNone(clean_repo(self.repo(visibility="private")))
        self.assertIsNone(clean_repo(self.repo(visibility=None)))
        self.assertIsNone(clean_repo(self.repo(owner={"login": "someone-else"})))
        self.assertIsNone(clean_repo(self.repo(html_url="javascript:alert(1)")))

    def test_pr_states(self):
        self.assertEqual(clean_pr(self.pr())["state"], "Merged")
        self.assertEqual(clean_pr(self.pr(pull_request={"url":"api"},state="open"))["state"], "Open")
        self.assertEqual(clean_pr(self.pr(pull_request={"url":"api"}))["state"], "Closed")
        self.assertTrue(clean_pr(self.pr())["upstream"])
        self.assertIsNone(clean_pr(self.pr(user={"login": "other"})))
        self.assertIsNone(clean_pr(self.pr(pull_request=None)))

    @patch("sync_github.request")
    def test_collection(self, request):
        request.side_effect = [[self.repo(), self.repo(private=True)],
                               {"incomplete_results": False, "total_count": 1, "items": [self.pr()]}]
        data = collect()
        self.assertEqual(len(data["repositories"]), 1)
        self.assertEqual(len(data["pull_requests"]), 1)
        self.assertIn("is:public", request.call_args.kwargs["q"])

    @patch("sync_github.request")
    def test_incomplete_search_fails(self, request):
        request.side_effect = [[], {"incomplete_results": True}]
        with self.assertRaises(RuntimeError):
            collect()


if __name__ == "__main__":
    unittest.main()
