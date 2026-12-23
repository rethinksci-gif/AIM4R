# Baseline · 2026-12-23 · 08d66dc
The gh-pages ledger and 12 English editions contain 21 picks (17 AI materials, 4 data trust). The 21 December run 50710235436 fetched 54, screened 52 new and selected 3 materials preprints. Two feeds returned unparseable input (invalid token 15:4). No stored body establishes why. Across the ledger Nature Communications failed 11 times, npj Computational Materials 8, npj Materials Degradation 6 and NMI 4.

The live check_sources.py --probe-pages replay reached 14/15 RSS feeds. The Robot Report returned 403. All four Nature endpoints parsed, only NMI passed keywords (4). Materials arXiv retained 33/33 vs manufacturing 5/15 and automation 23/92. Some HTML expansions returned 404. GitHub release checks are separate. See data/config.material-intel.json.

Supply and AND filters already skew the pool. Four narrow searches and three tool release sources lack organizational and economic coverage. The legacy profile gates on concrete materials transfer, rewards relevance 30%, caps thin abstracts, thresholds at 6.5 and deep reads six before a 3+1 cap. These compound supply bias. Individual causal shares cannot be inferred from aggregate logs. The renderer shows selected records, with a fixed four-topic index. It does not explain the missing selections. Existing English evidence extraction and bilingual checks are retained in Horizon. The v2 pipeline adds independent screening and keeps unknowns explicit.

## Source verification

The enabled list is reproducible from the two JSON configs, the rotating search terms and the exact requests in the public health export. Three types of access were checked separately.

- [MIT AI news](https://news.mit.edu/topic/artificial-intelligence2) served a valid dated feed with official summaries and links to papers. [Crossref](https://api.crossref.org/swagger-ui/index.html) returned dated work lists, including ChemRxiv material. The [Stanford forecast](https://hai.stanford.edu/news/what-will-happen-in-ai-in-2027-eight-predictions-from-stanford-hai-experts), [seminar recap](https://hai.stanford.edu/news/from-the-workplace-to-the-world-stage-six-stanford-hai-seminars-explore-the-latest-ai-research) and [Tsinghua event](https://www.tsinghua.edu.cn/info/1180/126035.htm) were read individually. The latter is a May 7 talk reported May 11, not proof of a separate EIOT paper. Stanford supplies only the month for the selected seminar.
- [MIT robot memory](https://news.mit.edu/2026/new-form-memory-helps-robots-learn-complex-skills-1201) and [analog circuit design](https://news.mit.edu/2026/ai-driven-technique-could-help-engineers-design-analog-chips-faster-and-less-expensive-1123) have distinct article and paper dates. The December 1 and November 23 dates refer to the announcements.
- Discovery leads only include [OpenAlex](https://developers.openalex.org/api-reference/publishers), [Semantic Scholar](https://api.semanticscholar.org/api-docs/), [Europe PMC](https://dev.europepmc.org/RestfulWebService), [OpenReview](https://docs.openreview.net/getting-started/using-the-api), [NBER](https://www.nber.org/papers), SSRN, PMLR and Cambridge repositories. No dedicated adapters were validated for these. Corporate and institutional search targets do not establish attribution.

## Local bootstrap results · December 23

These overlapping requests cannot be summed. The baseline count was after legacy RSS keywords. Discovery here counts dated items before eligibility. No causal inference or rate comparison is warranted.

| Window | Checks | Successful | In date range | Unique DOI or URL | Eligible unique |
|---|---:|---:|---:|---:|---:|
| 90 days | 25 | 24 | 1,083 | 1,055 | 132 |
| 30 days | 25 | 24 | 650 | 627 | 85 |
| 7 days, including two rotating searches | 27 | 26 | 316 | 299 | 30 |

The most recent run checked 16 feeds and 11 searches against one Crossref service. The Robot Report returned 403. All four Nature feeds parsed. A separate direct request to [the preprint on manufacturing adoption](https://doi.org/10.20944/preprints202612.2380.v1) returned 403 after redirection. Only the Crossref abstract informed the reading.

The merged collection contains 160 records (31, 98 and 159 within 7, 30 and 90 days), including 21 historical picks and one May event outside the window. Four institutions have records under institution filters. MIT News and Microsoft Research supplied qualifying feed items. Stanford HAI and Tsinghua were individually entered. The news feeds from NIST and Google DeepMind were reachable without eligible items. Rotation by institution name is not an affiliation match.

| Pillar | Stream | First brief |
|---|---:|---:|
| Materials | 70 | 1 |
| Physical | 47 | 3 |
| Manufacturing | 19 | 1 |
| Science | 15 | 0 |
| Economics | 4 | 1 |
| People | 2 | 0 |
| Circularity | 3 | 0 |

Source groups include 111 live arXiv, 16 legacy-only, 21 Crossref, seven MIT, two Stanford and one each from Matter, Microsoft and Tsinghua. Index types include 130 preprints, 12 unspecified research records, seven university announcements, five datasets or benchmarks, two seminars and one each of forecast, technical report, case study and review. Preprint status is retained separately on datasets. Access is 140 abstracts, eight official summaries, eight archived full-text readings and four partial texts. Maturity remains unknown on 150 records. The six first-edition analyses use four abstracts, one institutional account and one expert passage. No paid calls ran.

Retrieval is bounded and does not reconstruct every publication in the window. The review queue needs more original Chinese institutional material and independent deployment data. Lexical scores and title grouping require inspection, especially across publication versions. Source access in the archive reflects the recorded reading at publication time. Changes after publication should receive a dated correction. There is no comprehensive retraction monitor.
