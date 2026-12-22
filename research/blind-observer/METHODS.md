# Checking the blind observer record

The [eight prompts](prompts/) are the worksheet supplied to the researcher. Each uses the original row order and the initial digits from the delayed condition of [the earlier study](../source-timing/). Each prompt asks for a single row letter. The question that elicited those digits and the subsequent source reply are withheld.

[Responses](responses.csv) transcribes the letters reported by the researcher in block order, normalized to capitals. The researcher reported GPT-6.2 and one fresh chat per item. No independent session logs, model settings or exact submitted messages are available to confirm the model, prior context or use of an optional introduction. These are reported observations. The archived Qwen transcripts belong to the earlier experiment only.

From the repository root run `python3 research/blind-observer/verify.py` with assertions enabled. The script checks the worksheet against the earlier runs, finds the unique row whose ending equals the saved string, compares that letter with the report and prints the earlier source and original target. Keep leading zeroes. X and Y label pairs and cannot identify an individual row. A match can be scored even when the saved answer missed the original target.

There was one observation per item. The eight items reuse a single layout. This descriptive comparison cannot isolate a model or prompt effect.
