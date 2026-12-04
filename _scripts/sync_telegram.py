"""Import explicitly opted-in, original text posts from the owner's Telegram channel.

Never acknowledge Telegram updates until the generated posts have been pushed.
Only the dedicated bot should consume these updates.
"""
import argparse
import html
import json
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

CHANNEL = "Foroughi_Abolfazl"
TZ = timezone(timedelta(hours=3, minutes=30))
MARKER = "#blog"


def api(method, **params):
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
    if not re.fullmatch(r"[0-9]+:[A-Za-z0-9_-]+", token):
        raise SystemExit("Missing or invalid TELEGRAM_BOT_TOKEN")
    request = Request(f"https://api.telegram.org/bot{token}/{method}",
                      data=json.dumps(params).encode(),
                      headers={"Content-Type": "application/json"})
    try:
        with urlopen(request, timeout=30) as response:
            result = json.load(response)
    except HTTPError as exc:
        raise SystemExit(f"Telegram API HTTP {exc.code}") from None
    except (URLError, TimeoutError, ValueError):
        raise SystemExit("Telegram API request failed") from None
    if not result.get("ok"):
        raise SystemExit("Telegram API rejected the request")
    return result["result"]


def safe_html(text):
    # Prevent raw HTML, Markdown and Liquid template interpretation.
    return html.escape(text).replace("{", "&#123;").replace("}", "&#125;")


def make_post(message):
    chat = message.get("chat", {})
    if chat.get("type") != "channel" or chat.get("username", "").casefold() != CHANNEL.casefold():
        return None
    if any(message.get(key) for key in ("forward_origin", "forward_from", "forward_from_chat",
                                       "is_automatic_forward", "has_protected_content")):
        return None
    # Captions and media-only posts need manual review; don't lose their context.
    if not isinstance(message.get("text"), str):
        return None
    lines = message["text"].strip().splitlines()
    if not lines or lines[-1].strip().casefold() != MARKER:
        return None
    lines = [line for line in lines[:-1]]
    title = next((line.strip() for line in lines if line.strip()), "")
    if not title or len(title) > 160:
        return None
    body = "\n".join(lines[lines.index(next(line for line in lines if line.strip())) + 1:]).strip()
    if not body:
        return None
    mid = message.get("message_id")
    if type(mid) is not int or mid <= 0 or type(message.get("date")) is not int:
        return None
    date = datetime.fromtimestamp(message["date"], TZ)
    lang = "fa" if re.search(r"[\u0600-\u06ff]", title + body) else "en"
    source = f"https://t.me/{CHANNEL}/{mid}"
    summary = " ".join(body.split())[:155]
    metadata = {"layout": "post", "title": title, "description": summary,
                "excerpt": summary, "lang": lang, "category": "Technical Notes",
                "tags": ["Telegram", "Technical Notes"], "toc": False,
                "date": date.isoformat(), "telegram_source": source}
    front = "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}"
                       for key, value in metadata.items())
    paragraphs = re.split(r"\n\s*\n", body)
    content = "\n".join(f'<p dir="auto">{safe_html(p)}</p>' for p in paragraphs)
    name = f"{date:%Y-%m-%d}-telegram-{mid}.md"
    return name, f"---\n{front}\n---\n\n<div class=\"telegram-note\" markdown=\"0\">\n{content}\n</div>\n"


def collect(posts, state):
    updates = api("getUpdates", limit=100, timeout=0, allowed_updates=["channel_post"])
    for update in updates:
        result = make_post(update.get("channel_post", {}))
        if result is None:
            continue
        name, content = result
        target = posts / name
        if not target.exists():
            target.write_text(content, encoding="utf-8")
            print(f"Prepared {name}")
    offset = max((u["update_id"] for u in updates), default=-1) + 1
    state.write_text(str(offset), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["collect", "ack"])
    parser.add_argument("--state", default="/tmp/portfolio-telegram-offset")
    parser.add_argument("--posts", default="_posts")
    args = parser.parse_args()
    state = Path(args.state)
    if args.mode == "collect":
        collect(Path(args.posts), state)
    else:
        offset = int(state.read_text())
        if offset > 0:
            api("getUpdates", offset=offset, limit=1, timeout=0,
                allowed_updates=["channel_post"])


if __name__ == "__main__":
    main()
