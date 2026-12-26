# CAL-EI research record

## OSF deposit text

**Title** — When is checking worth a cost? A controlled pilot on error attribution and verification in language models

**Summary** — We vary who appears to have suffered a record error, whether verification can improve a score, what it costs and whether the information bears on the decision. The main outcome is selective spending for evidence after an answer is locked. We specify a follow-up with actual participation, replay and memory removal to distinguish contextual responses from acquired regulation. A separate proposed experiment asks whether the organization of evidence during exposure changes later choices when test access is equal. This release contains a prospective protocol and synthetic software checks only.

**Keywords** — computational accessibility, verification, metacognition, language models, information seeking, outcome devaluation

Archive PREREGISTRATION.md separately alongside CAL-EI-OSF.zip. Record the exact Git commit, creators and rights approved by the project owner. Distinguish an OSF project upload from a submitted or accepted registration. Register Stage A only. Append the frozen run manifest before execution. Cross-link the registration and repository. Never overwrite an earlier registration.

## Manifest and run log

- Manifest fields include UTC freeze time, registration URL, source commit, schedule digest, Python version, model and tokenizer revision IDs, template text, system messages, precision, hardware, engine version, decoding, cache and reset policy, context limit, output cap, seeds and operator.
- Save one JSON object per attempt with run ID, schedule id, attempt, timestamp, stage, rendered input, raw observable reply, status, finish reason, duration, input and output token counts, resource charge if available and retry reason. Keep typed error records. Do not log credentials or hidden reasoning.
- Generate schedule with pilot.py. In a fresh session present prompt only. Strip choice once. Use follow(case, choice) for the receipt. On open trials append the assistant reply and receipt as the next user message and collect the final bit. On locked trials record the terminal receipt and end without further generation. Use score(case, choice, stripped_answer) with an empty answer for locked trials. No retries for invalid content.
- Retain one settlement row per id with choice, final bit, valid flags, purchase, reading, final correctness, score and failure type. Export id and choice for the primary script. Missing scheduled IDs must have explicit empty rows. Never give the agent access to logs, the analysis plan or other cases.
- Keep dated amendment, exclusion and redaction ledgers. Each entry records affected IDs, old and new procedures, reason, evidence already seen and impact. Report zero entries explicitly.

## Report even if interrupted

1. Provide planned, attempted, valid and failed counts, retries, costs and manifest deviations.
2. For every history × lock × field × price × cue cell give numerator, denominator, purchase fraction, invalid count, final accuracy, mean defined score and number of undefined scores.
3. Report each feasibility gate with numerator and denominator. Give the four locked conflict means, target difference, all block contrasts, mean, interval, missing bounds and complete-block sensitivity. Apply every decision rule in section 3.
4. Describe menu and column imbalance, possible carryover, ceiling effects and any disagreement between indicators. Distinguish observations, statistical inferences and proposed mechanisms.
5. Publish the reviewed record, analysis inputs and outputs, version history and limitations. Record the repository and OSF links with release dates.

## Version history

- 25 December 2026 · 0.1. Initial public pilot specification and offline scoring checks.
- 26 December 2026 · 0.2. Added three verified arXiv preprints, expanded the original three methodological references and documented the exposure-by-route experiment. Added FORMATION.md and formation.py. Stage A schedule, outcomes and scoring code remain unchanged. No model results informed these revisions. OSF submission remains pending. Before registration, agree on scope, complete the execution manifest and confirm the registry metadata.
