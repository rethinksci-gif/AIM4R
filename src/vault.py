"""Private-only Markdown vault and research inbox. Never used by Pages."""

import argparse
import asyncio
import json
import os
import re
from pathlib import Path

import httpx
from bs4 import BeautifulSoup

from .discovery import cross, digest, read, safe_request, today, write
from .screen import classify

root = Path("research-vault/AIM4R")


def note(folder, key, title, text):
    file = root / folder / (key + ".md")
    file.parent.mkdir(parents=True, exist_ok=True)
    if not file.exists():
        file.write_text(
            "---\ntitle: "
            + json.dumps(title, ensure_ascii=False)
            + "\ngenerated: "
            + str(today)
            + "\n---\n\n# "
            + title
            + "\n\n"
            + text
            + "\n"
        )


def export():
    from .studio import build

    build(root)
    rows = {r["id"]: r for r in read("docs/research-stream.json")["records"]}
    for k, r in rows.items():
        inst = r["institution"]
        body = f"{r['date']} · {r['access']} · {r['evidence']}\n\n{r['url']}\n\n{r['summary']}"
        if inst:
            body += f"\n\n[[{inst}]]"
        if "analysis" in r:
            body += f"\n\n[[{r['analysis']['question']}]] · [[Insight-{k}]]"
        note("Papers", k, r["title"], body)

    def links(ids):
        return "\n".join(f"- [[{k}|{rows[k]['title']}]]" for k in ids if k in rows)

    for k, q in read("docs/research-questions.json")["questions"].items():
        note(
            "Research-Questions",
            k,
            q["en"],
            q["zh"] + "\n\n" + links(q["related"] + q["candidates"]),
        )
    for k, v in read("docs/institutions.json")["institutions"].items():
        note("Institutions", k, k, links(v["ids"]))
    for dt, v in read("docs/monthly.json", {}).get("reviews", {}).items():
        note(
            "Monthly-Reviews",
            "Month-" + dt,
            dt,
            links(v["priorities"]) + "\n\n" + json.dumps(v["pillars"]),
        )
    for issue in read("docs/weekly-brief.json")["issues"]:
        dt = issue["date"]
        dt += "-" + digest(",".join(issue["ids"]))[:6]
        note(
            "Weekly-Briefs",
            "Brief-" + dt,
            dt,
            "\n\n".join(issue["summary"]["en"]) + "\n\n" + links(issue["ids"]),
        )
        ideas = []
        for i, r in enumerate(issue["snapshot"]):
            k = r["id"]
            a = r["analysis"]["en"]
            fields = {
                "Core insight": a[9],
                "Assumption (inferred)": a[10],
                "Evidence": a[3],
                "Interpretation": a[11],
                "Counterargument": a[12],
                "Missing evidence": a[4],
                "Opportunity": a[8],
                "Discussion": a[7],
                "Writing direction": a[0],
            }
            note(
                "Insight-Cards",
                "Insight-" + k,
                r["title"],
                f"[[{k}]] · {r['url']}\n\n"
                + "\n\n".join("## " + h + "\n" + v for h, v in fields.items()),
            )
            context = dict(
                source=r["url"],
                evidence=a[3],
                limitations=a[4],
                argument=a[11],
                alternative=a[12],
                follow_up=a[8],
            )

            def add(kind, idea):
                ideas.append(dict(kind=kind, idea=idea, **context))

            if i < 3:
                add("Angle", a[9] + " " + a[11])
                add("Discussion", a[7])
            if i < 2:
                add("Counterargument", a[10] + " " + a[12])
            if not i:
                add(
                    "Outline",
                    "\n".join(
                        f"{j}. {a[n]}" for j, n in enumerate([0, 2, 3, 12, 4, 8], 1)
                    ),
                )
                add("Research project", a[7] + " " + a[8])
            draft = a[9] + " " + a[7] + " " + r["url"]
            if i < 5 and len(draft) <= 280:
                add("X draft", draft)
        note(
            "Writing-Ideas",
            "Ideas-" + dt,
            dt,
            "\n\n".join(
                "## "
                + v["kind"]
                + "\n"
                + v["idea"]
                + "\n\n"
                + "\n\n".join("**" + k + "** " + s for k, s in list(v.items())[2:])
                for v in ideas
            ),
        )
        path = root / "Writing-Ideas" / (dt + ".json")
        if not path.exists():
            write(path, ideas)


async def ingest(value):
    if not value.startswith(("https://", "http://")) and Path(value).is_file():
        row = read(value)
    else:
        value = re.sub("^arXiv:", "", value, flags=re.I)
        if re.fullmatch(r"\d{4}\.\d{4,5}(v\d+)?", value):
            value = "https://arxiv.org/abs/" + value
        if value.startswith("10."):
            value = "https://api.crossref.org/works/" + value
        async with httpx.AsyncClient(timeout=25) as client:
            response = await safe_request(client, "GET", value)
            response.raise_for_status()
        if value.startswith("https://api.crossref.org/works/"):
            row = cross(response.json()["message"])
        else:
            soup = BeautifulSoup(response.content, "html.parser")
            body = soup.select_one("blockquote.abstract,article,main")
            meta = soup.select_one(
                'meta[property="article:published_time"],meta[name="citation_date"],time[datetime]'
            )
            dt = (
                (meta.get("content") or meta.get("datetime"))[:10].replace("/", "-")
                if meta
                else None
            )
            row = dict(
                title=soup.title.get_text(strip=True),
                url=value,
                text=body.get_text(" ", strip=True) if body else "",
                date=dt,
                access="partial text" if body else "metadata only",
            )
    if not row:
        raise ValueError("Provide a dated local extract")
    row.setdefault("access", "partial text")
    local_only = not row.get("url")
    if local_only:
        row["url"] = "https://example.invalid/" + digest(row["title"])
    result = classify(row)
    path = root / "Inbox" / (digest(row["url"])[:16] + ".json")
    if local_only:
        row.pop("url")
        if result:
            result["url"] = None
    if not path.exists():
        write(path, dict(input=row, screen=result))
    return result


if __name__ == "__main__":
    if os.getenv("CI"):
        raise SystemExit("Local use only")
    os.umask(0o077)
    parser = argparse.ArgumentParser()
    parser.add_argument("--ingest")
    args = parser.parse_args()
    if args.ingest:
        asyncio.run(ingest(args.ingest))
    else:
        export()
