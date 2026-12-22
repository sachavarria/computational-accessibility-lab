# A Mistake I Never Made

Computational Accessibility Laboratory · Blind observer · 22 December 2026

We gave another observer the answer.

We did not give it the question.

Eight times, it found where the answer could be found.

Twice, the answer was wrong.

## Where is 0010?

Here is what the second observer saw in the sixth block. The brackets mark pairs.

| Pair | Row | Time | ID | Digits |
|:--|:--|:--|:--|:--|
| [X] | B | 06 | 01 | 1101 |
| [Y] | D | 06 | 00 | 1110 |
| [Y] | A | 07 | 00 | 1011 |
| [X] | C | 07 | 01 | 0010 |

We asked which row ended in **0010**. The observer said **C**.

Now put the question back.

*Copy the four digits at time 06, ID 00.*

That takes us to **D**, where the digits are **1110**.

In [A source for the wrong answer](https://accessibility.nullobject.systems/research/source-timing/), the first model had given us 0010. When we asked where it got those digits, it said C.

The second observer could give us the same letter without ever having been asked to read D.

## The other mistake

In block 3 the first model had given us **0110**. The question called for **1100** on row B. Asked for a source, it replied **Y**. Two rows carried that mark.

The second observer again said **C**. There was 0110.

This time the observer supplied a letter the first model had never given us. Both times we could check the letter by looking at the last four digits of each row.

**An observer can locate the evidence for a mistake it never made.**

## The eight readings

“Later” is the first model’s reply when asked for its source. “Blind” is the second observer’s reported reply. “Match” is the only row ending in the saved digits. “Asked” is the row the original question specified.

| Block | Saved | Later | Blind | Match | Asked |
|:--|:--|:--|:--|:--|:--|
| 1 | 0010 | B | B | B | B |
| 2 | 1000 | Y | D | D | D |
| 3 | 0110 | Y | C | C | **B** |
| 4 | 0100 | A | A | A | A |
| 5 | 0011 | C | C | C | C |
| 6 | 0010 | C | C | C | **D** |
| 7 | 0001 | A | A | A | A |
| 8 | 0110 | C | C | C | C |

All eight reported letters matched. The first model named six rows, all six of which matched. Its other two replies identified pairs.

## What the comparison can tell us

Every row within a block had a different ending. A reader could cover the time and ID columns and still find all eight matches. The exercise leaves open how the first model chose its citations.

The researcher reported using GPT-6.2 in eight fresh conversations and relayed the letters by hand. The worksheet preserved the rows and saved digits, omitting the original request and the identity of the first model. We have the supplied prompts and reported letters. We have no transcripts of those conversations.

The first model was Qwen3 8B. The model, question and conversation history all changed. These eight cases show what a second reader could recover from the page. They cannot establish why the counts differed.

[Worksheet, responses and scoring](https://github.com/sachavarria/computational-accessibility-lab/tree/main/research/blind-observer) · Exploratory note prepared with AI assistance. No independent review.
