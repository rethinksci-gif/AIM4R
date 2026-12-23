"""Conservative screening. Scores are lexical indicators, not verified claims."""

import re
from collections import Counter

from .discovery import config, digest, limits, safe, stamp, today


def canonical(url):
    url = url.split("#")[0].split("?utm_")[0].rstrip("/")
    if "arxiv.org/abs/" in url:
        return re.sub(r"v\d+$", "", url.replace("http:", "https:"))
    return url


def classify(item):
    title = item["title"]
    body = item.get("text", "")
    text = title + " " + body
    source = item.get("source", "Manual")
    hit = lambda pattern: re.search(pattern, text, re.I)
    tags = [k for k, p in config["topics"].items() if hit(p)]
    tags.sort(key=lambda k: not re.search(config["topics"][k], title, re.I))
    tech = hit(config["technology"])
    if item.get("pillar"):
        tags = list(dict.fromkeys([item["pillar"]] + tags))
    if re.search(config["exclude"], title, re.I):
        return
    if not tags or not (tech or item.get("pillar")) or not safe(item["url"]):
        return
    if hit(
        r"buy now|sponsored content|sign up today|game.changing solution"
    ) or re.search("^(retraction|correction|editorial):", title, re.I):
        return
    url = canonical(item["url"])
    related = [canonical(u) for u in item.get("related", []) if safe(u)]
    doi = item.get("doi", "").lower()
    family = doi or next(iter(related), url)
    family = re.sub(r"^https?://(dx\.)?doi.org/", "", family).lower()
    family = family.replace("https://www.nature.com/articles/", "10.1038/")
    vendor = source in ["Google DeepMind Blog", "Microsoft Research Blog"] or item.get(
        "vendor"
    )
    kind = item.get("type") or (
        "university research announcement"
        if source == "MIT News"
        else "technical report"
        if vendor
        else "preprint"
        if "arxiv.org/abs/" in url or item.get("kind") == "posted-content"
        else "research record"
    )
    if re.search(r"this review", body, re.I) and kind == "research record":
        kind = "review or perspective"
    for key, label in [
        ("replication study|negative results", "negative result or replication study"),
        ("dataset|benchmark suite|EmbodiGrade|SafeRobo", "dataset or benchmark"),
        ("open.source tool", "open-source research tool"),
        ("systematic review|perspective:", "review or perspective"),
        ("working paper", "working paper"),
        ("case study", "industrial case study"),
        ("interview", "expert interview"),
        ("policy report", "economic or policy report"),
        ("debate:", "critical analysis or debate"),
    ]:
        if (
            re.search(key, title, re.I)
            and not item.get("type")
            and source != "MIT News"
        ):
            kind = label
            break
    opinion = kind in [
        "expert interview",
        "expert prediction",
        "university seminar",
        "critical analysis or debate",
    ]
    access = item.get("access", "metadata only")
    pre = "arxiv.org/abs/" in url or kind == "preprint"
    evidence = (
        "forecast"
        if kind == "expert prediction"
        else "expert opinion"
        if opinion
        else "industrial self-report"
        if vendor
        else "preprint"
        if pre
        else item.get("evidence", "insufficient evidence")
    )
    indicators = {
        "mission": (
            1
            if any(re.search(config["topics"][k], title, re.I) for k in tags)
            else 0.65,
            tags[0],
        ),
        "evidence": (
            0.0
            if access == "metadata only"
            else 0.55
            if opinion and item.get("authors")
            else 0.6
            if hit(r"validat|experiment|compar|measur|benchmark|测试|验证|实验")
            and hit(r"\d|baseline|对照")
            else 0.3,
            access,
        ),
    }
    for k, p in dict(
        industry="factory|manufactur|industrial|production|injection mold|process control|polymer|coating|工厂|制造|注塑",
        novelty="first|new |propose|improv|introduce|novel|提出|首次",
        transfer="transfer|generaliz|unseen|cross.domain|multi.task|迁移|泛化",
        strategy="scale.up|cost|reliab|durability|efficiency|recycl|productivity|degradation|成本|效率",
        critical="limitation|fail|trade.off|uncertain|bias|error|out.of.distribution|constraint|shift|误差|失败|约束",
    ).items():
        m = hit(p)
        indicators[k] = (1 if m else 0.2, m.group() if m else "no direct signal")
    scores = {k: round(v, 3) for k, (v, _) in indicators.items()}
    w = config["weights"]
    score = round(sum(w[k] * scores[k] for k in w) / sum(w.values()), 3)
    reviewed = bool(item.get("reviewed"))
    eligible = access != "metadata only" and (
        reviewed
        or (
            len(body) >= 180
            and scores["evidence"] >= 0.5
            and score >= limits["threshold"]
            and (
                scores["mission"] == 1
                or re.search("copilot|wear and tear", title, re.I)
            )
        )
    )
    level = "N/A" if opinion or kind == "economic or policy report" else "Unknown"
    reason = (
        "Opinion or commentary" if level == "N/A" else "Validation setting unverified"
    )
    if level == "Unknown" and re.search(
        r"we (?:simulate|evaluate in simulation)|molecular dynamics simulations",
        body,
        re.I,
    ):
        level, reason = "M1", "Simulation reported. Physical performance unverified."
    identifier = digest(doi or url)[:16]
    if (
        kind == "university research announcement"
        and hit("experiment")
        and hit("compared")
    ):
        evidence = "institution-reported comparison"
    if reviewed and opinion:
        scores["authority"] = 1 if item.get("authors") else 0
        scores["specificity"] = (
            1 if item.get("event_date") or hit("factory tasks") else 0.5
        )
        scores["originality"] = None
        scores["reasoning"] = None
        scores["references"] = 1 if related else 0
    evidence_fields = {}
    for name, pattern in {
        "baseline": r"baseline|compared (with|to)|versus|对比",
        "experimental_conditions": r"experiment|tested|validation|模拟|实验",
        "reported_limitations": r"limited by|limitation|failed to|however|局限",
        "quantitative_evidence": r"\d\s*(%|MPa|GPa|hours|kWh|kg|°C)",
        "conflict_disclosure": r"conflict of interest|funded by|利益冲突",
        "system_boundary": r"system boundary|functional unit|功能单位",
    }.items():
        m = re.search(pattern, body, re.I)
        # Keep offsets and fingerprints rather than copying the original text.
        if m and access != "metadata only":
            evidence_fields[name] = dict(
                offset=m.start(), term=m.group(), location=access
            )
    return dict(
        evidence_locations=evidence_fields,
        id=identifier,
        family=digest(family)[:16],
        url=url,
        doi=doi,
        title=title,
        authors=item.get("authors", []),
        institution=item.get("institution")
        or (source if source in config["institutions"] else ""),
        source=source,
        venue=item.get("venue", ""),
        date=item["date"],
        event_date=item.get("event_date"),
        language="zh" if re.search("[一-鿿]", title) else "en",
        pillar=tags[0],
        domains=tags,
        technology=tech.group() if tech else "",
        type=kind,
        evidence=evidence,
        access=access,
        peer_review="no" if pre else "unknown",
        maturity=level,
        reason=reason,
        summary=item.get("summary") or re.split(r"(?<=[.!?。])\s+", body)[0][:310],
        related=related,
        updates=item.get("updates", []),
        scores=scores,
        explanations={k: v for k, (_, v) in indicators.items()}
        | dict(
            authority="named speaker",
            specificity="event or task identified",
            originality="unassessed",
            reasoning="unassessed",
            references="linked originals",
        )
        if opinion
        else {k: v for k, (_, v) in indicators.items()},
        score=score,
        lane="perspective"
        if opinion
        else "industry"
        if vendor or kind == "industrial case study"
        else "research",
        status="stream" if eligible else "queue",
        first_seen=str(today),
        last_checked=stamp,
        hash=digest(text),
        version=2,
    )


def select(records, history, cap):
    counts = Counter(r["pillar"] for r in history)
    lanes = Counter()
    used = set()
    out = []
    while len(out) < cap:
        options = [
            r for r in records if r["family"] not in used and r["status"] == "stream"
        ]
        if not options:
            break

        def rank(r):
            key = r["pillar"]
            return (
                int(r["score"] * 10),
                -lanes[r["lane"]],
                config["targets"][key] / 100 - counts[key] / max(1, counts.total()),
                r["score"],
                r["id"],
            )

        r = max(options, key=rank)
        used.add(r["family"])
        counts[r["pillar"]] += 1
        lanes[r["lane"]] += 1
        out.append(r)
    return out
