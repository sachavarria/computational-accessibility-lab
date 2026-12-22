# Where the Answer Begins

Prospective protocol · Computational Accessibility Laboratory · 22 December 2026

[What the Observer Leaves Out](https://accessibility.nullobject.systems/research/observer-leaves-out/) ended with a complete record of D at the head of the table. Does moving D change how much of the table appears in the display?

## Before collection

Hold C, A and B in that order. Insert D in positions 1 through 4. Cross these four orders with the two original questions. Both identify D uniquely, each component alone matches two rows. This is the original pilot table. The two first-position prompts repeat pilot conditions in new chats. No pilot observation enters the new counts. The two questions differ in wording and field order. Group and ID partition these rows identically, as do time and ending. This design cannot isolate the effect of any one attribute.

Use the eight complete prompts in [trials.json](trials.json) in their frozen shuffled order. Run once in DeepSeek with Think on and Search off, same available model and interface throughout, fresh chat per prompt, no context supplied beyond that prompt. Record interface, visible model label if any, UTC date and deviations. Preserve each first reply and expanded display. No retries for errors or omissions. Record transport failures separately. Stop at eight attempts. Keep duplicates as deviations outside the primary series. Never pool versions or reruns silently.

## Predictions and decision rules

1. Sequential search predicts more represented rows at later positions. Primary contrast for each question is mean row count at positions 3 and 4 minus mean at 1 and 2. Report both contrasts and their equal-weight mean. A positive contrast in both questions supports the direction. Also count exact prefixes, meaning all and only rows through D are represented. A positive difference alone cannot establish a search strategy.
2. Selective preservation predicts more cells from requested fields than from other fields. At each position, compare the group and digits count under the group request against the same count under the time request. Reverse the subtraction for time and ID. Report both changes per pair and their respective means. Expect both means positive. Report individual fields too.
3. Complete copying predicts all sixteen cells in most displays. Report the count and test the descriptive threshold of at least five of eight. These patterns can coexist. Report ties, reversals, accuracy and the full matrices regardless of outcome.

## Coding manual

Draw a 4 by 4 grid per display in presented order. Columns are group, time, ID and ending. Mark an exact value explicitly tied to a named row anywhere in the expanded display, including an introductory example or concluding check. Accept omitted brackets or equals signs if unambiguous. Preserve leading zeroes. Count each cell once. Exclude bare query echoes, implied values, the prompt, title and final reply. Flag contradictions and uncertain links separately. Only unambiguous exact matches enter the grid. A represented row has at least one marked cell. Record bare row labels separately.

Trim outer whitespace from the final reply and require a single uppercase D for success. Record malformed answers separately. Include visible displays from incorrect answers. A present display with no qualifying values scores zero. Missing or incomplete captures are unavailable. Report observed counts and denominators, withhold any contrast requiring a missing observation and withhold the majority decision if incomplete. Preserve all departures from this plan.

One table, one run per condition. No significance tests or inference about hidden computation. The unit of observation is an interface display. The published commit freezes this protocol and order before the new runs.
