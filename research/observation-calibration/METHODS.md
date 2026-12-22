# Reproducing the calibrations

All paths below start in research/observation-calibration of the CAL repository. Use Python 3.12 with assertions enabled. Only standard library modules are required to audit the saved observations.

    python verify.py
    (cd first && python pilot.py score prompts responses.json)
    (cd matched && python score.py responses.json)  # expected nonzero exit
    (cd matched && python whitespace_check.py)
    (cd letters && python classify.py ../matched/responses.json responses.json)

The verifier reads the CAL-002 CSV, checks the local pre-inference hashes, reconstructs each answer from the displayed rows and query, checks the pair marks and compares item-level outcomes. The saved responses contain final model text, stop reasons and token usage only. The file named private.json is the scoring key withheld from the model. It contains public fixture data and trial order only.

To regenerate in a scratch copy, use these commands. The last command rewrites the matched prompts.

    (cd first && python pilot.py calibrate ../../../dist/accessibility/002/global.csv regenerated && diff -ru prompts regenerated)
    (cd first && python match.py ../../../dist/accessibility/002/global.csv && diff possible-future-probes.csv ../matched/possible-future-probes.csv)
    (cd matched && python prepare.py ../../../dist/accessibility/002/global.csv && sha256sum -c frozen.sha256)

The first/CAL-003.md file is the earlier design proposal. The proposed Danta experiment was never run here. The plan.md files specify the actual calibrations. First used the public 24-tick by 8-entity slice, taking disjoint pairs along each axis. Of 48 rectangles, 29 contained four distinct values. The matched selection considered all corners and found 21 rectangles with at least one target meeting the equal-distance condition. It took the first feasible eight rectangles with distinct target values using sorted backtracking. This is a deliberately selected sample. The original scores remain unchanged.

For the matched test, the two candidate errors still flank the target, one above and one below. The row labels cycle with a randomized offset so each role has each letter twice. Relative letter order therefore carries structure. Digits and letter are emitted sequentially and may influence each other. The second response component is a consistency check, not an independent measurement of mental state.

To repeat any condition set use infer.py inside its own study directory with no existing runs folder. The saved responses.json is outside that folder. The script launches a temporary local CPU server on loopback. Pass the paths to the [llama.cpp b13586](https://github.com/ggml-org/llama.cpp/releases/tag/b13586) llama-server binary and [Qwen3-8B-Q4_K_M.gguf](https://huggingface.co/Qwen/Qwen3-8B-GGUF/tree/7c41481f57cb95916b40956ab2f0b139b296d974). No weights are bundled.

    python infer.py /path/to/llama-server /path/to/Qwen3-8B-Q4_K_M.gguf

The model checksum is pinned in the script. Thinking off, no tools, greedy decoding, seed 3003, 2,048 context, maximum 128 generated tokens. One user message per encounter. CPU implementation changes can affect output. Additional generations should be identified as new runs.

## Deviations and diagnostic

The pre-set matched scorer reports an inconclusive result and exits nonzero. Its empty traces.csv is a byproduct. The separate whitespace check requires two ASCII spaces before each of the seven newlines in each saved reply and verifies reversibility. Its posthoc.csv is the secondary analysis. The scorer does not reinterpret any digits, labels or line order.

The third run was prompted by the outcomes in the second. The script letters/swap.py takes ../matched/prompts as its argument when run from letters. The new parser explicitly allows trailing spaces. The three selected cases are matched entity_round blocks 2 and 6 and entity_square block 2. No hypothesis test or confidence interval is warranted for these selected cases. The 32 rows of changes.csv include every comparison. The column row_changed compares the row selected by the reported letter after decoding the swap. It does not certify the source of the digits. Keep four-bit strings as text when importing CSV files.
