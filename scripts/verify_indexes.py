"""Fail closed before publication, optionally checking a built Jekyll site."""

import json
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

from bs4 import BeautifulSoup

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("docs")


def index(k):
    obj = json.loads((root / (k + ".json")).read_text())
    assert obj["schema"] == 2
    return obj


records = index("research-stream")["records"]
ids = {r["id"] for r in records}
assert records and len(ids) == len(records)
for r in records:
    assert r["reason"] and r["access"] != "metadata only"
    assert all(
        urlsplit(s).scheme in ["https", "http"] for s in [r["url"], *r["related"]]
    )
for q in index("research-questions")["questions"].values():
    assert set(q["related"] + q["candidates"]) <= ids
for issue in index("weekly-brief")["issues"]:
    assert set(issue["ids"]) <= ids
    for lang in ["zh", "en"]:
        assert len(issue["summary"][lang]) == 6
        if len(sys.argv) == 1:
            assert (
                root / "_posts" / (issue["date"] + "-brief-" + lang + ".md")
            ).exists()
assert not any(
    p.name
    in (
        "Writing-Ideas",
        "research-vault",
        ".aim4r",
        "Inbox",
        "Studio.html",
        "angles.json",
    )
    for p in root.rglob("*")
)
if len(sys.argv) > 1:
    for f in ["feed-en.xml", "feed-zh.xml", "feed.xml"]:
        ElementTree.parse(root / f)
    for page in [
        root / "index.html",
        root / "method.html",
        root / "library.html",
        root / "archive.html",
        *root.glob("notes/*.html"),
        *root.glob("20*/*/*/*brief*.html"),
    ]:
        html = BeautifulSoup(page.read_text(), "html.parser")
        for link in html.select("a[href],script[src],link[href],img[src]"):
            u = urlsplit(link.get("href") or link["src"])
            if u.scheme or u.netloc:
                continue
            if u.path.startswith("/"):
                assert u.path.startswith("/AIM4R/"), u
            target = (
                root / unquote(u.path[7:])
                if u.path.startswith("/")
                else page.parent / unquote(u.path)
            )
            assert target.exists(), target
print("Verified", len(ids), "public records")
