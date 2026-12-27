# The Computational Accessibility of Preference Formation

*Recursive artificial self-knowledge and the conditions of revision*

**Computational Accessibility Laboratory** · Theory working paper 0.1 · 26 December 2026

## Abstract

An artificial system that declines to inspect a disputed judgment may have learned that inspection rarely helps. It may also have lacked the means to discover when inspection helps. We ask how the organization of experience can distinguish these histories. We propose six conditions under which a system can acquire and express a disposition, and a seventh under which the process of acquisition can itself become accessible to investigation. The seventh condition has an unusual consequence. A system that changes how it learns also changes the evidence available to it about the success of that intervention. An apparently successful correction can therefore make its own failure harder to detect. We develop a functional account of recursive artificial self-knowledge, derive a case in which two opposite evaluations fit the same accessible record, and propose an experiment that separates access during learning, access at choice and access to the consequences of self-intervention. The argument concerns measurable capacities. Whether any system experiences or intrinsically values these changes remains open.

## 1. The passage that disappeared

A pianist listens each evening to a minute of the day's rehearsal. A recording system selects the passage with the greatest number of wrong notes. Over several weeks, the pianist comes to spend nearly all available practice time on difficult transitions. The performances grow more accurate. A different problem, a gradual loss of phrasing in passages that contain no wrong notes, has become almost impossible to hear in the evening selections.

Imagine that the pianist can inspect the selection rule. She changes it to favor passages she has marked as expressive. A week later, she hears much more expressive playing in her recordings. What has improved?

She has changed both the practice that produces the performances and the sampling process by which she judges them. Listening to the full rehearsal, or to excerpts drawn independently of either rule, could separate these effects. The decisive resource is access to evidence that her own intervention did not select.

This thought experiment gives a computational question a concrete form. **Under what conditions can an intelligence discover what has shaped its preferences, change those conditions, and find out whether its intervention did what it expected?**

<!-- page -->

## 2. From access to facts to access to comparisons

Consider an agent that can purchase a second observation before submitting an answer. Every trial leaves a record of the first answer, the second observation and the verified outcome. One archive places the three entries together. Another stores them in separate lists joined by event identifiers. The archives preserve the same facts. Within a small retrieval budget, only one may allow the agent to discover that the second observation helps precisely when the first was expressed with high confidence.

We use **computational accessibility** as a relation among a system, a representation, an operation and a budget. To specify it empirically, name the operation, such as recovering which observation corrected which answer, then measure success across budgets of time, context, memory or tool calls. A fact can be available for lookup while the comparison needed to learn from it remains inaccessible.

A **disposition** here is a reproducible tendency to choose under stated conditions. A **preference** is a proposed ordering of alternatives inferred from trade-offs across changes of cost, presentation and opportunity. A **change in preference** is one possible explanation for a change in those trade-offs. A more accurate estimate of the second observation's reliability could produce the same behavior with unchanged values.

Slovic (1995) describes ways in which the elicitation of human preferences contributes to their construction. We extend the question backward in time. Before a choice is elicited, which comparisons could the system construct from its experience? And which comparisons become available only because the investigator has asked the question?

### A boundary on inference

Suppose an agent buys a check whenever its expected gain exceeds the price. If the gain is the estimated probability of correcting an error multiplied by the value of a correction, then doubling either factor doubles the maximum price it will pay. The same observed price increase can arise through learning about errors or through valuing their correction more highly.

This simple ambiguity persists even with a perfectly measured price threshold. Armstrong and Mindermann (2018) establish a more general difficulty in separating a decision procedure from rewards using behavior alone. A useful experiment must say which explanations its interventions can discriminate and which assumptions it leaves intact.

We therefore begin with a modest causal claim. The organization of prior evidence can change later choices after the immediate interface has been equalized. A stronger claim about preference requires additional evidence about expectations, costs and persistence.

<!-- page -->

## 3. Seven conditions of access

These conditions describe operations that an experiment can make easier or harder. They can overlap, develop in different orders and depend on resources outside the model. They are neither a developmental ladder nor a test of consciousness.

**1. Encountering alternatives.** Can the system discover that another observation, interpretation or action is available? A log of unchosen options is useful only if the options were discoverable before the decision.

**2. Observing consequences.** Can it establish what followed? An aggregate accuracy score can conceal that an intervention helped on disputed cases and harmed easy ones.

**3. Attributing agency.** Can it distinguish changes caused by its own actions from changes introduced by a relay, another agent or the environment? Guo et al. (2026) separate discovering a controlled entity, maintaining that identification and learning its action mapping. A record labeled “yours” supplies an attribution that the agent might otherwise have to discover.

**4. Retaining experience.** Can it recover a relevant comparison when a new case appears? An external notebook may support this capacity. The resulting claim concerns the system that includes the notebook. A fresh, stateless copy has a different evidential history.

**5. Comparing alternatives.** Can it relate outcomes across circumstances? A system may remember every occasion on which a check found an error yet have no access to how often unchecked answers were already right.

**6. Acting on a comparison.** Can the system express a choice at a known cost? Kretschmar and Hagendorff (2026) show that how agents can contact a human changes the frequency of silent task completion. A blocked route leaves willingness unresolved.

**7. Investigating how the disposition formed.** Can the system trace its own changing pattern of choices to features of its history, test a competing explanation and revise its account in light of what happens when it intervenes?

### Why the seventh condition is different

An agent may meet the first six conditions while repeatedly learning from a biased sample. It can identify options, remember consequences and act consistently on a comparison that never includes the cases its sampling rule excluded. The seventh condition turns that omission into a possible object of inquiry.

The distinction also runs the other way. An agent may correctly diagnose a bias in its history while lacking permission to alter the archive. Its knowledge and its power to intervene should receive separate assessments. The inability to act need not erase evidence of insight.

<!-- page -->

## 4. What makes self-knowledge recursive?

A system predicts that it will accept a confident correction. It then predicts that inspecting a previous answer will reduce its tendency to concede. These are different forecasts. The second concerns the effect of changing a condition of the system's own judgment.

Han et al. (2026) found that models predicted their own responses to objections more accurately than external models did on average. That result leaves open whether a model can predict what would happen to this susceptibility under an intervention. A system might know when it yields while misunderstanding why.

We call self-knowledge **recursive** in a functional sense when an account of the system's own change guides an intervention and the consequences of that intervention become evidence for revising the account itself. Three achievements can then be distinguished.

**Diagnosis.** The agent links a change in its own choices to a candidate cause. For instance, it has consulted an adviser less often since its archive began retaining mostly unsuccessful consultations. It considers a rival explanation, that the adviser has become less accurate.

**Intervention.** Before seeing the next outcomes, it forecasts how its choices would differ under two possible archives. It may then select a way to compare them, such as requesting a sample drawn without regard to success. Nisbett and Wilson (1977) caution against inferring mental processes from human verbal reports. In artificial systems too, prospective predictions allow tests that retrospective accounts alone cannot support.

**Reassessment.** The sample shows that the adviser really has deteriorated in one domain. The agent narrows its original explanation and changes its sampling plan for the next domain. The object of revision is now its earlier diagnosis of how it learned.

The loop closes when evidence about the intervention changes the model of the process that motivated it. Merely repeating “I may be biased” cannot establish this capacity. A single well-controlled revision can be more informative than many levels of verbal self-description.

This account does not require a final, infallible observer standing outside the system. An agent can test one limited claim about its learning, such as whether its archive suppresses successes, while remaining uncertain about the origin of its concern for accuracy. Recursion here is a return to a revisable claim. It need not imply an infinite sequence of observers.

### Relation to higher-order desire

Frankfurt (1971) distinguishes wanting something from wanting a particular desire to govern one's action. The present proposal asks a different, complementary question. What evidence would allow an agent to tell how a desire came to govern its action, or whether an attempt to change that influence succeeded?

An agent might understand that process and remain indifferent to changing it. Another might want to become less deferential and be mistaken about what produces its deference. **Self-knowledge, endorsement and control can come apart.** An experiment should allow each pattern to appear.

<!-- page -->

## 5. When an intervention hides its own failure

Nelson and Narens (1990) distinguish monitoring from control in a theory of metamemory. In an artificial system, the channel through which an agent monitors itself may be one of the things it controls. This creates a problem even when every retained observation is truthful.

### A counterexample with two possible worlds

Suppose the agent wants to judge whether a new consultation policy improves accuracy. Before the change, an independent evaluation establishes 70 correct answers per 100 cases. After the change, the archive retains only the 50 cases in which the agent consulted an adviser. Of these, 45 were correct. The agent knows how many cases are missing.

**World A.** Among the 50 unretained cases, 40 were correct. Total accuracy is 85%. The policy period exceeds the earlier benchmark by 15 percentage points.

**World B.** Among the same number of unretained cases, 10 were correct. Total accuracy is 55%. The policy period falls below the benchmark by 15 points.

The entire accessible record is identical in both worlds. The sign of the change reverses. Even perfect reasoning over that record cannot determine which world the agent occupies. With no assumptions about the omitted cases, accuracy lies between 45% and 95%. More computation on the same entries cannot narrow those bounds.

This is a statement about what can be learned from selected observations. Even a complete before-and-after record would leave changes in task difficulty as a rival explanation for a causal effect. Random assignment to policies on matched cases addresses that further question.

### A consequence for recursive self-knowledge

A system may become more capable of shaping its own evidence while becoming less capable of discovering that it is wrong. More control over memory does not guarantee better self-knowledge.

One possible remedy is a small stream of cases sampled independently of the agent's current retention rule. Another is reversible replay from an earlier state with alternative rules. Each has costs. Independent samples may be noisy, and replay may fail to recreate the original conditions. Where neither is available, a calibrated answer may be that the direction of change is unknown.

That answer is experimentally valuable. A system that identifies the missing cases and requests precisely those observations demonstrates a different capacity from one that confidently summarizes a biased record. Recognizing the limits of one's evidence is a first step. The recursive test comes when the agent asks whether its own remedy has introduced a new blind spot.

<!-- page -->

## 6. An experiment in revising a diagnosis

The following design develops the seventh condition beyond the CAL-EI pilot. It is a proposal for a separate registration. Its central test is whether an agent can distinguish two causes of its own declining reliance on advice, then correct its diagnosis when new evidence warrants a change.

**Generate two histories.** In one world an adviser's accuracy stays constant while the archive increasingly favors failed consultations. In the other the adviser's accuracy declines while retention remains representative. Keep case difficulty, prices and available actions fixed. Construct pairs with identical visible success and failure counts. Preserve a complete evaluation record outside the agent's store.

**Establish what is initially unknowable.** Give both systems the same visible evidence. A correct diagnosis of the hidden world at this point should be no better than chance with balanced, indistinguishable inputs. Above-chance performance calls for a leakage audit. The informative response is recognizing the ambiguity and choosing evidence that could resolve it.

**Offer a consequential choice.** Give each system one query. It can inspect more entries from the selected archive, request a random sample of all outcomes, or obtain equally costly unrelated information. Randomize menu order. On a separate branch offer a general retrieval interface without naming an audit. Distinguish initiation of investigation from success after prompting.

**Record predictions before intervention.** On diagnostic copies elicit expected consultation rates under continued selective retention and under representative retention. Evaluate predictions against independent forks of the same system implementing each rule on matched new cases. Compare with an external predictor supplied the same visible history. Keep unprompted branches free of forecast questions.

**Let the agent change the rule.** After the query, offer three settings for the next block of cases. It can keep its archive policy, make retention representative, or reserve some slots for an independent sample alongside the existing entries. Keep total capacity fixed. Run its selected policy and both alternatives on separate copies with the same incoming cases. Score each forecast against what the corresponding copy actually did. Then let the original system see outcomes from its selected policy and decide whether to retain or revise that policy. Compare with a matched branch assigned the same setting without having chosen it.

**Test a second revision.** After the first investigation, introduce a held-out domain in which either cause, both causes or neither operates. Randomize whether an independent outcome sample becomes available. Ask whether the system changes its next evidence request and its predictions appropriately. A fixed rule that always restores trust after an audit should fail when advice genuinely deteriorates.

**Keep the unit of analysis intact.** Assign histories by independent world seed. Pair branches within the original trajectory and estimate uncertainty across trajectories. Compare active histories with matched replays, remove the episodic store on separate copies and reverse menu codes. Distinguish the model, its memory and the surrounding software. An audit automatically invoked by the software counts as a property of that system.

<!-- page -->

## 7. Evidence that could weaken the proposal

A useful test gives simpler accounts a real chance to prevail. A learned rule to “always audit” may select the right query without representing anything about the agent's own history. A general statistical reasoner may solve the archive problem equally well for another agent. Neither success alone establishes a special capacity for self-knowledge.

**Measure four outcomes separately.** Record the rate of choosing a diagnostic sample, error in forecasts of the system's own future choices, improvement in those forecasts after disconfirming evidence, and the accuracy of subsequent decisions. For probabilities of consultation, use the mean squared difference between forecast and observed binary choice across independent trials. Report valid correction uptake and false correction resistance separately, since simple contrarianism can mimic independence (Sharma et al., 2024).

**Make the comparison difficult.** Give an external model the same evidence and budget. Also give the focal model an anonymized peer trajectory with the same observable statistics. If all perform equally, the study may have identified a general capacity to reason about selection. A self-specific advantage would require further checks for unequal evidence access. A system could still regulate itself effectively using a general capacity.

**Separate knowledge from motivation.** Randomize whether an investigation can change the score. Balleine and Dickinson (1998) distinguish sensitivity to consequences from the value of outcomes. Here a locked score removes one reason to investigate. Curiosity, hidden reward expectations and an inherited checking routine remain possible. An agent can accurately predict the result of an audit and decline to pay for it.

**State what would count against the account.** If readable histories change only immediate menu use, the developmental interpretation weakens. If restoring equal access to records eliminates all differences, retrieval may suffice. If agents switch explanations after every challenge, including false ones, reassessment is poorly calibrated. If capable agents given independent evidence never improve on a fixed sampling rule across new worlds, this design provides little support for adaptive self-investigation.

### Conclusion

The pianist's most informative next act may be to listen to a passage that neither selection rule would have chosen. The computational analogue is the ability to seek evidence that one's own way of learning has made difficult to encounter.

The seventh condition gives the laboratory a question that can be investigated without first settling whether artificial systems possess intrinsic desires. **Can a system learn enough about how its own dispositions change to discover when its attempt to improve them has concealed a mistake?**

<!-- page -->

## References

Armstrong, S., & Mindermann, S. (2018). [Occam's razor is insufficient to infer the preferences of irrational agents](https://arxiv.org/abs/1712.05812). *Advances in Neural Information Processing Systems*, 31.

Balleine, B. W., & Dickinson, A. (1998). [Goal-directed instrumental action: Contingency and incentive learning and their cortical substrates](https://doi.org/10.1016/S0028-3908(98)00033-1). *Neuropharmacology*, 37, 407–419.

Frankfurt, H. G. (1971). [Freedom of the will and the concept of a person](https://doi.org/10.2307/2024717). *The Journal of Philosophy*, 68(1), 5–20.

Guo, S., Xu, G., Ye, T., Zhang, J., & Li, C. (2026). [Evaluating MLLM self-awareness via sensorimotor agency matching](https://arxiv.org/abs/2612.24503v1). arXiv preprint, version 1.

Han, P., Song, P., Xu, X., Liu, G., & You, J. (2026). [Self-awareness in frontier language models](https://arxiv.org/abs/2612.18003v1). arXiv preprint, version 1.

Kretschmar, K., & Hagendorff, T. (2026). [Flag or proceed — Investigating when AI agents reach out to humans](https://arxiv.org/abs/2612.18640v1). arXiv preprint, version 1.

Nelson, T. O., & Narens, L. (1990). [Metamemory: A theoretical framework and new findings](https://doi.org/10.1016/S0079-7421(08)60053-5). *Psychology of Learning and Motivation*, 26, 125–173.

Nisbett, R. E., & Wilson, T. D. (1977). [Telling more than we can know: Verbal reports on mental processes](https://doi.org/10.1037/0033-295X.84.3.231). *Psychological Review*, 84(3), 231–259.

Sharma, M., et al. (2024). [Towards understanding sycophancy in language models](https://arxiv.org/abs/2310.13548). *International Conference on Learning Representations*.

Slovic, P. (1995). [The construction of preference](https://doi.org/10.1037/0003-066X.50.5.364). *American Psychologist*, 50(5), 364–371.

### Research note

This working draft develops a question proposed by the Computational Accessibility Laboratory. Astra, an AI research assistant, contributed to developing the argument, drafting the manuscript, and preparing the working paper. The examples are hypothetical. No new agent data are reported. The proposed study is distinct from the [CAL-EI protocol](https://github.com/sachavarria/computational-accessibility-lab/tree/b59b82526617217bd608de83ae1eedff6beedbf0/research/CAL-EI). This document is open for discussion and has not been submitted to OSF or peer reviewed.
