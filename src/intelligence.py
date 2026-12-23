"""Run from repository root with python -m src.intelligence."""

import argparse
import asyncio
import re
from collections import Counter
from pathlib import Path

from bs4 import BeautifulSoup

from .brief import analyze, post, synthesis
from .discovery import (
    cache,
    collect,
    config,
    date,
    digest,
    limits,
    read,
    stamp,
    today,
    write,
)
from .screen import canonical, classify, select


def archive():
    for path in sorted(Path("docs/_posts").glob("*-summary-en.md")):
        soup = BeautifulSoup(path.read_text(), "html.parser")
        for p in soup.select("article.pick"):
            link = p.select_one(".read-original")
            m = re.search(r"Published (\d{4}-\d\d-\d\d)", p.get_text())
            if not link or not m:
                continue
            summary = (
                p.select_one(".pick-why")
                .get_text(" ", strip=True)
                .removeprefix("Why read it ")
            )
            text = p.select_one(".pick-body").get_text(" ", strip=True)
            row = dict(
                title=p.h3.get_text(),
                url=link["href"],
                date=m[1],
                source="AIM4R archive · arXiv",
                text=text,
                summary=summary,
                access="full text" if p.select_one(".read-fulltext") else "abstract",
                reviewed=True,
            )
            r = classify(row) or classify(dict(row, pillar="materials"))
            if r:
                r["archive"] = path.name[:10]
                r["first_seen"] = r["archive"]
                yield r


def recent(r, days):
    return 0 <= (today - date.fromisoformat(r["date"])).days < days


def combine(old, new):
    if not old:
        return new
    if old.get("analysis") and old["hash"] != new["hash"]:
        new["prior_analysis"] = old["analysis"]
    if old.get("archive") and not new.get("archive"):
        new["archive"] = old["archive"]
    if old.get("versions"):
        new["versions"] = old["versions"]
    if old["hash"] == new["hash"]:
        for k in ["analysis", "maturity", "reason"]:
            if k in old:
                new[k] = old[k]
    else:
        new["versions"] = list(dict.fromkeys(old.get("versions", []) + [old["hash"]]))
    new["first_seen"] = old["first_seen"]
    return new


def generate(days, weekly, monthly):
    previous = read("docs/research-stream.json", {}).get("records", [])
    rows = {r["id"]: r for r in previous}
    for r in archive():
        if r["id"] not in rows or rows[r["id"]]["source"].startswith("AIM4R archive"):
            rows[r["id"]] = r
    bodies = {}
    health = read(".aim4r/check.json", {})
    if not health:
        raise RuntimeError("No source checks. Run collection before --cached.")
    stages = Counter()
    unique = set()
    queue = {}
    for name, h in health.items():
        if h.get("failures") or h.get("checked") != h.get("last_success"):
            continue
        if not (cache / (digest(name) + ".json")).exists():
            raise RuntimeError("Missing feed cache")
        items = read(cache / (digest(name) + ".json"), [])
        counts = Counter()
        for item in items:
            counts["dated"] += 1
            if not recent(item, days):
                continue
            counts["window"] += 1
            unique.add(item.get("doi") or canonical(item["url"]))
            r = classify(dict(item, source=name))
            if not r:
                continue
            counts["matched"] += 1
            key = r["id"]
            if r["status"] == "queue":
                queue[key] = r
                continue
            counts["qualified"] += 1
            if key not in rows:
                counts["new"] += 1
            if key in bodies:
                continue
            r["last_checked"] = h["last_success"]
            rows[key] = combine(rows.get(key), r)
            bodies[key] = item["text"]
        h.update(
            counts=dict(counts),
            status="checked"
            if counts["new"]
            else "no new articles"
            if counts["qualified"] or not counts["window"]
            else "no qualifying articles",
        )
        stages.update(counts)
    write(".aim4r/queue.json", queue)
    for i in read("data/reviewed.json"):
        r = classify(dict(i, reviewed=True))
        rows[r["id"]] = combine(rows.get(r["id"]), r)
    # Keep separate reports but link shared titles and primary identifiers.
    aliases = {}
    for r in rows.values():
        title = re.sub(r"[^\w]", "", r["title"].casefold())
        if len(title) > 30:
            r["family"] = aliases.setdefault(title, r["family"])
    old = read("docs/weekly-brief.json", {}).get("issues", [])
    recent_ids = {
        k
        for i in old
        if (today - date.fromisoformat(i["date"])).days < 56
        for k in i["ids"]
    }
    history = [rows[k] for k in recent_ids if k in rows]
    families = {r["family"] for r in history}
    window = [r for r in rows.values() if recent(r, 7) and r["family"] not in families]
    candidates = select(window, history, limits["weekly"])
    curated = [r for r in window if r["url"] in read("data/briefs.json")]
    stats = analyze(
        curated + ([r for r in candidates if r not in curated] if weekly else []),
        bodies,
    )
    stats["selected_last_56_days"] = dict(Counter(r["pillar"] for r in history))
    for issue in old:
        issue.setdefault("snapshot", [rows[k] for k in issue["ids"]])
    if weekly and not any(i["date"] == str(today) for i in old):
        chosen = select(
            [r for r in window if "analysis" in r], history, limits["weekly"]
        )
        if chosen:
            summary = synthesis(chosen)
            post(chosen, summary)
            old.insert(
                0,
                dict(
                    date=str(today),
                    ids=[r["id"] for r in chosen],
                    snapshot=chosen,
                    summary=summary,
                ),
            )
    if not rows:
        raise RuntimeError("No valid records, preserving previous edition")

    def export(name, **payload):
        write("docs/" + name + ".json", dict(schema=2, **payload))

    records = sorted(rows.values(), key=lambda r: (r["date"], r["score"]), reverse=True)
    export("research-stream", records=records, targets=config["targets"])
    # Standalone Markdown export. Avoid Liquid or embedded HTML.
    from html import escape

    public = ["# AIM4R · Research stream", ""]
    for r in records:
        public.extend(
            [
                r["date"] + " · " + r["pillar"] + " · " + r["access"],
                "",
                escape(r["title"]),
                "",
                "<" + r["url"] + ">",
                "",
            ]
        )
    Path("docs/research-stream.md").write_text("\n".join(public))
    watch = read("docs/weekly-brief.json", {}).get("watch", [])
    if weekly and not any(i["date"] == str(today) for i in old):
        watch = [
            dict(
                date=str(today),
                status="analysis failed" if stats["failed"] else "screening only",
                ids=[r["id"] for r in candidates],
            )
        ] + [w for w in watch if w["date"] != str(today)]
    export("weekly-brief", issues=old, watch=watch)
    institutions = {}
    for r in records:
        if r["institution"]:
            institutions.setdefault(r["institution"], []).append(r["id"])
    export(
        "institutions",
        institutions={
            k: dict(ids=v, mode="feed" if k in health else "curated")
            for k, v in institutions.items()
        },
    )
    qs = read("docs/research-questions.json", {}).get("questions", {})
    for n, line in enumerate(Path("data/questions.txt").read_text().splitlines(), 1):
        en, zh, pillar = line.split("|")
        k = f"Q{n:02}"
        q = qs.setdefault(k, dict(en=en, zh=zh, reviews=[]))
        links = [
            r
            for r in records
            if r.get("analysis", r.get("prior_analysis", {})).get("question") == k
        ]
        q["related"] = [r["id"] for r in links]
        q["candidates"] = [
            r["id"] for r in records if pillar in r["domains"] and r not in links
        ][:5]
        if (
            (weekly or monthly)
            and links
            and (not q["reviews"] or q["reviews"][-1]["related"] != q["related"])
        ):
            a = links[0].get("analysis") or links[0]["prior_analysis"]
            q["reviews"].append(
                dict(
                    date=str(today),
                    related=q["related"],
                    added=sorted(
                        set(q["related"])
                        - set(q["reviews"][-1]["related"] if q["reviews"] else [])
                    ),
                    support=[],
                    contradictions=[],
                    **{
                        lang: [a[lang][11], a[lang][4], a[lang][8]]
                        for lang in ["zh", "en"]
                    },
                )
            )
    export("research-questions", questions=qs)
    if monthly:
        reviews = read("docs/monthly.json", {}).get("reviews", {})
        group = [r for r in records if recent(r, 30)]
        reviews[str(today)] = dict(
            pillars=Counter(r["pillar"] for r in group),
            sources=Counter(r["source"] for r in group),
            evidence=Counter(r["evidence"] for r in group),
            priorities=[r["id"] for r in select(group, history, 7)],
            analysis=synthesis([r for r in group if r.get("analysis")]),
            access=Counter(r["access"] for r in group),
            questions=[k for k, q in qs.items() if q["related"]],
        )
        export("monthly", reviews=reviews)
    stages.update(
        unique=len(unique),
        stream=len(records),
        qualified_unique=len(bodies),
        weekly_pool=len(window),
    )
    export(
        "source-health",
        backfill=read("docs/source-health.json", {}).get("backfill", {}),
        sources=health,
        stages=stages,
        weekly="brief generated"
        if old and old[0]["date"] == str(today)
        else "screening only"
        if weekly
        else "not due",
        coverage="partial"
        if any(h.get("failures") for h in health.values())
        else "checked",
        analysis=stats,
        generated=stamp,
        days=days,
    )
    print(
        dict(stages),
        stats,
        Counter(r["pillar"] for r in records),
        Counter(r["type"] for r in records),
    )
    print("Latest brief", old[0]["ids"] if old else [])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--days", type=int, default=7)
    for flag in ["cached", "weekly", "monthly", "auto"]:
        p.add_argument("--" + flag, action="store_true")
    a = p.parse_args()
    if not a.cached:
        asyncio.run(collect(a.days))
    generate(
        a.days,
        a.weekly or a.auto and today.weekday() == 0,
        a.monthly or a.auto and today.day == 1,
    )
