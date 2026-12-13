# CAL-003: The Morphology of Observation

Preliminary record, 2026-12-12. One world, 768 binary observations, three losslessly equivalent representations, two configurations of gpt-oss:20b. Medium reasoning, 32768 context, 16384 generation cap, one sampling seed.

| Configuration | Form | Input tokens | Generated tokens | Termination |
|---|---|---:|---:|---|
| Yigüirro | Event | 2794 | 16384 | length |
| Yigüirro | Entity | 925 | 4579 | stop |
| Yigüirro | Phenomenon | 1307 | 16337 | stop |
| Danta | Event | 2451 | 16384 | length |
| Danta | Entity | 582 | 10567 | stop |
| Danta | Phenomenon | 964 | 14727 | stop |

Both entity-centered encounters terminated naturally with lower generation expenditure. Both event-centered encounters reached the cap. This motivated a hypothesis about representation-dependent discovery. CAL-004 subsequently reversed the termination advantage: all twelve entity-centered encounters reached the cap. See CAL-004-preliminary.md. Neither experiment isolates tokenization, establishes accuracy differences, or supports a general persona effect. All trials, including failures, remain in the local archive.
