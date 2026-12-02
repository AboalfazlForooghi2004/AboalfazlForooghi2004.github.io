"""Fetch only anonymous public GitHub data for static Jekyll rendering."""
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

USER = "AboalfazlForooghi2004"
API = "https://api.github.com"
OUTPUT = Path(__file__).resolve().parents[1] / "_data" / "github_activity.json"
REPO_PATTERN = re.compile(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
PR_PATTERN = re.compile(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/pull/[0-9]+$")


def request(path, **params):
    url = API + path + "?" + urlencode(params)
    for attempt in range(3):
        try:
            # Deliberately anonymous: never use GITHUB_TOKEN or a personal token.
            req = Request(url, headers={"Accept": "application/vnd.github+json",
                                       "User-Agent": "public-portfolio-sync",
                                       "X-GitHub-Api-Version": "2022-11-28"})
            with urlopen(req, timeout=30) as response:
                return json.load(response)
        except (HTTPError, URLError, TimeoutError) as error:
            if isinstance(error, HTTPError) and error.code not in (403, 429, 500, 502, 503, 504):
                raise
            if attempt == 2:
                raise
            time.sleep(2 ** (attempt + 1))


def clean_repo(row):
    if (row.get("private") is not False or row.get("visibility") != "public"
            or row.get("owner", {}).get("login", "").casefold() != USER.casefold()
            or not REPO_PATTERN.fullmatch(row.get("html_url", ""))):
        return None
    return {"name": row["name"], "url": row["html_url"],
            "description": row.get("description") or "",
            "language": row.get("language") or "",
            "topics": row.get("topics") or [],
            "fork": bool(row.get("fork")), "archived": bool(row.get("archived")),
            "stars": row.get("stargazers_count", 0), "updated_at": row["updated_at"]}


def clean_pr(row):
    url = row.get("html_url", "")
    pr = row.get("pull_request")
    if (not pr or not PR_PATTERN.fullmatch(url)
            or (row.get("user") or {}).get("login", "").casefold() != USER.casefold()):
        return None
    repository = "/".join(url.split("/")[3:5])
    state = "Merged" if pr.get("merged_at") else ("Open" if row["state"] == "open" else "Closed")
    return {"title": row["title"], "url": url, "repository": repository,
            "number": row["number"], "state": state,
            "upstream": repository.split("/")[0].casefold() != USER.casefold(),
            "updated_at": row["updated_at"]}


def collect():
    repos = []
    for page in range(1, 101):
        rows = request("/users/" + USER + "/repos", type="owner", sort="updated",
                       direction="desc", per_page=100, page=page)
        if not isinstance(rows, list):
            raise ValueError("Unexpected repository response")
        repos.extend(item for row in rows if (item := clean_repo(row)) is not None)
        if len(rows) < 100:
            break
    else:
        raise RuntimeError("Repository pagination limit exceeded")
    prs = []
    total = 0
    # Search exposes at most the first 1000 matches. Latest updates first.
    for page in range(1, 11):
        data = request("/search/issues", q=f"is:pr is:public author:{USER}",
                       sort="updated", order="desc", per_page=100, page=page)
        if data.get("incomplete_results") is not False:
            raise RuntimeError("Incomplete GitHub search; refusing partial publish")
        total = data["total_count"]
        rows = data["items"]
        prs.extend(item for row in rows if (item := clean_pr(row)) is not None)
        if len(rows) < 100 or page * 100 >= min(total, 1000):
            break
    def unique_sorted(items):
        return sorted({x["url"]: x for x in items}.values(),
                      key=lambda x: x["updated_at"], reverse=True)
    return {"synced_at": datetime.now(timezone.utc).isoformat(),
            "repositories": unique_sorted(repos),
            "pull_requests": unique_sorted(prs),
            "pull_request_search_limit": total > 1000}


def main():
    data = collect()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    temp = OUTPUT.with_suffix(".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(OUTPUT)
    print(f"Public sync: {len(data['repositories'])} repositories, {len(data['pull_requests'])} pull requests")


if __name__ == "__main__":
    main()
