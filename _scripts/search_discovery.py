"""Clean the generated sitemap and notify IndexNow only after successful deployment."""
import argparse
import hashlib
import json
import re
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit, unquote
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

HOST = "aboalfazlforooghi2004.github.io"
KEY = "indexnow-7d4be2c890af4316a9e137c85f620bd1"
KEY_URL = f"https://{HOST}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", NS)
VOLATILE = re.compile(r'<p class="github-sync-note">Public GitHub data.*?</p>', re.S)


def valid_url(url):
    parsed = urlsplit(url)
    return (parsed.scheme == "https" and parsed.netloc == HOST and
            not parsed.query and not parsed.fragment and
            not any(part in (".", "..") for part in unquote(parsed.path).split("/")))


def build_manifest(site):
    site = Path(site).resolve()
    sitemap = site / "sitemap.xml"
    tree = ET.parse(sitemap)
    root = tree.getroot()
    manifest = {}
    for entry in list(root):
        loc = entry.find(f"{{{NS}}}loc")
        url = loc.text if loc is not None else ""
        if not url or not valid_url(url):
            raise ValueError(f"Unexpected sitemap URL: {url}")
        path = unquote(urlsplit(url).path)
        if re.fullmatch(r"/google[0-9a-f]+\.html", path) or path in ("/404.html", f"/{KEY}.txt", "/llms.txt"):
            root.remove(entry)
            continue
        target = site / path.lstrip("/")
        if path.endswith("/"):
            target = target / "index.html"
        if target.suffix != ".html" or not target.is_file() or not target.resolve().is_relative_to(site):
            raise ValueError(f"Missing or unexpected sitemap target: {path}")
        content = target.read_text(encoding="utf-8")
        if re.search(r'<meta\s+name=["\']robots["\']\s+content=["\'][^"\']*noindex', content, re.I):
            root.remove(entry)
            continue
        manifest[url] = hashlib.sha256(VOLATILE.sub("", content).encode()).hexdigest()
    tree.write(sitemap, encoding="utf-8", xml_declaration=True)
    if not manifest or f"https://{HOST}/" not in manifest:
        raise ValueError("Sitemap missing homepage")
    return manifest


def changed_urls(previous, current):
    return sorted(url for url in previous.keys() | current.keys()
                  if valid_url(url) and previous.get(url) != current.get(url))


def notify(urls):
    if not urls:
        print("No changes to notify.")
        return
    for attempt in range(5):
        try:
            with urlopen(Request(KEY_URL, headers={"Cache-Control": "no-cache"}), timeout=20) as response:
                if response.read(256).decode().strip() != KEY:
                    raise ValueError("Published IndexNow key does not match")
            break
        except (HTTPError, URLError, TimeoutError, ValueError):
            if attempt == 4:
                raise
            time.sleep(5 * (attempt + 1))
    for offset in range(0, len(urls), 10000):
        data = {"host": HOST, "key": KEY, "keyLocation": KEY_URL, "urlList": urls[offset:offset+10000]}
        req = Request(ENDPOINT, data=json.dumps(data).encode(), headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
        for attempt in range(3):
            try:
                with urlopen(req, timeout=30) as response:
                    if response.status not in (200, 202):
                        raise RuntimeError(f"Unexpected IndexNow response: {response.status}")
                    print(f"IndexNow HTTP {response.status}: {len(data['urlList'])} URLs received; not an indexing guarantee.")
                break
            except HTTPError as exc:
                if attempt == 2 or exc.code not in (429, 500, 502, 503, 504):
                    raise
                time.sleep(10 * (attempt + 1))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["prepare", "submit"])
    parser.add_argument("--site", default="_site")
    parser.add_argument("--manifest", default="search-manifest.json")
    parser.add_argument("--previous", default=".indexnow-state/manifest.json")
    args = parser.parse_args()
    manifest = Path(args.manifest)
    if args.mode == "prepare":
        manifest.write_text(json.dumps(build_manifest(args.site), sort_keys=True, indent=2), encoding="utf-8")
    else:
        previous = Path(args.previous)
        old = json.loads(previous.read_text()) if previous.exists() else {}
        new = json.loads(manifest.read_text())
        notify(changed_urls(old, new))
        previous.parent.mkdir(parents=True, exist_ok=True)
        previous.write_text(json.dumps(new, sort_keys=True, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
