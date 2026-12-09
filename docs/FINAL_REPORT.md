# ClarityLens: final-project companion

## Executive summary

Faculty often discover confusion after assessments, when the opportunity to adjust the next class has passed. ClarityLens turns short, voluntary reflections into objective-specific instructional signals. Faculty see recurring themes and can plan a recap, a worked example, or slower pacing. The system supports decisions; it neither grades students nor predicts individual risk.

The delivered MVP integrates input, course context, analysis, privacy gates, aggregation, faculty action, and evaluation. Its local baseline makes the workflow reproducible without service credentials. A configurable live LLM path tests the proposal's emerging-technology hypothesis: course-grounded semantic classification may handle varied language better than lexical rules. Live Perplexity integration is demonstrated; superiority over the rules baseline is not established by an unvalidated answer key.

The original 120-row team workbook supplies six weekly contexts and provisional labels. The executed baseline achieved 55.0% agreement with those labels, surfaced four planted confusion groups, and withheld all nine enumerated safety cases. Live Perplexity evaluation completed with zero provider errors, 42.5% draft-label agreement, all four planted groups and all nine safety cases withheld. It did not outperform the baseline on this draft reference. Review found plausible annotation errors in the workbook. These findings support continued evaluation, not institutional deployment. The next steps are independent relabeling, a separate held-out set, live-model comparison, and an approved faculty pilot.

## Rubric coverage

| Criterion | Weight | Delivered evidence | What the team still must do |
|---|---:|---|---|
| Emerging Technology Understanding | 20% | Context-grounded LLM design; fixed JSON schema; lexical comparator; explicit confidence, hallucination and maturity limitations; adoption analysis below | Explain the pipeline and run/compare a live model if claiming AI performance |
| Solution Design and Technical Execution | 25% | Six interactive views; complete reflection-to-aggregate flow; architecture diagram; safe provider failure; runnable source and tests | Rehearse the demo and explain design tradeoffs |
| Organizational and Instructional Value | 20% | Three instructional questions; objective rates; themes; faculty accept/dismiss decisions; proposed pilot outcomes and baseline measurement | Obtain actual faculty usefulness/time measurements before claiming benefits |
| Responsible Technology and Governance | 20% | Disclosure, minimized data, no raw faculty views, suppression, review routing, prohibition of individual decisions, governance register | Obtain institution/vendor approval and implement production controls before real student use |
| Evidence, Testing, and Communication | 15% | Original data, per-record expected/actual CSV, test log, explicit failures, draft-label audit, evaluation script and timed demo script | Two independent labelers, adjudication, final slides, and all five speakers |

No app can guarantee a grade. This map distinguishes delivered evidence from human validation and presentation work.

## Emerging technology rationale and maturity

LLMs can infer semantic relationships across varied phrasings without a task-specific training corpus. ClarityLens supplies the selected week's objectives as prompt context, constrains outputs to known labels and themes, and validates the result. This is context grounding; it is not a vector-search RAG system or an autonomous agent. Fixed themes avoid publishing arbitrary model-generated descriptions or quotes.

Lexical rules are cheap, fast, deterministic and inspectable, but miss negation variants, mixed topics, subtle sarcasm and transfer difficulties. LLMs add semantic flexibility while introducing nondeterminism, provider dependencies, cost, possible bias and confidently wrong answers. JSON schema adherence does not prove semantic correctness; a high confidence score is not a calibrated probability. A human decides what to teach next.

Project-specific readiness is **demonstrable**, not operationally viable or institutionally scalable. That is an assessment of this implementation, not a universal claim about all LLMs. Moving forward requires reliability, privacy and usefulness evidence in the intended setting.

## Organizational innovation and adoption

The initial users are instructors willing to experiment with voluntary synthetic feedback; their incentive is a clearer next-class agenda. TAs can turn aggregate themes into recitation exercises. Students need understandable disclosure, freedom not to participate, and visible evidence that feedback changes instruction. Program directors sponsor adoption; IT, privacy and procurement offices own integration and vendor review.

Using Rogers' adoption factors as an analytical lens: relative advantage must be demonstrated through faster useful summaries; compatibility requires alignment with course objectives and existing reflection practices; complexity is reduced through one short form and a small dashboard; trialability comes from a bounded one-course pilot; observability comes from faculty documenting aggregate instructional adjustments. Crossing from an enthusiastic early adopter to routine faculty use requires repeatable evidence, support, training, and clear ownership.

The tool could shift labor away from manually sorting open-ended feedback toward interpreting evidence and designing responses. That is the creative-destruction hypothesis at a workflow level, not proof of job displacement. It may disadvantage students whose writing styles are misread or whose concerns are suppressed in small groups. Keep ordinary discussion and support routes available.

## Value measurement and recommendation

The prototype can compute signals quickly, but synthetic processing time is not demonstrated faculty time savings. In a pilot, compare manual review and ClarityLens on the same independently labeled reflections. Pre-register proposed targets: summaries available within 24 hours; ≥80% signal agreement on held-out, human-adjudicated data; all planted themes detected; zero exposed seeded identifiers; no small themes published; faculty usefulness at least 4/5; and lower median review time without reduced usefulness. These are proposed acceptance gates, not observed results.

Do not deploy to real students yet. First resolve the label audit and evaluate live AI against the rules comparator. Then conduct a privacy-approved, voluntary pilot with a repeat-objective schedule. Expand only if reliability, equity, usefulness, cost and support responsibilities are acceptable.

## Submission completeness

This repository provides software, configuration instructions, original sample data, prompt, architecture, test evidence, limitations, governance and adoption analysis, and presentation notes. It is not a completed human study or a finished presentation deck. The team must confirm labels, verify every claim, prepare its slides, and practice the 10–12 minute presentation plus three minutes of questions.
