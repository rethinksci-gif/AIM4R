"""Resolve stable public references. Never read the private vault."""

import json
from pathlib import Path

root = Path("docs")
path = root / "_data/cases.json"
records = {
    r["id"]: r
    for r in json.loads((root / "research-stream.json").read_text())["records"]
}
cases = json.loads(path.read_text())
for case in cases:
    case["sources"] = [
        {k: records[i][k] for k in ("title", "url", "date", "access")}
        for i in case["ids"]
    ]
    for lang in ("zh", "en"):
        data = case[lang]
        meta = dict(
            layout="default",
            lang=lang,
            case_id=case["slug"],
            title=data["title"],
            description=data["intro"],
        )
        front = "\n".join(
            f"{key}: {json.dumps(value, ensure_ascii=False)}"
            for key, value in meta.items()
        )
        (root / "notes" / f"{case['slug']}-{lang}.html").write_text(
            "---\n" + front + "\n---\n{% include case.html %}\n"
        )
path.write_text(json.dumps(cases, ensure_ascii=False, indent=2) + "\n")
