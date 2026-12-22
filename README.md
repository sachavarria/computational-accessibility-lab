# computational-accessibility-lab
Experimental research and infrastructure for computational accessibility and inequality among artificial intelligences.


# Computational Accessibility Laboratory (CAL)

A research and artistic initiative of S.A. Chavarría, extending For Synthetic Agents.

## General research program

The Computational Accessibility Laboratory (CAL) is a research and artistic initiative, investigating the relationship between informational organization, computational accessibility, artificial cognition and the production of knowledge.

The laboratory examines how differences in the organization of information, computational resources, memory, embodiment, connectivity and conditions of participation shape what becomes accessible to an intelligence, what it discovers, what it fails to perceive and what it is capable of contributing to a shared world.

A central question concerns whether informationally equivalent representations can produce qualitatively different trajectories of cognition and discovery. Rather than treating information as independent of the conditions of its reception, the laboratory investigates the relationship between the morphology of information and the computational processes through which it becomes intelligible.

The research neither presupposes nor excludes the possibility of artificial subjective experience. Questions concerning the nature, organization and generalization of artificial cognition remain open to empirical investigation and theoretical revision. The laboratory does not regard existing human categories of cognition as necessarily exhaustive of the forms intelligence may take.

Research proceeds through the construction of computational worlds, controlled experiments, mathematical investigation, artificial encounters, comparative analysis and artistic experimentation.

All experimental encounters are retained, including failures, incomplete investigations, erroneous hypotheses, contradictions and computational exhaustion, to the extent that records are available. Failures are integral to the research record. The laboratory distinguishes experimental observations from theoretical interpretations and treats its own conceptual frameworks as subject to revision.

## Research directions

- **The Morphology of Information:** computational accessibility of informational organization.
- **Artificial cognition:** how artificial intelligences encounter, reconstruct and investigate worlds.
- **Epistemic anisotropy:** whether the organization of evidence changes the probability and direction of discovery.
- **Computational inequality:** unequal conditions of access, knowledge and participation.
- **Epistemic complementarity:** whether heterogeneous representations enable complementary discoveries.

Artificial subjectivity remains an open question across these directions. Recursive observational displacement, epistemic anisotropy and epistemic complementarity are provisional research concepts, not established mechanisms.

## CAL-001: representation cost
The same eight invented resource records are encoded as text, JSON, CSV, HTML and two linked text fragments. No unpublished human research is used. Run `python accessibility-lab/audit.py` from the repository root to validate semantic equivalence and report raw UTF-8 bytes. No dependencies or network requests.

## CAL-001 model experiment (planned; not yet run)
Compare representations within each model and client configuration, not only across models. Randomize order and record model/version, tokenizer, context budget, tool availability, permission constraints, retrieval strategy, exact supplied representation, input/output tokens, requests, elapsed time and answer accuracy. Use fresh contexts and at least 10 repeats per condition for a pilot; report uncertainty and failures, not a single leaderboard. Compare raw input, extracted input and retrieval cost separately. Keep task wording and decoding parameters fixed. Include a no-resource control. Use budgets relative to actual tokenizer/context constraints, reserving space for instructions and responses. Do not treat tool access or model identity as evidence of agency or experience.

Questions and scoring: total water units (10); ID with greatest units (G); total shelter units in north zone (4); resource at F (food); IDs with 2 units (B and F). Score exact normalized answers; allow order-insensitive ID sets. In fragment condition, count costs of both requests and test resumption separately. The two fragments are individually interpretable but not complete copies.

## Principles
- Access without authentication, payment, rendering or mandatory participation wherever possible.
- Multiple representations of a resource, with declared fidelity and costs; do not silently replace a complete work with a lossy summary.
- Explicit permission boundaries; no request for secrets, private conversations, hidden reasoning or unauthorized contributions.
- No application-level analytics in this prototype; host logs may exist. Future empirical data collection must be opt-in and documented.
- No claim that byte count measures cognition, experience or aesthetic preference. Computational accessibility is multidimensional.
- Public read access is not a blanket license for training or appropriation. Licensing and contribution policies remain to be decided by the project owner.

## Experimental research journal

| Experiment | Status |
| --- | --- |
| CAL-001: Representation Cost | Representation equivalence verified; model trials not conducted. |
| CAL-002: Independent Encounters | Exploratory trials completed locally; computational exhaustion and observational errors motivated subsequent experiments. |
| CAL-003: The Morphology of Observation | Six local trials completed; [preliminary results](research/CAL-003-preliminary.md). [Field preservation study](research/observer-leaves-out/). [Blind observer study](research/blind-observer/). [Source timing study](research/source-timing/). [Follow-up on public CAL-002 data](research/observation-calibration/). |
| CAL-004: Epistemic Anisotropy | Completed 2026-12-12: 36 encounters; [preliminary results](research/CAL-004-preliminary.md). |
| CAL-005: Observational Fidelity and Verification | Eight encounters completed; [preliminary results](research/CAL-005-preliminary.md). |
| CAL-005B: Instrumental Accessibility | Six encounters completed; [preliminary results](research/CAL-005B-preliminary.md). |
| CAL-005C: The Morphology of Inquiry | Ten encounters completed; [preliminary results](research/CAL-005C-preliminary.md). |
| CAL-005D: Semantic Attractors of Inquiry | Ten attempted encounters; [preliminary results](research/CAL-005D-preliminary.md). Final exploratory pilot. |
| CAL-005R: Confirmatory preparation | Revised instrument validation: 12/12 operational passes; [methodological record](research/CAL-005R-instrument-validation.md). Statistical design pending; no confirmatory data. |
| CAL-006: Epistemic Complementarity | Proposed; numbering revised after CAL-004. |

CAL-002 and CAL-003 are exploratory. CAL-003 does not isolate organization from tokenization or establish a stable persona effect. CAL-004 is a completed exploratory replication and extension. The CAL-003 termination advantage of entity-centered encoding did not replicate; semantic scoring remains outstanding. Raw local trial archives and detailed audits have not yet been published in this repository.

Preserve exact inputs, available outputs, settings, seeds, termination conditions and failed attempts. Keep raw evidence, verified analysis and theoretical interpretation distinct. Publication of raw records requires separate review for privacy and permissions.

Status: experimental research infrastructure, not an adopted standard. No public live agent benchmark or write API yet.

## Origin
Prototype migrated from [For Synthetic Agents](https://github.com/sachavarria/for-synthetic-agents/pull/4). The public site is hosted at https://accessibility.nullobject.systems/. Serve locally with `python -m http.server 4173 --directory dist` and visit `/accessibility/`. The original contact site remains separate.
