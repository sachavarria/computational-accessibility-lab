# Which row did the error come from?

**CAL-003 follow-up · Exploratory instrument study · 22 December 2026**

The correct answer was `1010`. The model wrote `0010`.

Look at the four records the reader saw. We asked for the digits at time 11, entity 04. The letters X and Y marked pairs. In this reading, each pair belonged to one entity.

| Pair | Time | Entity | Digits |
|:---|---:|---:|:---|
| X | 10 | 05 | 1110 |
| Y | 10 | 04 | 0100 |
| Y | 11 | 04 | **1010** |
| X | 11 | 05 | **0010** |

The answer appears on the last line. It also appeared four answers earlier. And it takes just one altered digit to turn the right answer into the one we received.

Which of those facts explains the mistake? The answer alone cannot tell us.

## The prediction that failed

We expected a wrong answer to follow the grouping. If a reader confused two rows marked Y, the answer here would be `0100`. Pairing rows by time instead would make `0010` the predicted alternative. We kept the data, their positions and the question fixed. As a control, we also changed parentheses around the marks to square brackets without changing the pairs.

| Grouping | Parentheses | Square brackets |
|:---|:---|:---|
| By entity | 8 of 8 correct | 7 of 8 correct |
| By time | 8 of 8 correct | 8 of 8 correct |

All four prompts used 678 input tokens each. The only error occurred in the seventh block, when the wrong row was **outside** the marked pair. Changing punctuation alone restored the correct answer. Changing grouping alone did too. The predicted switch between two wrong answers never occurred.

## Asking the reader for a second trace

The first test gave the two alternatives unequal chances to be mistaken for a copying slip. Across eight targets, there are 32 ways to flip a single digit. Two produced the same-time alternative. None produced the same-entity alternative.

For the second test we selected eight blocks in which both alternatives were equally far from the target, each at least two digits away. We also gave every row a letter and asked the model to return the digits and then the row letter. This distinguishes a response that identifies one wrong row twice from a response whose two parts disagree.

### A failure in our scoring code

All four replies had the requested eight lines. The model placed two spaces before every line break. Our scorer expected each line to end immediately after the letter. It rejected every reply. **The planned comparison is inconclusive.** We kept the replies and the original scorer, and did not rerun those prompts.

For a separate analysis after seeing the output, we removed only those trailing spaces and applied the same scorer. Every digit and letter stayed intact.

| Pairing | Parentheses | Square brackets |
|:---|:---|:---|
| By entity | 6 of 8 pairs correct | 5 of 8 pairs correct |
| By time | 7 of 8 pairs correct | 6 of 8 pairs correct |

Of 32 requests, 26 had the correct digits and 24 had both parts right. Three answers identified the same wrong row twice. In the other five, the digits and letter did not identify a single row together. Twice the digits were right and the letter was wrong.

All three complete substitutions followed the entity grouping. **No complete substitution followed time grouping.** Even after the whitespace correction the two-way prediction failed.

### Was it the row or its name?

In block 2, the target was `1000 D`. Both entity-grouped readings gave `0100 A`. Both time-grouped readings gave the correct answer. This looked like a particularly clean example until we noticed that every complete substitution in the study went from D to A. All three involved just two blocks, with the same layout and the same target position.

We therefore planned a separate diagnostic. We exchanged the letters A and B across the prompts and left the data in place. In block 2 the same wrong row would now give `0100 B`. Following the old letter to its new row would give `0001 A`. We recorded both alternatives before the new runs.

### One mistake kept its address

| Entity grouping | Before | After | Outcome |
|:---|:---|:---|:---|
| Block 2, brackets | 0100 A | 0100 B | Same wrong row |
| Block 2, parentheses | 0100 A | 1000 D | Correct |
| Block 6, parentheses | 1011 A | 1110 D | Correct |

Once, the model gave the same wrong digits and supplied the new name of the row that contained them. In the other two selected cases, it recovered the answer. None followed the letter A to its new row. We had required all three to agree before calling the result consistent. **They did not.**

Across the full diagnostic, **8 of 32 digit strings changed** when we exchanged the letters. The digits themselves had stayed in place. Correct digits and letters together fell from 24 to 21 of 32. By entity the new totals were 7 of 8 with parentheses and 4 of 8 with brackets. By time they were 5 of 8 in each style. Each prompt in both lettered tests used 724 input and 48 generated tokens.

The result leaves a question about the instrument. We added a letter to learn where an answer came from. Changing those letters also changed some of the answers we wanted to explain. A row letter is a second response, and the model can get it wrong. The swap affected every block at once, so a changed answer may also depend on earlier output.

A next test would keep the evidence visible in exactly the same form, ask for the digits alone, and save that response before asking for the row in a separate turn. That would prevent the demand for a citation from changing the answer already recorded. It would still leave open whether the citation faithfully describes how the answer arose.

## What we tested

These are two small calibrations and a follow-up diagnostic using the public [CAL-002 world](https://accessibility.nullobject.systems/accessibility/002/). The original [CAL-003](https://accessibility.nullobject.systems/research/CAL-003.txt) and [CAL-004](https://accessibility.nullobject.systems/research/CAL-004.txt) records report how generation ended. Their raw observations were unavailable for this work. We tested exact copying with Qwen3 8B. The original studies asked gpt-oss:20b to investigate a world. The calibrations cannot explain the earlier reversal in completion rates.

[Sclar and colleagues](https://proceedings.iclr.cc/paper_files/paper/2024/hash/6c0e99d736da621403018ca7b32b1a4d-Abstract-Conference.html) documented sensitivity to prompt formatting. Our question concerned the identity of an error. In each prompt we subtracted the number of same-time substitutions from same-entity substitutions and divided by eight. For the second test a substitution required both digits and letter to identify that row.

For the first two calibrations, the prediction required a positive score under entity grouping and a negative one under time grouping in both punctuation styles. Both grouping differences had to exceed the largest absolute punctuation difference. A missing or malformed reply would leave the comparison inconclusive. We fixed these rules locally before each run. The saved hashes are an internal record without an external timestamp.

Each test comprised four fresh prompts with eight requests apiece. Those requests share context. We used one model, one public world, greedy decoding and no retries. The first two tests overlap in source observations and differ in both item selection and response format. Their difference cannot isolate the effect of adding a letter.

## Research record

The [reproduction files](https://github.com/sachavarria/computational-accessibility-lab/tree/main/research/observation-calibration) include the input prompts, answer keys, normalized replies, scoring rules and verification code. Each plan and scoring script was hashed before its own runs. The diagnostic was designed after seeing the second test. The study used local model inference. An AI assistant designed and ran these calibrations and prepared this record at the researcher's direction. The findings have not been independently reviewed.
