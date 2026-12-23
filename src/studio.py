"""Generate a private, standalone reading and writing desk."""

import json
import os
from pathlib import Path

from .discovery import read, today


def build(root):
    if os.getenv("CI"):
        raise RuntimeError("Private build disabled in CI")
    root = Path(root)
    if root.resolve().is_relative_to(Path("docs").resolve()):
        raise ValueError("Private output inside docs")
    custom = read(root / "angles.json", {})
    items = []
    for case in read("docs/_data/cases.json"):
        zh = case["zh"]
        items.append(
            dict(
                key=case["slug"],
                title=zh["title"],
                question=case["question"],
                ask=zh["ask"],
                evidence=zh["evidence"],
                limit=zh["limit"],
                test=zh["test"],
                sources=case["sources"],
                draft=custom.get(case["slug"], ""),
            )
        )
    briefs = read("docs/weekly-brief.json")
    for issue in briefs["issues"]:
        for row in issue["snapshot"]:
            analysis = row["analysis"]
            zh = analysis["zh"]
            en = analysis["en"]
            items.append(
                dict(
                    key=issue["date"] + "-" + row["id"],
                    title=zh[0],
                    question=analysis["question"],
                    ask=zh[7],
                    evidence=zh[3],
                    limit=zh[4] + " " + zh[12],
                    test=zh[8],
                    sources=[{k: row[k] for k in ("url", "date", "access", "title")}],
                    draft=custom.get(row["id"], en[9] + " " + en[7] + " " + row["url"]),
                )
            )
    records = read("docs/research-stream.json")["records"]
    used = {ref["url"] for item in items for ref in item["sources"]}
    # Unanalysed leads are reading assignments only, including weeks without a provider.
    for pillar in [
        "circularity",
        "manufacturing",
        "materials",
        "people",
        "economics",
        "science",
        "physical",
    ]:
        group = [r for r in records if r["url"] not in used and r["pillar"] == pillar]
        if group:
            row = max(group, key=lambda r: (r["date"], r["score"]))
            items.append(
                dict(
                    key="lead-" + row["id"],
                    title=row["title"],
                    question="待核对 · " + pillar,
                    ask="该研究改变哪项工程决策？原文是否提供了合适的对照？",
                    evidence="索引摘录，写作前须核对原文。 " + row["summary"],
                    limit="尚未完成证据评估。",
                    test="记录验证单位、基线、失败条件和未报告项。",
                    sources=[{k: row[k] for k in ("title", "url", "date", "access")}],
                    draft="",
                )
            )
    # Preserve the identities of past assignments for later recall after the feed changes.
    roster = root / ".studio-leads.json"
    archived = read(roster, {})
    for item in items:
        if item["key"].startswith("lead-"):
            archived[item["key"]] = item
    current = {i["key"] for i in items}
    items.extend(v for k, v in archived.items() if k not in current)
    for item in items:
        item["current"] = item["key"] in current
    root.mkdir(exist_ok=True, parents=True)
    from .discovery import write

    write(roster, archived)
    payload = json.dumps(items, ensure_ascii=False).replace("<", "\\u003c")
    html = (
        Path("scripts/studio.html")
        .read_text()
        .replace("BUILD_DATE", str(today))
        .replace("ITEM_DATA", payload)
    )
    root.mkdir(exist_ok=True, parents=True)
    file = root / "Studio.html"
    if file.exists() and not file.read_text().startswith(
        "<!doctype html><!-- AIM4R generated -->"
    ):
        raise ValueError("Refusing to overwrite an unrelated file")
    file.write_text(html)
