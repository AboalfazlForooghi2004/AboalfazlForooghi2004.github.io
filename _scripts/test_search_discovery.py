import tempfile
import unittest
from pathlib import Path
from search_discovery import HOST, KEY, NS, build_manifest, changed_urls, valid_url


class DiscoveryTests(unittest.TestCase):
    def test_change_detection(self):
        a = f"https://{HOST}/"
        b = a + "about/"
        c = a + "blog/"
        self.assertEqual(changed_urls({a: "1", b: "2"}, {a: "1", c: "3"}), sorted([b, c]))
        self.assertEqual(changed_urls({a: "1"}, {a: "1"}), [])

    def test_host_scope(self):
        self.assertFalse(valid_url("https://example.com/"))
        self.assertFalse(valid_url(f"https://{HOST}/%2e%2e/secret"))
        self.assertTrue(valid_url(f"https://{HOST}/fa/"))

    def test_sitemap_and_stable_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            site = Path(directory)
            base = f"https://{HOST}"
            urls = [base + "/", base + "/googlec10a2620d8b5f14f.html", base + "/" + KEY + ".txt"]
            xml = f'<urlset xmlns="{NS}">' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>'
            (site / "sitemap.xml").write_text(xml)
            page = site / "index.html"
            page.write_text('<main>Content</main><p class="github-sync-note">Public GitHub data 1</p>')
            one = build_manifest(site)
            page.write_text('<main>Content</main><p class="github-sync-note">Public GitHub data 2</p>')
            two = build_manifest(site)
            self.assertEqual(one, two)
            self.assertEqual(list(two), [base + "/"])
            self.assertNotIn("googlec10", (site / "sitemap.xml").read_text())


if __name__ == "__main__":
    unittest.main()
