# Architecture and decisions

```mermaid
flowchart LR
  S[Fictional reflection + week + objective + disclosure] --> G[Length validation / pattern redaction / safety gate]
  C[Team course-context JSON] --> A
  G -->|known sensitive or unsafe| R[Metadata-only review queue]
  G -->|eligible text| A{Analysis mode}
  A --> B[Local lexical baseline]
  A --> L[Perplexity Agent API / fixed JSON schema]
  L --> V[Validate enums, objective, flags and confidence]
  V -->|failure or low confidence| R
  V --> M[In-memory derived labels only]
  B --> M
  R -->|human-approved uncertain label| M
  M --> T[Aggregate / minimum 3 / small-cell complement suppression]
  T --> D[Faculty overview / aggregate export]
  D --> F[Faculty plans or dismisses teaching activity]
```

## Minimal stack

Python standard library serves a small HTML/CSS/JavaScript application. This replaces the proposed Streamlit/Plotly UI to avoid installation failures and give the team a polished interface with no third-party runtime dependencies. There is no database, build chain, vector service or agent orchestration. It runs on a laptop, binds only to 127.0.0.1, and is intentionally not hosted as a real student service.

`engine.py` implements redaction, gating, classification, output validation and aggregation. `app.py` serves an explicit static-file allowlist and small JSON API. `static/app.js` renders the six views with escaped text. `evaluate.py` computes agreement against draft labels; runtime classification does not read those labels or record IDs. `prompts.txt` is versioned and inspectable.

## Data contract and mathematics

Each analyzed reflection has one objective, one signal, one fixed theme, pacing/support flags, heuristic confidence, week, engine, and route. No personal identifier is attached. Synthetic fixture IDs support evaluation only; they are record IDs, not student identities.

Confusion rate = (eligible `confused` + eligible `cannot_apply`) / all eligible reflections assigned to that objective × 100. Application rate = eligible `cannot_apply` / the same denominator × 100. Review and excluded items never enter those denominators. Signals are mutually exclusive, preventing double counting within an objective. Rates are rounded to whole percentages for display.

Themes require at least three eligible mentions. Objective denominators below three are withheld. Rate numerators and their complements of one or two are also withheld. This is conservative suppression, not a formal anonymity or differential-privacy guarantee; repeat querying can still reveal changes. An approved deployment needs release windows, anti-differencing controls, independent submissions and a formal threat model.

## Deliberate deviations from the proposal

- Original workbook, not a newly invented replacement, supplies all 120 fixtures.
- Pattern redaction replaces Presidio in this no-dependency MVP. Known identifiers are withheld rather than automatically released after redaction. General-name detection remains incomplete.
- No raw example quotations appear in the faculty view, resolving the proposal's tension between evidence quotes and no individual answers.
- Human review is a local synthetic lab with no raw text served, not an authenticated production reviewer portal.
- Memory is cleared at shutdown instead of retaining raw reflections to term end.
- The threshold means three **mentions**, not three verified students. No fictitious identity guarantees.
- Fixed categories group confusion; there is no open-ended semantic clustering. Optional AI assigns these categories.
- The six-week file has different objective IDs each week, so the app does not label cross-week differences as learning gains or persistent same-topic confusion.

## API and security boundaries

GET `/api/bootstrap`, `/api/dashboard?week=1`, `/api/review`, `/api/evidence`; POST `/api/reflect`, `/api/review`, `/api/action`, `/api/reset`, `/api/clear`. Mutations require an unpredictable request token and same-origin checks. Host validation limits DNS-rebinding exposure. CSP restricts scripts/resources to the app. Reflection text is not logged, returned, exported or persisted. Server memory still contains submitted text transiently while processing. The HTTP server is for local demonstration, not internet deployment.

Review IDs and queue counts are accessible locally because all content is explicitly synthetic. Do not mistake navigation tabs for access-control roles. Restart loses all session actions; this is intentional data minimization, not durable persistence.

## Provider implementation reference

Perplexity uses `response_format` JSON schema on `/v1/agent`, with an explicit empty tools list. The optional OpenAI adapter uses `text.format` on its Responses API. Both treat the reflection as untrusted data. Refusal, incomplete output, malformed JSON, schema mismatch, timeout and transport errors are routed to review. Source: [OpenAI structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs). A live Perplexity smoke test succeeded. Full live evaluation is recorded separately from the baseline. See [Perplexity output control](https://docs.perplexity.ai/docs/agent-api/output-control) for the provider contract. The direct OpenAI adapter was not live-tested.
