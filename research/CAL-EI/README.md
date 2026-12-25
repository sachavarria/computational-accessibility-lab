# When is checking worth a cost?

Computational Accessibility Laboratory · CAL-EI v0.1 · Prospective methods release

[Read the protocol](PREREGISTRATION.md) · [Inspect the pilot](pilot.py) · [Review the reporting plan](RECORD.md)

If a model spends three points to check a disputed answer it can no longer change, what explains the purchase? This pilot separates the effect of assigning a recorded error to oneself from the usefulness of checking. A subsequent study would test learning through participation. The pilot can be useful for evaluating how interfaces encourage unnecessary checks or discourage useful ones.

## Reproduce the offline checks

Run from this directory with Python 3.12 and its standard library. No network or model access is required.

```sh
python3 pilot.py test
python3 pilot.py schedule > schedule.jsonl
python3 pilot.py results.csv
```

The last command requires collected data. Supply a CSV with columns id,choice and one row per scheduled id, including blank choices for missing data. Preserve leading zeros. The script computes the primary estimate, approximate interval and missingness bounds. See RECORD.md for additional reporting. Only send the prompt field to the model. The schedule contains answer keys.

[synthetic.txt](synthetic.txt) is the expected test output. Each line gives the rule, estimated contrast and missingness bounds. The selective rule was programmed to buy only target information after self-attributed errors. Its positive contrast demonstrates that an inherited rule can pass the primary contrast without learning anything. These fixtures do not evaluate feasibility gates.

This release supplies a generator, scoring functions and primary analysis. It contains no inference backend, model data or completed registration. The prospective model choice and thresholds are proposals. Freeze an execution manifest before data collection.

## Provenance

The research question originated in CAL's investigation of recursive self-knowledge. OpenAI Codex assisted with design, drafting, implementation and synthetic testing. The account of recent studies that prompted the question was excluded as an evidentiary source pending verification. No private correspondence or conversational transcript forms part of the dataset.

Suggested citation — Computational Accessibility Laboratory. *When is checking worth a cost?* CAL-EI v0.1, prospective protocol and offline pilot materials, 2026. Cite the exact repository commit and add the registry identifier only when issued.

Version 0.1 separates the supplied-history pilot from the future learning experiment. No new licensing terms are assigned by this release.
