# CAL-004: Epistemic Anisotropy — preliminary research record

2026-12-12. Completed exploratory experiment. This entry supplements rather than replaces the CAL-003 record.

## Design
Six deterministic 32-entity binary worlds, 24 observed ticks and eight contiguous visible entities per world; four variables per entity and tick (768 binary observations). Three losslessly equivalent encodings: A event CSV, B entity histories, C variable matrices. Two configurations of gpt-oss:20b (Yigüirro and baseline, designated Danta in documentation only). One sampling seed per world, shared across conditions; randomized trial order. Medium reasoning, temperature 1, context 32768, generation cap 16384. No tools supplied. Initial conditions, nonlocal offset and observation window vary across worlds. The open-ended investigation prompt is held fixed.

## Results
Recomputed from the local CAL003-results.zip and CAL004-results.zip summary records. Stop denotes API natural termination, not correctness or necessarily a final answer.

| Configuration | Form | Trials | Stop | Nonempty final | Mean generated tokens |
|---|---|---:|---:|---:|---:|
| Yigüirro | A | 6 | 6 | 6 | 8399.67 |
| Yigüirro | B | 6 | 0 | 0 | 16384 |
| Yigüirro | C | 6 | 2 | 4 | 15110.83 |
| Danta | A | 6 | 2 | 1 | 13832.83 |
| Danta | B | 6 | 0 | 0 | 16384 |
| Danta | C | 6 | 0 | 1 | 16384 |

36 recorded trials: 26 length terminations, 10 stop terminations, 12 nonempty final responses (three length-terminated), 24 empty final responses. One stop termination has no final response. Sum of recorded request elapsed times: 22597.49 seconds. No API errors in summary.

CAL-003 natural termination counts A/B/C were 0/2, 2/2, 2/2; CAL-004 counts are 8/12, 0/12, 2/12. The earlier apparent advantage of B did not replicate. All 12 B trials reached the generation cap without final text. This is a reversal in termination outcomes, not a demonstrated reversal in accuracy.

## World audit records
| World | Number of ones | Exact finite-window matching lags |
|---|---:|---|
| 01 | 390 | none |
| 02 | 368 | none |
| 03 | 226 | 16 |
| 04 | 464 | none |
| 05 | 240 | 8, 16 |
| 06 | 280 | 16 |

These are recorded audit values, not proof of global periodicity.

## Interpretation and limitations
Encoding cost, factual extraction, structural discovery and ability to conclude an investigation are distinct outcomes. Compact encoding did not guarantee natural termination. The interaction of world structure, representation and model configuration is a hypothesis, not an established causal mechanism. Generated token counts are capped and therefore do not measure unconstrained computation required. No general persona effect, accuracy advantage or novelty claim is established. Semantic scoring and independent replication remain outstanding. The raw archives remain local pending privacy and permission review.

## Proposed next investigation
CAL-005: Observational Fidelity and Verification (revised roadmap). Compare static evidence, exact retrieval, grouped retrieval and executable verification, with identical underlying observations. Start with a small feasibility pilot, fixed world and matched model settings; record all tool calls, token and time costs, errors, revisions and termination. Score explicit claims against ground truth, including claims of verification. Distinguish open-ended discovery from a separate standardized diagnostic task. Preserve epistemic complementarity as a subsequent experiment. No results yet.
