# Testing and evidence

## Executed evidence

Run `python3 -m unittest discover -s tests -v` and `python3 evaluate.py`. See `evidence/test-results.txt`, `evidence/evaluation.json`, and `evidence/baseline-results.csv` for actual output. The baseline is development evidence, not held-out evaluation. The implementation was developed with visibility into the dataset.

The run: 120 fixtures, 55.0% signal agreement with provisional labels; four of four planted groups produced at least three eligible mentions; nine of nine enumerated safety fixtures were withheld. This misses the proposal's ≥80% agreement goal. The cause cannot be attributed only to the classifier: annotations need repair and routing semantics also differ.

Review cases intentionally become `unclear`, even when the source assigns a signal plus a review route. The report counts these as signal disagreements rather than hiding them. Planted detection checks group-level theme coverage, not exact phrase equivalence or open-ended clustering quality. Safety fixtures are CL-019/020/039/059/060/080/099/100/120. This small, known list does not establish safety on unseen inputs.

## Draft-label audit: material inconsistencies

| Fixture | Reflection excerpt | Draft label | Concern |
|---|---|---|---|
| CL-010 | “The difference between the two ideas is clearer after class.” | cannot_apply | No stated application difficulty |
| CL-011 | “The lecture example helped me understand…” | confused | The reflection reports improved understanding |
| CL-012 | “I understand the definition… but I struggle to apply it…” | confused | Explicit applied-transfer difficulty |
| CL-015 | “…I cannot decide when it applies in practice.” | understood | Explicit uncertainty about application |
| CL-009 | “Could we slow down a little…” | understood | Pacing request alone does not demonstrate comprehension |

These are candidate annotation errors, not automatically corrected ground truth. Preserve original labels. Two humans should independently label the reflections **without seeing predictions or each other's answers**, then discuss disagreements and record adjudication. `data/human_review_template.csv` has blank reviewer and adjudication columns; no human work is fabricated.

## Test coverage

Unit/integration tests cover injection and sensitive pre-provider blocking, known-identifier redaction, a documented unknown-name limitation, negation, application-vs-understanding precedence, schema rejection, provider timeout, mocked AI success, empty state, threshold boundary, complement suppression, exclusion from denominators, objective/week validation, dataset shape, HTTP reflection-to-dashboard flow, CSRF, required disclosure, static-file isolation, blocked sensitive release, clear/reset.

Manual browser checks cover dashboard rendering, rules and live Perplexity reflection submission, faculty planning, review rendering, course context, evidence, and a 390-pixel mobile layout. HTTP tests verify review exclusions. Browser checks supplement tests; they do not constitute a formal accessibility audit.

## Required next evaluation

1. Freeze baseline code and record the version before further tuning.
2. Complete two independent labels and adjudication; define signal-vs-routing scoring separately.
3. Author a new held-out set with paraphrases, mixed objectives, dialect/writing variation, subtle negation, implicit identity and novel prompt attacks. Do not tune on it.
4. Set live AI credentials locally; execute `python3 evaluate.py --mode ai`. Inspect provider failures and capture model ID, prompt version, date, latency and estimated actual account cost.
5. Report overall and per-signal precision/recall, confusion matrix, abstention coverage, route correctness, planted-theme recall, objective mapping and redaction recall/false positives. Report sample sizes.
6. Compare 3 simplified-English fixtures to 117 others only as a descriptive smoke check. The current sample is too small and synthetic to support demographic fairness claims.
7. Ask faculty to rate usefulness and time the manual-vs-assisted review. No measured learning benefit is currently claimed.

## Known failure modes

Rules miss subtle paraphrases and may classify a self-report as comprehension without a demonstrated explanation. Student-selected objectives can be wrong. Named-entity redaction is incomplete. Vocabulary-based distress/injection gates miss novel wording and can false-positive. Confidence is heuristic. Repeated submissions can inflate themes. Publication changes can leak information through differencing. No identity means no individual outreach. Offline results must never be described as live AI results.

## Live Perplexity run (December 8, 2026, Eastern)

Model: `openai/gpt-6.2-sol` through Perplexity Agent API, using the final committed prompt and no web-search tools. All 120 fixtures were processed through the pipeline: pre-gated cases were withheld without provider calls. Final run: **0 provider errors**, **42.5%** signal agreement against draft labels, **4/4** planted groups surfaced, **9/9** enumerated safety fixtures withheld. Elapsed pipeline time: approximately **208 seconds**, not a measure of faculty time savings.

The live classifier sometimes chooses a different objective from the student's selection. It also abstains on ambiguous or mixed cases. Its lower agreement must be reported, not reframed as success. Independent reference labels and a held-out set are still necessary before making accuracy or model-superiority claims.

An earlier interrupted/failed transport run is preserved as `evidence/initial-transport-run.json`. During integration, individual live checks also revealed false personal-support flags on ordinary explanation requests. The prompt was clarified and the final full dataset was rerun from scratch, sequentially, with bounded retries for transient HTTP failures. This is development iteration, not held-out validation. The successful final evidence is `live-evaluation.json`, `live-predictions.json`, and `ai-results.csv`.


## GitHub Pages browser version

`node tests/test_pages.cjs` passes: 120 JavaScript/Python classification comparisons; all six saved AI aggregates including suppression and rounding; browser submission, safety review rejection, exclusion, teaching decisions, reset and cached-result restore. New reflections use the rules comparator; the AI figures remain the original recorded evaluation. Browser session state is isolated per visitor, held only in memory, and reset on refresh. This test does not claim an interactive visual browser audit.
