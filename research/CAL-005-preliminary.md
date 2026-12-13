# CAL-005: Observational Fidelity and Verification

Preliminary pilot, eight encounters, one CAL-004 world, fixed event representation, 768 observations, cumulative generation cap 16384. Four conditions: static, exact retrieval, grouped retrieval, executable verification. Tools access only supplied observations.

| Configuration | Condition | Generated tokens | Tool calls | Termination |
|---|---|---:|---:|---|
| Yigüirro | Static | 8951 | 0 | stop |
| Yigüirro | Exact | 12527 | 0 | stop |
| Yigüirro | Group | 11245 | 5 | stop |
| Yigüirro | Verification | 6454 | 2 | stop |
| Danta | Static | 16384 | 0 | length |
| Danta | Exact | 15275 | 0 | stop |
| Danta | Group | 13366 | 1 | stop |
| Danta | Verification | 11015 | 3 | stop |

Seven natural terminations; one empty length-terminated response. Eleven tool requests. Preliminary qualitative review indicates no successful mathematical verification in this pilot; retrieval and verification must be distinguished. Lower generation expenditure does not establish lower total computational cost. Instrument usability and integration of retrieved evidence motivate CAL-005B. Semantic audit and replication remain outstanding.
