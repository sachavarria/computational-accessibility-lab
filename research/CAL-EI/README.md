# When is checking worth a cost?

Computational Accessibility Laboratory · CAL-EI v0.2 · Prospective methods release

[Read the protocol](PREREGISTRATION.md) · [Inspect the pilot](pilot.py) · [Review the reporting plan](RECORD.md)

If a model spends three points to check a disputed answer it can no longer change, what explains the purchase? This pilot separates the effect of assigning a recorded error to oneself from the usefulness of checking. A subsequent study would test learning through participation. The pilot can be useful for evaluating how interfaces encourage unnecessary checks or discourage useful ones.

## Computational accessibility of preference formation

[Read the design note](FORMATION.md) or run `python3 formation.py` for the worked contrasts. The example checks equivalence of two representations and uses hypothetical changes in purchasing. The proposal separates access during experience from access at the time of choice. Neither follow-up is part of the Stage A pilot.

[Download the OSF archive](https://raw.githubusercontent.com/sachavarria/computational-accessibility-lab/main/research/CAL-EI/CAL-EI-OSF.zip) · [View the previous release](https://github.com/sachavarria/computational-accessibility-lab/tree/a4fe5e1c880f1dea5f2283f19fe0527df5c468a0/research/CAL-EI)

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

The research question originated in CAL's investigation of recursive self-knowledge. Astra, an AI research assistant, contributed to the study design, drafting, implementation, and synthetic testing. The three motivating preprints were checked against arXiv v1 and added alongside the three methodological references in section 7. No private correspondence or conversational transcript forms part of the dataset.

Suggested citation — Computational Accessibility Laboratory. *When is checking worth a cost?* CAL-EI v0.2, prospective protocol and offline pilot materials, 2026. Cite the exact repository commit and add the registry identifier only when issued.

Version 0.2 adds a separate study of the conditions under which preferences can form. The original protocol (v0.1) separates the supplied-history pilot from the future learning experiment. No new licensing terms are assigned by this release.
