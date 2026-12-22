# Reproducing the source-timing comparison

This is a separate study using the public CAL-002 fixture. Original source records and earlier results are preserved in the [prior study](https://github.com/sachavarria/computational-accessibility-lab/tree/2df7168af1cad19ab95430f81a0f851fe362b410/research/observation-calibration). The earlier article remains unchanged.

## Audit without inference

Use Python 3.12 with assertions enabled from this directory. All audit scripts need only the standard library. Download the [original CSV](https://raw.githubusercontent.com/sachavarria/computational-accessibility-lab/2df7168af1cad19ab95430f81a0f851fe362b410/dist/accessibility/002/global.csv) to check every input value against its public source.

    python test_scoring.py
    python score.py
    python verify.py /path/to/global.csv

The last command also works without a CSV argument for a transcript-only audit. Keep all digits as text when reading items.csv. Open the transcript JSON to inspect the precise wording. In runs, N_joint contains the joint answer. N_delayed is the **saved** first answer. N_delayed_source records the second turn, including the first answer and its SHA-256 digest in parent. There are no separate results from asking the model to reconstruct what it said.

The input rows come from the previous matched entity_square prompts, with the multi-question instructions and block numbers removed. The four digits represent received, signal, memory and effect in that order. The fixed X/Y tags pair observations by entity. Source letters A–D are distinct within a question, as are the four observed values. A and B have their original names, before the previous diagnostic swap. The prompts were generated from evidence.txt by design.py. The copy in design.json also specifies the order of the conversations. The follow-up is included there for reproducibility. It appears only in the second user message in the actual delayed conversation.

The frozen.sha256 list covers the design, scoring and inference scripts, evidence and plan before generation. Its own SHA-256 was f789ce8c6766cd205c2dc9e3bc2179342b1116371744b12de46224a4a0cb563f. This is an internal record without an external timestamp. The verification and synthetic test scripts were added separately.

## Repeating inference

Use a new directory containing run.py and design.json, without a runs directory. Use [llama.cpp b13586](https://github.com/ggml-org/llama.cpp/releases/tag/b13586) and [Qwen3 8B, Q4_K_M](https://huggingface.co/Qwen/Qwen3-8B-GGUF/tree/7c41481f57cb95916b40956ab2f0b139b296d974). Model digest and runtime arguments are pinned in run.py. No weights are bundled.

    python run.py /path/to/llama-server /path/to/Qwen3-8B-Q4_K_M.gguf

The server binds loopback. The same model process serves all requests. Each conversation begins with a single user message. Prompt caching is disabled in the request. The follow-up carries only the original prompt and its recorded reply before the new question. The runner writes and synchronizes the initial response to disk and rereads the file before creating that request. Separate checks compare the saved digest, history and original text. A digest verifies consistency, not a trusted external timestamp.

Greedy decoding with thinking disabled, seed 3003, context 2048, 128-token completion ceiling, four CPU threads. Runtime or hardware differences may change outputs. The complete user and assistant text, stop reasons and token counts are preserved. Server-specific response identifiers, machine paths and timings are omitted from the portable data.

## Interpretation

The experiment tests the entire change in instructions and requested response, including its length. It does not isolate a psychological mechanism or measure model memory directly. The earlier batched study included other questions in context, different instructions and a longer output. Contrasts with it are descriptive. These eight previously examined blocks cannot provide a population error rate.
