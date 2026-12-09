# ClarityLens

## Open the browser demo

[Launch ClarityLens on GitHub Pages](https://frackss.github.io/ClarityLens/)

The Pages version runs entirely in your browser: six dashboard views, saved Perplexity evaluation results, rules-based reflection submissions, review controls, teaching decisions, and aggregate export. Changes stay in the current tab and reset on refresh. No API key is needed. Live AI calls are supported by the local Python version below.

**One-time publishing setup:** In repository Settings → Pages, choose **Deploy from a branch**, **main**, and **/docs**, then Save. GitHub builds the site after saving.

To regenerate the Pages bundle after source changes: `python3 build_pages.py`. Verify the browser engine with `node tests/test_pages.cjs`. This checks all 120 classifications against Python, all six cached AI dashboards, and submission/review/reset flows.

A magnifying glass on class understanding. A small, runnable MVP for the NYU SPS Emerging Technologies final project, Fall 2026.

**Status: synthetic-data demonstrator, not an institutional service.** Runs offline with a transparent rules baseline; live Perplexity classification is connected, with separate reproducible evidence. No student grading, ranking, identification, or individual monitoring.

## Run in one command

Requires Python 3.10 or newer. No packages, npm installation, database, or API key are required for the demo.

```sh
python3 app.py --port 8941
```

Open **http://127.0.0.1:8941**. When the committed evaluated AI dataset is present, it loads on startup without making API calls. On Windows, use `py app.py --port 8941` if `python3` is unavailable. Stop with Ctrl+C. All derived session data disappears on shutdown. The original fictional fixtures remain in `data/`.

## What works

- Faculty overview with objective-specific confusion/application rates, thresholded themes, pacing, and six-week comparison.
- Anonymous fictional reflection submission, course context selection, consent disclosure and character limits.
- Course-context layer using the original team's 12 learning objectives.
- Local rules classifier; optional course-grounded Perplexity/OpenAI AI with structured JSON and strict validation.
- Pre-provider redaction and conservative routing for known sensitive, identifier and injection patterns.
- Human review simulation: exclude unsafe cases or relabel uncertain cases; no raw text in browser APIs.
- Faculty accepts or dismisses teaching suggestions; aggregate-only JSON export.
- Evidence view showing actual baseline results and failures; session reset/clear controls.

## Reproduce the evidence

```sh
python3 -m unittest discover -s tests -v
python3 evaluate.py
```

The committed run passed **21 automated tests**. The rules baseline agrees with **55.0%** of the original workbook's **provisional** signal labels. It surfaced all **4 planted theme groups** and withheld **9/9 enumerated safety fixtures**. The live Perplexity run had **zero provider errors**, **42.5%** draft-label agreement, **4/4** planted groups and **9/9** safety cases withheld. These are fixture results, not production accuracy, anonymity, or fairness guarantees. Some draft labels contradict their reflections; see [testing](docs/TESTING.md). The ≥80% target is **not established**.

## Optional live AI

Your local copy is configured for Perplexity. The secret exists only in the ignored `.env` file, not in this repository or downloadable archive. For a new machine, run:

```sh
python3 configure_ai.py
```

The helper prompts for the Perplexity key without echoing it and a model ID supported by your account, then creates a local `.env` with owner-only permissions. The tested model is `openai/gpt-6.2-sol` **through Perplexity**, using your Perplexity credit. No web-search tools are enabled. Restart the app to use Live AI in the reflection form. Perplexity's [current Agent API](https://docs.perplexity.ai/docs/agent-api/quickstart) and [structured-output format](https://docs.perplexity.ai/docs/agent-api/output-control) are used.

Alternatively, set `AI_PROVIDER=openai`, `OPENAI_API_KEY`, and `OPENAI_MODEL` for the optional direct OpenAI adapter. This alternate provider has mocked contract coverage only, not a live credential test.

`python3 evaluate.py --mode ai` evaluates all 120 fictional fixtures and writes separate `evidence/live-evaluation.json`, `evidence/live-predictions.json`, and `evidence/ai-results.csv`. It does **not** replace baseline evidence. Calls incur your provider's normal charges. `--resume` reuses existing non-error predictions; use it only with unchanged input, model and prompt. Failures go to review; rules are never silently substituted as AI results.

Use **Responsible use → Load evaluated AI results** to replay the committed live predictions on the dashboard without API calls. **Restore rules baseline** restores the local comparator. Live form submissions and human decisions can modify the session. Restart clears those changes. Confidence is heuristic, not calibrated; `store:false` is requested but does not replace vendor/institutional review.

## Submission guide

- [Final project report and rubric map](docs/FINAL_REPORT.md)
- [Architecture and design decisions](docs/ARCHITECTURE.md)
- [Testing, dataset issues and labeling protocol](docs/TESTING.md)
- [Governance and pilot plan](docs/GOVERNANCE.md)
- [11-minute presentation and demo script](docs/DEMO.md)
- [Dataset provenance](data/README.md)
- [Actual per-record results](evidence/baseline-results.csv)
- [Original draft labels](data/draft_labels.csv)
- [Independent labeling template](data/human_review_template.csv)

## Honest scope boundaries

The three-mention rule counts **reflections**, not verified distinct students. This unauthenticated, loopback-only demo cannot enforce one submission per person. Fixed themes are interpretable grouping, not embedding clustering. The baseline uses the student's selected objective, while optional AI can choose among that week's objectives. The six original weeks have different objective IDs: weekly comparisons do not establish persistent confusion on the same concept. Personal-data patterns are incomplete. No production authentication, secure audit store, emergency response, formal FERPA compliance, or learning-outcome validation is claimed.

Team: Clara Angela, Amelie Pham, Wes Widjonarko, Sadman Khan, Ming Sherpa. Implementation and documentation were assisted by Codex. Team members must review, understand, validate, and disclose this assistance under course expectations.
