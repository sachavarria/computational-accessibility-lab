# CAL-005R: Instrument validation and methodological correction

Recorded 2026-12-16. Research by S.A. Chavarría.

This is preparatory validation, not confirmatory evidence for interrogative accessibility. The original exploratory reports remain unchanged.

## Recorded results

| Configuration | Original operational passes | Offline intended operations recovered | Revised live passes |
| --- | ---: | ---: | ---: |
| Danta (GPT-OSS 20B) | 3/9 | 6/9 | 3/3 |
| Yigüirro (GPT-OSS 20B) | 3/9 | 5/9 | 3/3 |
| Qwen3 8B | 8/9 | 9/9 | 3/3 |
| Granite 4 Micro | 9/9 | 9/9 | 3/3 |
| Total | 23/36 | 29/36 | 12/12 |

Source: locally generated diagnostic records and terminal output supplied by the researcher. The revised run reported 211 original files hashed, a separate original-validation.zip archive, passing instrument self-tests, and no errors in the twelve live checks. Raw archives and hash manifest remain local; archive integrity has not been independently checked against the ZIP.

## Methodological correction

The original scoring conflated mathematical results with normalization metadata. Two temporal tests (Yigüirro and Qwen3) returned the expected aggregate counts (28 comparisons, 16 matches, 12 contradictions) despite being marked unsuccessful. The original scores are retained. Malformed string terms also caused Python exceptions, and several mathematically meaningful formulations were incompatible with the declared argument grammar. The model-specific visibility of nested tool schemas remains an unresolved possibility, not an established mechanism.

The revised parser accepts unambiguous field shorthand and equivalent operation and offset terminology, rejects unsupported structures with structured errors, and separates normalization metadata from mathematical results. Arbitrary expressions and ambiguous hypotheses are not automatically interpreted. Tool documentation was expanded in plain text. These changes were applied together, so their individual contributions cannot be isolated.

Offline replay used the recorded first requests without new model inference. Recoverability is not retrospective participant performance. The live check repeated equality, XOR and temporal displacement tasks across all four configurations. All twelve passed the operational criterion; final-response semantic fidelity has not been comprehensively audited. The original self-tests compare against the previous executor and selected expected counts, not a fully independent mathematical oracle.

## Next stage

The confirmatory protocol is not frozen and no confirmatory encounters have been collected. Previously discussed assignment-matrix and power-simulation completion claims lack a verified executable record and must not be relied upon. Construct and verify the assignment matrix, evaluate power under the actual randomization procedure, fix the sample size and stopping rules, and preserve the protocol and runner before collecting confirmation data. All four configurations remain included; Danta and Yigüirro share base weights and are not independent model families.
