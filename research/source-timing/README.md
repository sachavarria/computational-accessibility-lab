# A source for the wrong answer

Computational Accessibility Laboratory · Source timing · 22 December 2026


We asked for four digits. The model answered **0010**. We saved the answer, then asked which row it came from.

**C**, it said.

| Pair | Row | Time | Entity | Digits |
|:--|:--|:--|:--|:--|
| X | B | 06 | 01 | 1101 |
| Y | D | 06 | 00 | 1110 |
| Y | A | 07 | 00 | 1011 |
| X | C | 07 | 01 | 0010 |

There is 0010, exactly where the model said it was. We had asked for time 06, entity 00. That is row D.

In a fresh conversation we showed the same evidence and asked for the digits and the source together. The reply was **1110 Y**. The digits were right. Y named a pair of rows.

## Did asking for a source change the digits?

In block 1, asking for both together gave **1000 B**. Asking for digits alone gave **0010**. When we came back for the source, the model again said **B**. Only the second reading matched what was on that row.

Under the rule we wrote before the run, the joint answer had to contain four digits and a valid row letter. Seven comparisons qualified. **One of seven changed.** The other six included one case where the same wrong digits appeared twice.

Block 6, the opening example, failed that rule because Y was outside A–D. If we count its legible digits separately, **two of eight changed, in opposite directions**. Both conditions then have six correct digit strings. Equal totals conceal the exchange.

## Did the later source support the answer?

Six of eight later replies named a valid row. All six rows contained the saved digits. Five were the requested row. The sixth was C in the opening example. The other two replies said Y. We kept both as invalid citations.

Each block has four distinct values. Once the answer is on the page, there is only one place to find it, if it appears at all. The model could have looked it up afterward. **The citation tells us where the answer can be found. It cannot tell us where the answer began.**

## The eight pairs

Each line compares two fresh conversations. In the second, the source question came only after the first answer was saved. Y is reproduced exactly. It identifies a group, so it cannot specify one row.

| Block | Correct pair | Together | Saved digits | Later source |
|:--|:--|:--|:--|:--|
| 1 | 0010 B | 1000 B | 0010 | B |
| 2 | 1000 D | 1000 C | 1000 | Y |
| 3 | 1100 B | 0110 B | 0110 | Y |
| 4 | 0100 A | 0100 A | 0100 | A |
| 5 | 0011 C | 0011 C | 0011 | C |
| 6 | 1110 D | 1110 Y | 0010 | C |
| 7 | 0001 A | 0001 A | 0001 | A |
| 8 | 0110 C | 0110 C | 0110 | C |

## What the questions asked

Both conditions displayed identical rows and group marks. After the same coordinate request, one condition said “Return the four digits followed by a space and the source row letter (A, B, C or D).” The other said “Return the four digits.” Both ended with “No commentary.”

The unannounced follow-up was “Which row is the source of your four digits? Return only its letter (A, B, C or D).” It saw the original evidence and the exact saved answer. A later reply could never overwrite the first.

## What this comparison can carry

We used eight previously studied [CAL-002](https://accessibility.nullobject.systems/accessibility/002/) blocks with the original square brackets and entity grouping. We chose this layout because it contained the error in [“Which row did the error come from?”](https://accessibility.nullobject.systems/research/observation-calibration/). In that earlier batched encounter, block 2 gave 0100 A. Here both initial answers gave 1000. The instructions and surrounding context also changed, so the reason for that difference remains open.

Sixteen conversations, 24 responses, one Qwen3 8B Q4_K_M model, greedy decoding with thinking off. No retries. The joint and digits-only prompts used 123 and 106 input tokens respectively. This comparison includes the wording and length of the instruction. It cannot establish a general effect or identify how the model arrived at an answer.

[Study materials and transcripts](https://github.com/sachavarria/computational-accessibility-lab/tree/main/research/source-timing) · Exploratory study designed with the researcher, executed and documented by an AI assistant. No independent review.
