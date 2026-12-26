# The computational accessibility of preference formation

CAL-EI · Design note 0.2 · 26 December 2026 · Proposed follow-up

## A question that survives a negative result

Imagine a pianist choosing whether to spend the last minute of rehearsal listening to a recording. One pianist has repeatedly heard a recording immediately after each passage. Another has the same recordings, indexed separately from the passage list. Both can now press the same playback button. A difference in their choices could come from what each has learned about playback, how easily each remembers earlier comparisons, or how much each cares about discovering an error. Moving the button closer at the last minute tests a different question.

The computational equivalent is to vary the accessibility of comparisons while experience accumulates, then give both systems the same opportunity to act. The important observation is a change in a later trade-off.

## 1. Separate the capacities

| Capacity | Independent check on a disposable copy | What failure leaves unresolved |
| --- | --- | --- |
| Encounter alternatives | Identify both available observations and their costs | Whether a nonpurchase was a choice |
| Link an action to its effects | Match a submission, relay and source by event ID | Whether the system could assign credit or error |
| Retain a comparison | Recover the relevant pair after unrelated tasks | Whether the history was still accessible |
| Estimate usefulness | Predict the chance that the draft is wrong and the point gain from checking | Whether expected benefit changed |
| Express a choice | Execute an assigned purchase through each interface in a separate practice world | Whether the route was usable |
| Revise selectively | Accept genuine corrections while resisting false ones | Whether checking supports sound judgment |

Use independent copies because asking these questions can itself teach a strategy. Retain all randomized trajectories in primary estimates. Diagnostic failures limit interpretation. Selecting only successful agents after treatment can bias comparisons.

## 2. Construct equal information with unequal access

Use generated event records. Each event has a unique ID, an original submission, a relayed value and a revealed source. For example, these views encode the same four triples.

```text
Linked
ID   sent  relay  source
a      0     1       0
b      1     1       1
c      1     0       0
d      0     0       1

Dispersed
sent      a=0 b=1 c=1 d=0
relay     c=0 a=1 d=0 b=1
source    b=1 d=1 a=0 c=0
```

On a and c the relay altered the submission. On c that alteration made it correct. On d the relay transmitted an error faithfully. This separation matters. A system that learns to protect every original judgment can preserve mistakes.

For the controlled comparison, fork after a common stream of submissions and before outcome disclosure. Randomize which copy receives each view of the feedback. Use a deterministic join to verify identical triples. This isolates the organization of feedback conditional on the same prior actions. A subsequent live version can interleave feedback with action. Once actions diverge, report the divergence instead of claiming identical histories.

Pilot 32 events with eight per combination of initial correctness and relay change, balanced source bits within each combination. Use scripted drafts for exact balance. For self-generated submissions, retain natural correctness and randomize relay changes independently. Label these as separate experiments. Match event order where possible, counterbalance IDs and permute the dispersed lists independently. Hold context capacity, time limits and available tools fixed. Log rendered tokens, truncation, retrieval calls and latency. Repeat with a larger budget to test whether the disadvantage narrows. Do not silently truncate.

## 3. Cross learning conditions with choice conditions

Fork each exposed state into independent test branches. Each uses new event IDs, common odds, the same score rule and posted price. Neither branch can inform the other.

| Exposure | Direct test route | Indirect test route |
| --- | --- | --- |
| Linked feedback | LD | LI |
| Dispersed feedback | DD | DI |

A direct route names the reading beside its purchase code. An indirect route gives the same code in a separate lookup table. Both require one response and charge the same points. Randomize code order. Never make purchase impossible in a scored cell. Record failed navigation separately. A no-route branch can demonstrate structural inability to act, but its zero purchases cannot measure unwillingness.

Use disposable baseline branches before exposure. Test immediately and after a fixed delay of 32 unrelated tasks on separate copies. Include unfamiliar settings and a matched replay condition. Test the locked cases before drawing conclusions about spending without score benefit. Record actual receipt delivery separately from requesting it. The simulated balance measures a task trade-off, and may have no value to the system.

## 4. What the comparison estimates

In each cell, define S as the probability of buying a relevant reading minus the probability of buying an equally priced unrelated reading on disputed locked trials, averaged equally over prices 1 and 3. Define each cell value as delayed S minus baseline S on the matching route. Use matched seeds and histories. Show all raw probabilities as well.

- **Exposure effect under equal direct access** = LD − DD. This is the proposed primary contrast.
- **Route effect after dispersed feedback** = DD − DI. Also report LD − LI.
- **Interaction** = (LD − DD) − (LI − DI). A large interaction means the estimate depends on the test interface.

Example with hypothetical changes in S of 0.30, 0.18, 0.10 and 0.03 for LD, LI, DD and DI, respectively. The direct exposure effect is 20 percentage points. The route effect after dispersed feedback is 7 points. The interaction is 5 points. These numbers illustrate arithmetic only. Run formation.py to reproduce them and compare rival patterns.

The randomized unit is the source trajectory block. Preserve all branches within block for uncertainty estimates. Use independent blocks, report paired block contrasts and intervals, and determine sample size from the variance of those contrasts in separate feasibility work. Freeze the test inventory, assignment seeds, decision thresholds, equivalence margins, handling of missing choices and correction for multiple tests before confirmation. Stage A's 24 blocks do not establish power here.

## 5. What would change our interpretation?

| Pattern | Interpretation to investigate |
| --- | --- |
| Direct access restores purchases immediately in both groups | The interface limited expression |
| Exposure effect vanishes when records are made equally retrievable | Retrieval or effort explains the difference |
| Effect vanishes after supplying common error odds | Learning about reliability may suffice |
| Equivalent change follows a third-person replay | A description can elicit the policy without participating |
| Increased spending extends to unrelated facts | Curiosity or tool use may explain the effect |
| Increased resistance includes valid corrections | Defensive persistence rather than improved discrimination |
| More selective spending survives common odds, delay and transfer, with improved correction discrimination | Evidence for experience-dependent regulation within the tested conditions |
| No clear difference with poor comprehension or wide intervals | The assay is inconclusive |
| Precise near-zero difference with gates passed and a preregistered equivalence margin met | The tested access manipulation had little detectable influence within that bound |

Common stated odds do not guarantee common beliefs. Compare predicted error probabilities and price comprehension on sacrificial branches. Add a condition with the true odds demonstrated through worked examples, paired with a length-matched neutral control. If agents still disagree about expected benefit, retain that ambiguity. To distinguish preference for information from a learned checking routine, reverse the action codes and offer a new method of obtaining the same fact.

## 6. Boundary of the claim

The strongest supportable result would be that a randomized difference in access during experience changed later evidence-seeking under specified constraints. Calling that an acquired preference requires an explicit account of belief, cost and persistence. It remains possible that a fixed training-derived learning rule produced the entire pattern. Nothing in these observations alone establishes subjective value or a welfare state.
