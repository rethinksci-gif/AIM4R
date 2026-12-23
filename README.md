# AIM4R · AI, Materials & the Physical World

A research intelligence project by [RethinkSciLab](https://x.com/RethinkSciLab). [Website](https://rethinksci-gif.github.io/AIM4R/) · [Method](docs/method.md) · [Baseline and limitations](design/aim4r-audit.md)

Follow the evidence. Understand the mechanisms. Question the assumptions. Explore the industrial implications.

## Run locally

Use Python 3.11+ and uv from the repository root. The static site uses GitHub Pages Jekyll, Cayman, jekyll-feed and jekyll-seo-tag. Keep the existing private data/config.json untouched.

```bash
uv sync --extra dev --frozen
uv run python -m src.intelligence                 # last seven days
uv run python -m src.intelligence --weekly        # Stockholm edition date
uv run python -m src.intelligence --monthly --days 30
uv run python -m src.intelligence --days 90       # bounded backfill
uv run python -m src.intelligence --cached --days 90  # replay the matching local fetch
uv run python scripts/verify_indexes.py
uv run pytest
```

For a complete local archive restore the published posts and run ledger as the workflow does. This reads the public branch. Start from a clean checkout and keep any local drafts separate.

```bash
git fetch --depth=1 origin gh-pages
git archive FETCH_HEAD _posts _data/aim4r_history.json | tar --skip-old-files -x -C docs
jekyll build -s docs -d /tmp/aimsite/AIM4R
uv run python scripts/verify_indexes.py /tmp/aimsite/AIM4R
python3 -m http.server 4189 --bind 127.0.0.1 --directory /tmp/aimsite
# In another terminal with Playwright and Chromium installed
node scripts/check_site.cjs
```

Preview at http://127.0.0.1:4189/AIM4R/. Historical posts stay in gh-pages. The original CLI remains available via `uv run horizon --config data/config.material-intel.json` with its existing environment. It uses a different editorial rubric and may call a paid provider.

## Editorial controls

- Edit `data/config.material-intel.json` for existing RSS and DeepSeek compatibility. Add a verified public RSS or Atom URL under feeds in `data/intelligence.json`. Check response format, dates, terms and relevance first. Run `uv run python scripts/check_sources.py --probe-pages` for legacy sources, then run v2 and inspect source-health.json. Add the source to the institution mapping in data/intelligence.json only after verifying ownership. Set query phrases, technology and topic expressions, seven weights, 56-day targets and limits in intelligence.json. Two search targets rotate each day from data/discovery-targets.txt. They are search phrases, not live integrations. Crossref alternatives are keyword searches and do not guarantee journal coverage.
- Screening uses normalized lexical proxies and source-access gates. A research record may have unknown peer review. A score describes selection relevance. It cannot certify evidence. The first release includes a separate set of dated institutional readings in data/reviewed.json. Link a reviewed bilingual analysis to its canonical URL and content hash in data/briefs.json. Use the existing array order defined in src/brief.py. Record cross-source readings in data/synthesis.json with exact record IDs. The generic synthesis only compares coverage and open issues.
- Append `English|中文|pillar` to data/questions.txt. Keep existing line numbers stable. The local and public JSON preserve review history. Related leads are not directional proof. Review support and contradictions manually.
- Public schema 2 uses id, family, source hash, dates, provenance, access, evidence and maturity separately. Evidence offsets are text search hints in the normalized source. The hash identifies the matching title and body. Missing fields are unknown. See docs/research-stream.json and .md, weekly-brief.json (immutable snapshots), research-questions.json, institutions.json, monthly.json, source-health.json and feed-{en,zh}.xml. Versions of an arXiv URL share an identifier. A cited primary URL or matching normalized title helps cluster reports. Check uncertain matches manually.
- Full-text retrieval and quotation verification in Horizon remain available separately. V2 generally reads abstracts and official summaries. Daily checks use a bounded feed cache with conditional requests, per-source backoff and last-success data. Never commit .aim4r. If checking fails, inspect the status and previous success before rerunning. HTTP 403 and 429 stop that source. Do not circumvent access controls. During an outage keep published records and restore missing indexes from gh-pages. Confirm data consistency before retrying deployment.

## Private research

```bash
uv run python -m src.vault
uv run python -m src.vault --ingest 2612.34004
uv run python -m src.vault --ingest 10.26434/chemrxiv.15013837/v1
uv run python -m src.vault --ingest https://news.mit.edu/2026/new-form-memory-helps-robots-learn-complex-skills-1201
uv run python -m src.vault --ingest /path/to/private.json
```

Only request public URLs where permitted. JSON extracts use title, date (YYYY-MM-DD), text and optional url, authors, access, source and type. The Inbox retains unclassified material for inspection. Local ingestion uses the same screening and never submits private content to a provider. The Obsidian vault under research-vault/AIM4R contains generated Markdown, linked cards and local JSON writing ideas. Existing notes are never overwritten. Move older generated copies aside to regenerate. The vault command rejects CI. No posting or X credentials are used.

## Scheduling and cost

daily-summary.yml runs at 05:15 UTC. The Python clock uses Europe/Stockholm including DST. Daily discovery, Monday selection and first-of-month reviews also have dispatch options. The workflow restores gh-pages state, verifies indexes and publishes docs only on success. deploy-docs.yml serializes documentation releases and retains live indexes. Changes here have no effect on existing automation until pushed by the maintainer.

No key is required for discovery. Paid calls default to zero. To opt in to provider-generated briefs set a positive per-run cost_usd and a conservative max_usd_per_million covering input and output in data/intelligence.json, and configure DEEPSEEK_API_KEY in the environment. The existing provider, base URL and model are read from the Horizon production config. Token and cost reservation uses conservative per-call limits. Set rates to zero if pricing is unknown. Unavailable, invalid or over-budget analysis leaves a dated shortlist under Insights. The last substantive edition stays available. Automated text still needs technical review. No automatic fact or retraction verification is implied.

Based on [Horizon](https://github.com/Thysrael/Horizon) under the MIT license.

## Engineering decisions and private practice

Three bilingual case notes at `/AIM4R/notes/` link a decision to original research, limitations and a proposed test. Each language has a standalone URL with its own title and description. To add a case, edit `docs/_data/cases.json`, cite public record IDs, verify the evidence against the source, then run `uv run python scripts/build_cases.py` and rebuild Jekyll. Keep the case slug stable. Numerical values for the split comparison live in `docs/_data/splits.json`.

Run `uv run python -m src.vault` and open `research-vault/AIM4R/Studio.html` directly in a browser. This generated local file contains no analytics or publishing integration. It combines the cases, dated brief snapshots and one additional reading lead per represented pillar. Optional private `angles.json` maps case slugs or record IDs to draft text. Never place the vault under docs or serve the project root.

1. Write a prediction and a falsifier before revealing evidence. Check the original and separate reported results from proposed tests.
2. Edit the argument, counterexample and draft. Copying is manual. Check the final text, source, platform length and confidentiality before using it.
3. For a published piece, enter the date and comparable discussion counts. A blank is unknown. A zero is observed. These topic totals describe the posts you logged and cannot establish audience preference.
4. Save the revised judgment. After seven days the exercise appears under 待复习 when the file is opened. No reminder is sent. Earlier answers remain in the exercise history.
5. The browser stores your edits locally. Browser storage for file URLs varies. Export the private JSON regularly and before changing path, browser or device. Restoring replaces matching records after confirmation. Markdown export is a separate download for Obsidian. Treat backups and downloads as private.

For browser verification run `node scripts/check_studio.cjs` after building the vault and serving the public site as described above. The test uses an isolated browser context and checks that no network requests leave the local desk.

### Weekly focus

Studio opens the highest-priority exercise and shows up to three suggested actions. Due recall comes first, followed by changed feedback, unfinished predictions, published work awaiting review, the three engineering cases, brief readings and current unanalysed leads. The queue is rule-based. Feedback is entered by the reader. Repeating the same counts after review does not signal new evidence. For ordinary reading tasks the queue avoids repeating a question. Archived leads remain accessible for recall. Export the current plan as Markdown for a dated snapshot before beginning. The batch exercise stores the first choice with the review, so later attempts can be compared. Existing backups remain compatible.
