"""Public feed cache. Only normalized records leave the workspace."""

import asyncio
import hashlib
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from urllib.parse import urlencode
from zoneinfo import ZoneInfo

import feedparser
import httpx
from bs4 import BeautifulSoup

from .url_security import safe_request, validate_http_url


def read(path, default=None):
    return json.loads(Path(path).read_text()) if Path(path).exists() else default


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=1) + "\n")
    tmp.replace(path)


config = read("data/intelligence.json")
legacy = read("data/config.material-intel.json")
limits = config["limits"]
zone = ZoneInfo("Europe/Stockholm")
now = datetime.now(zone)
today = now.date()
stamp = now.isoformat(timespec="seconds")
cache = Path(".aim4r/cache")


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def clean(s):
    from html import unescape

    return " ".join(
        BeautifulSoup(unescape(s or ""), "html.parser").stripped_strings
    ).strip()


def safe(url):
    try:
        return bool(validate_http_url(url)) and not re.search(r'[\s<>"\\]', url)
    except ValueError:
        return False


def parse_feed(body):
    feed = feedparser.parse(body)
    if isinstance(body, str):
        body = body.encode()
    if re.search(rb"<(?:!doctype\s+)?html\b", body[:300], re.I):
        raise ValueError("HTML instead of feed")
    if not feed.version or (feed.bozo and not feed.entries):
        raise ValueError("invalid feed")
    rows = []
    for e in feed.entries[: limits["per_feed"]]:
        dt = e.get("published_parsed") or e.get("updated_parsed")
        if not dt or not e.get("title") or not safe(e.get("link", "")):
            continue
        html = max(
            [e.get("summary", "")] + [c.value for c in e.get("content", [])], key=len
        )
        refs = [
            a["href"]
            for a in BeautifulSoup(html, "html.parser").select("a[href]")
            if re.match(
                r"https://(arxiv.org/abs/|doi.org/|www.nature.com/articles/)", a["href"]
            )
            and safe(a["href"])
        ]
        arxiv = "arxiv.org/abs/" in e.link
        rows.append(
            dict(
                title=clean(e.title),
                date=date(*dt[:3]).isoformat(),
                url=e.link.replace("http://arxiv.org", "https://arxiv.org"),
                authors=[a.name for a in e.get("authors", []) if a.get("name")],
                text=clean(html),
                related=refs,
                access="abstract"
                if arxiv
                else "official summary"
                if "news.mit.edu/" in e.link
                else "partial text",
                doi=e.get("prism_doi", ""),
            )
        )
    if feed.entries and not rows:
        raise ValueError("no dated entries")
    return rows


def cross(item):
    parts = item.get("published-online", item.get("published", {})).get(
        "date-parts", [[]]
    )[0]
    if len(parts) != 3 or not item.get("title") or not safe(item.get("URL", "")):
        return
    return dict(
        title=clean(item["title"][0]),
        date=date(*parts).isoformat(),
        url=item["URL"],
        doi=item["DOI"],
        authors=[
            " ".join([a.get("given", ""), a.get("family", "")]).strip()
            for a in item.get("author", [])
        ],
        text=clean(item.get("abstract", "")),
        access="abstract" if item.get("abstract") else "metadata only",
        venue=(item.get("container-title") or [""])[0],
        updates=item.get("update-to", []),
        kind=item.get("type"),
    )


def rotating_queries(day):
    targets = Path("data/discovery-targets.txt").read_text().splitlines()
    n = limits["rotating_queries"]
    for i in range(n):
        pos = day.toordinal() * n + i
        org, query = targets[pos % len(targets)].split("|")
        cycle = pos // len(targets)
        for word, options in config["synonyms"].items():
            query = query.replace(word, ([word] + options)[cycle % (len(options) + 1)])
        yield org + " " + query


async def collect(days):
    feeds = {
        s["name"]: s["url"] for s in legacy["sources"]["rss"] if s["enabled"]
    } | config["feeds"]
    health = read("docs/source-health.json", {}).get("sources", {})
    sem = asyncio.Semaphore(limits["concurrency"])
    async with httpx.AsyncClient(
        timeout=limits["timeout"],
        headers={"User-Agent": "AIM4R/2.0 (+https://rethinksci-gif.github.io/AIM4R/)"},
    ) as client:

        async def fetch(name, url, api=False):
            path = cache / (digest(name) + ".json")
            old = health.get(name, {})
            headers = (
                {"If-None-Match": old["etag"]}
                if old.get("etag") and path.exists() and old.get("url") == url
                else {}
            )
            for n in range(limits["retries"] + 1):
                try:
                    async with sem:
                        resp = await safe_request(client, "GET", url, headers=headers)
                    if resp.status_code == 304:
                        rows = read(path)
                    else:
                        resp.raise_for_status()
                        rows = (
                            [
                                r
                                for i in resp.json()["message"]["items"]
                                if (r := cross(i))
                            ]
                            if api
                            else parse_feed(resp.content)
                        )
                        write(path, rows)
                    health[name] = dict(
                        status="checked",
                        last_success=stamp,
                        checked=stamp,
                        entries=len(rows),
                        etag=resp.headers.get("etag"),
                        url=url,
                        failures=0,
                    )
                    return
                except Exception as exc:
                    code = (
                        exc.response.status_code
                        if isinstance(exc, httpx.HTTPStatusError)
                        else None
                    )
                    status = (
                        "parsing failed"
                        if isinstance(exc, (ValueError, KeyError, TypeError))
                        else "collection failed"
                    )
                    health[name] = dict(
                        old,
                        status=status,
                        error=code or type(exc).__name__,
                        checked=stamp,
                        url=url,
                        failures=old.get("failures", 0) + 1,
                    )
                    if code in (401, 403, 404, 429):
                        break
                    if n < limits["retries"]:
                        await asyncio.sleep(2**n)

        async def arxiv():
            for name, url in feeds.items():
                if "arxiv.org" in url:
                    await fetch(name, url)
                    await asyncio.sleep(3.2)

        await asyncio.gather(
            arxiv(), *(fetch(k, v) for k, v in feeds.items() if "arxiv.org" not in v)
        )
        queries = (
            config["queries"]
            + list(rotating_queries(today))
            + [
                v
                for k, v in config["alternatives"].items()
                if health[k].get("failures")
            ]
        )
        for query in queries:
            params = {
                "query.bibliographic": query,
                "rows": limits["rows"],
                "filter": f"from-pub-date:{today - timedelta(days=days - 1)},until-pub-date:{today}",
            }
            await fetch(
                "Crossref · " + query,
                "https://api.crossref.org/works?" + urlencode(params),
                True,
            )
            await asyncio.sleep(1)
    write(
        ".aim4r/check.json",
        {k: h for k, h in health.items() if h.get("checked") == stamp},
    )


if __name__ == "__main__":
    import sys

    asyncio.run(collect(int(sys.argv[1]) if len(sys.argv) > 1 else 7))
