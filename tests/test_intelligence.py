"""MOCK evaluation snippets. No provider or network calls."""

import asyncio
from types import SimpleNamespace

import pytest

from src import vault
from src.brief import analyze, synthesis, valid
from src.discovery import limits, parse_feed, read, timedelta, today
from src.intelligence import combine, recent
from src.screen import classify, select


def row(**overrides):
    data = dict(
        title="Machine learning for injection molding process control",
        text="In manufacturing we compare a new neural model with a baseline on 100 test runs. A held-out validation shows a failure under distribution shift and a trade-off in operating cost and transfer to unseen conditions.",
        date=str(today),
        url="https://example.org/p",
        access="abstract",
    )
    return classify(data | overrides)


@pytest.mark.parametrize(
    "title,expected",
    [
        ("AI for polymer processing", "materials"),
        ("工业人工智能 注塑工艺优化", "manufacturing"),
        ("机器学习 再生塑料 质量预测", "circularity"),
        ("World models for physical reasoning", "physical"),
        ("Bayesian optimization in self-driving laboratories", "science"),
        ("AI manufacturing productivity", "economics"),
        ("AI and tacit knowledge", "people"),
    ],
)
def test_pillars(title, expected):
    assert row(title=title, text="")["pillar"] == expected


def test_gates():
    assert not row(title="AI entertainment news", text="Movie awards")
    assert not row(title="Buy now AI robot")
    assert not row(url="javascript:alert(1)")
    assert row(access="metadata only")["status"] == "queue"
    assert row(text="AI wins 100%")["status"] == "queue"
    assert row()["status"] == "stream"
    assert row()["maturity"] == "Unknown"
    assert row()["scores"]["evidence"] <= 0.6
    assert row(vendor=True)["evidence"] == "industrial self-report"
    assert row(type="expert prediction")["maturity"] == "N/A"
    assert row(title="Negative results in AI manufacturing")["type"].startswith(
        "negative"
    )
    assert row(text="We evaluate in simulation")["maturity"] == "M1"


def test_duplicate_announcement():
    paper = row(url="https://arxiv.org/abs/2612.11111v2")
    release = row(related=["https://arxiv.org/abs/2612.11111v1"])
    assert len(select([paper, release], [], 5)) == 1
    assert combine(dict(paper, analysis={"en": []}), paper)["analysis"] == {"en": []}
    assert not synthesis([])
    assert not select([], [], 8)


def test_window():
    assert recent(row(), 7)
    for offset in [-7, 1]:
        assert not recent(row(date=str(today + timedelta(days=offset))), 7)


def test_feed():
    xml = b'<rss version="2.0"><channel><item><title>X</title><link>https://example.org</link><pubDate>Wed, 23 Dec 2026 10:00:00 GMT</pubDate></item></channel></rss>'
    assert parse_feed(xml)[0]["date"] == "2026-12-23"
    with pytest.raises(ValueError):
        parse_feed(b"<html>Access blocked</html>")


def test_parallel():
    card = dict(question="Q04", en=["5 MPa"] * 13, zh=["5 MPa"] * 13)
    assert valid(card, "5 MPa")
    assert not valid(card, "55 MPa")
    card["zh"][2] = "5 GPa"
    assert not valid(card, "5 MPa")
    assert not valid({}, "")
    for card in read("data/briefs.json").values():
        assert valid(card, " ".join(card["en"]))


@pytest.mark.parametrize("failure", [True, False])
def test_provider(monkeypatch, failure):
    def create(**kwargs):
        if failure:
            raise RuntimeError("unavailable")
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="{}"))]
        )

    monkeypatch.setenv("DEEPSEEK_API_KEY", "mock")
    monkeypatch.setitem(limits, "cost_usd", 1)
    monkeypatch.setitem(limits, "max_usd_per_million", 1)
    monkeypatch.setattr(
        "openai.OpenAI",
        lambda **kw: SimpleNamespace(
            chat=SimpleNamespace(completions=SimpleNamespace(create=create))
        ),
    )
    r = row()
    assert analyze([r], {r["id"]: "x" * 500})["failed"] == 1
    assert "analysis" not in r


def test_private(tmp_path, monkeypatch):
    monkeypatch.setattr(vault, "root", tmp_path)
    monkeypatch.delenv("CI", raising=False)
    vault.export()
    file = next((tmp_path / "Papers").glob("*.md"))
    file.write_text("personal")
    vault.export()
    assert file.read_text() == "personal"
    assert list((tmp_path / "Writing-Ideas").glob("*.json"))


def test_archive_and_snapshots():
    rs = read("docs/research-stream.json")["records"]
    assert len([r for r in rs if r.get("archive")]) >= 21
    assert all(r["access"] != "metadata only" for r in rs)
    assert len(read("docs/research-questions.json")["questions"]) >= 15
    for issue in read("docs/weekly-brief.json")["issues"]:
        assert len({r["family"] for r in issue["snapshot"]}) == len(issue["ids"])


def test_public_source_failures(tmp_path, monkeypatch):
    import httpx

    from src import discovery

    async def blocked(client, method, url, **kwargs):
        return httpx.Response(403, request=httpx.Request("GET", url))

    monkeypatch.setattr(discovery, "safe_request", blocked)
    monkeypatch.setattr(discovery, "legacy", {"sources": {"rss": []}})
    monkeypatch.setattr(
        discovery,
        "config",
        dict(
            feeds={"Blocked": "https://example.org/feed"}, queries=[], alternatives={}
        ),
    )
    monkeypatch.setattr(discovery, "rotating_queries", lambda day: [])
    monkeypatch.chdir(tmp_path)
    asyncio.run(discovery.collect(7))
    assert read(".aim4r/check.json")["Blocked"]["error"] == 403


def test_local_extract(tmp_path, monkeypatch):
    from src.discovery import write

    monkeypatch.setattr(vault, "root", tmp_path / "local")
    path = tmp_path / "extract.json"
    write(
        path,
        dict(
            title="AI injection molding",
            date=str(today),
            text="A short private abstract",
        ),
    )
    assert asyncio.run(vault.ingest(str(path)))["status"] == "queue"
    assert list((tmp_path / "local" / "Inbox").glob("*.json"))


def test_rotating_targets():
    from src.discovery import rotating_queries

    assert list(rotating_queries(today)) != list(
        rotating_queries(today + timedelta(days=1))
    )


def test_bootstrap_traceability():
    cards = read("data/briefs.json")
    rows = {
        r["url"]: r for r in read("docs/weekly-brief.json")["issues"][-1]["snapshot"]
    }
    for url, card in cards.items():
        if url in rows:
            assert rows[url]["hash"] == card["source_hash"]
            assert rows[url]["analysis"]["en"] == card["en"]
            assert rows[url]["analysis"]["zh"] == card["zh"]
    assert any("2612.34004" in url for url in rows)


def test_private_studio(tmp_path, monkeypatch):
    from src.studio import build
    from src.discovery import write

    monkeypatch.setenv("CI", "true")
    with pytest.raises(RuntimeError):
        build(tmp_path)
    monkeypatch.delenv("CI")
    with pytest.raises(ValueError):
        build("docs")
    write(tmp_path / "angles.json", {"batch": "</script><img src=x>"})
    build(tmp_path)
    html = (tmp_path / "Studio.html").read_text()
    assert "</script><img" not in html
    assert "default-src 'none'" in html
    assert "ITEM_DATA" not in html


def test_engineering_cases():
    import re

    rows = {r["id"]: r for r in read("docs/research-stream.json")["records"]}
    for case in read("docs/_data/cases.json"):
        assert case["question"] in read("docs/research-questions.json")["questions"]
        assert [rows[i]["url"] for i in case["ids"]] == [
            ref["url"] for ref in case["sources"]
        ]
        for field in case["zh"]:
            numbers = lambda lang: sorted(
                re.findall(r"\d+(?:\.\d+)?%?", case[lang][field])
            )
            assert numbers("en") == numbers("zh")
