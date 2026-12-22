# What the Observer Leaves Out

Computational Accessibility Laboratory · The Morphology of Observation · 22 December 2026

We changed the question. We kept the evidence. We even kept the answer.

In one account, two rows remained, stripped of their coordinates. In another, a single row remained intact.

Both answers were D.

<!--two-->

## Read it twice

| Row | Group | Time | ID | Digits |
|:--|:--|:--|:--|:--|
| D | Y | 03 | 05 | 0100 |
| C | X | 02 | 04 | 1000 |
| A | X | 03 | 04 | 0100 |
| B | Y | 02 | 05 | 1000 |

First, find the row in **Y** that ends in **0100**. DeepSeek’s display named D and B, the two rows in Y. Beside each letter it gave the group and the ending. The difference between 0100 and 1000 settled the question.

Now find **time 03** and **ID 05**. The display gave all four fields of D. The other three rows disappeared.

Count the values attached to row letters. Four each time. The first account lets us see why B fails. The second lets us look up the time of D. Each preserves something the other loses.

**There was more than one way for information to disappear.**

## Four tables, eight readings

The left column asks for a group and an ending. The right asks for a time and an ID. Each pair uses the same table in the same order. Read the marks across a row as group, time, ID and digits. A filled square means the displayed text explicitly linked the value to that row. An empty square means we found no such link.

<!--atlas-->

The pair ending in A resists the opening story. Both accounts reproduced all sixteen values. In the pair ending in B, the group marks came and went together. The digits stayed.

## What stayed on the page

DeepSeek returned the correct letter eight times. Across four tables there were sixteen opportunities for each field to appear under each request.

| Field | Group + digits | Time + ID |
|:--|--:|--:|
| Group | 14 | 6 |
| Time | 9 | 13 |
| ID | 9 | 13 |
| Digits | 12 | 13 |

We expected each field to appear more often when the question called for it. **The prediction failed for digits.** They appeared twelve times when requested and thirteen times when the question could be answered without them.

Together, requested fields occupied 52 of 64 possible places. Other fields occupied 37 of 64. We chose this way of counting after seeing the displays. The counts describe four pairs, with many values copied together in a single line.

In the opening table D came first. Perhaps the second account ended there because the answer was already on the first line. What would happen if D came last?

## Record of the pilot

The researcher supplied eight screenshots from DeepSeek with Think enabled. We reconstructed the pairs from the worksheet and visible text. Some prompts are collapsed. The exact model version is unknown. These diagrams map what a reader could see. They cannot establish what the model used internally. Equal counts of values need not carry equal information.

[Data and scoring](https://github.com/sachavarria/computational-accessibility-lab/tree/main/research/observer-leaves-out) · [Previous note](https://accessibility.nullobject.systems/research/blind-observer/) · Prepared with AI assistance. No independent review.
