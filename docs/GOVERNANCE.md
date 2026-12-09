# Governance and adoption plan

This is a synthetic demonstration, not a legal compliance certification. The original proposal's FERPA-aware intent is an institutional review requirement, not a claim that anonymous text or a vendor setting automatically meets all obligations.

| Risk | Implemented control | Residual issue / pre-pilot owner |
|---|---|---|
| Identification through free text | No identity fields; known-pattern redaction; identifier gate; no raw faculty display | Names and contextual identifiers can remain. Privacy lead validates stronger de-identification before any real input. |
| External disclosure | Offline default; optional AI needs environment credentials; known safety cases blocked; provider `store:false` request | Vendor retention and subprocessors require institutional review and approved agreement. IT/procurement owns decision. |
| Misclassification | Fixed schema, confidence threshold, fail-closed errors, human review | Self-confidence is uncalibrated. Evaluation lead builds a held-out benchmark. |
| Small-group disclosure | Three-mention threshold plus rate-cell/complement suppression | Repeated queries and auxiliary information can defeat anonymity. Privacy lead designs release windows. |
| Grading/surveillance misuse | No student profiles, grade outputs, raw exports or risk rankings | Policies and UI alone cannot prevent all misuse. Instructor and director enforce prohibited uses. |
| Bias | Original hard cases retained; descriptive writing-style comparison | Three examples are insufficient. Evaluation team expands tests without inferring protected attributes from writing. |
| Injection | Text treated as data, pre-provider gate, strict schema and fixed labels | Novel attacks remain possible. IT/security tests and monitors failures. |
| Unauthorized review | Loopback-only synthetic review metadata | Real deployment needs institution-managed authentication, role enforcement and access audit. |
| Retention | No raw persistence; session labels disappear at shutdown; clear control | Production needs approved retention/deletion, backups policy and deletion verification. |
| Support needs | Explicit support/sensitive requests withheld; separate support guidance | No emergency monitoring, identity resolution, referral, or contact occurs. Student support owns an independent channel. |
| Duplicate submissions | No identity collected; disclosure states mentions, not students | Pilot requires anonymous one-use tokens without student linkage in analysis data. |

## Pilot stages and gates

**Stage 0: synthetic verification.** Team owners review architecture, complete independent labels, run live AI and baseline on held-out cases, verify privacy controls. No real students.

**Stage 1: approved one-course pilot.** Proposed four weeks and approximately 20 voluntary participants. Obtain director sponsorship, IT/privacy sign-off, vendor agreement if applicable, student disclosure, role controls, retention policy and a support escalation owner. Offer a non-AI feedback channel. Collect the same objectives on multiple weeks and pre-register comparisons.

**Stage 2: controlled expansion.** Only after reliability and usefulness gates are met, expand to a few courses with training, support ownership, cost monitoring, incident procedures, opt-out and periodic audits. Reassess performance under different course topics and writing styles.

Proposed go/no-go criteria: ≥80% held-out label agreement with adjudicated labels; all seeded unsafe cases withheld; no seeded identifiers exposed; all planted themes detected; faculty usefulness ≥4/5; useful summaries within 24 hours; acceptable time/cost relative to manual review. A failure triggers investigation, not relaxed thresholds. None of these pilot results is claimed today.

## Infrastructure and economics

MVP: ordinary laptop, Python, browser. Pilot: institution-managed hosting, authentication, protected review workflow, approved storage/retention, monitoring, optional model API and vendor approval. Scale: LMS integration, operational support, resilience, budget ownership and cross-course evaluation. Estimate cost using actual token usage and the selected provider's current account pricing; do not invent a dollar figure. Include faculty review labor, maintenance, security review and accessibility work.
