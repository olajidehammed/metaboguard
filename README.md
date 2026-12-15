# MetaboGuard: Measurement Robustness and Screening Research

**Version 0.1.0-rc1 — research software release candidate.**

MetaboGuard is a standalone offline research workspace for comparing frozen, survey-weighted statistical screening models under missing and inaccurate anthropometric measurements. Download and open `index.html` in a modern browser. Use fictional scenarios only. No installation, server, or API key is required.

## Evidence and limitations

- Development: NHANES 2017–March 2020, 3,080 eligible adults, 166 events; temporal validation: NHANES August 2021–August 2023, 2,477 adults, 109 events. Complete-core validation: 2,390 adults, 103 events.
- Outcome: a single fasting glucose measurement ≥126 mg/dL among eligible adults without previously reported diabetes (borderline responses retained), not a diagnosis or future disease prediction. Four shared logistic models use age, recorded sex, BMI, and/or waist circumference. Age is top-coded at 80.
- Full model validation AUROC 0.79790 (approximate 95% CI 0.75934–0.84174). Severe simulated scenario: 50% of records randomly masked, independent Gaussian weight/height/waist errors with SD 5 kg/3 cm/6 cm, 20% weighted testing capacity.
- Primary paired event-capture contrast (fallback minus mean imputation) +1.61 percentage points (−0.54 to +4.60), inconclusive; secondary contrast against complete-input-only +12.18 pp (4.89 to 20.69). Natural missingness numerically favored mean imputation over unrestricted fallback in validation.
- The 500 approximate stratified PSU bootstrap replicates are conditional on the fitted models and fixed simulated draws. Limited strata and event counts, hypothetical errors and random missingness, cohort-level fractional weighted budget ranking, and post hoc reference benchmarking limit interpretation. No clinical thresholds or recommendations are provided. No full published multivariable screening score comparison was completed.

## Run and verify

Open `index.html` locally. Run `node test_engine.cjs` to verify 30 synthetic routes and 120 policy estimates. The original tested application, model JSON, evidence JSON and synthetic test fixtures are included without numerical changes.

The original notebook and original serialized model/protocol bytes were lost; this release is a reconstruction, not an exact restoration. Both cohort hashes matched historical values, and 440 selected numerical comparisons passed recorded tolerances during reconstruction. Milestones 05–07 are historical aggregate logs, not independently rerun. The historical protocol hash is not a prospective registration.

## Sources and status

Source: CDC/NCHS National Health and Nutrition Examination Survey (NHANES), 2017–March 2020 and August 2021–August 2023, https://wwwn.cdc.gov/nchs/nhanes/Default.aspx. CDC does not endorse this software.

No raw participant-level datasets or participant-level predictions are included. Uganda STEPS access and geographic validation remain pending; no Uganda data or results are included. Research and educational demonstration only; not validated for clinical use.

The public repository includes the verified application, full recovery script, detailed aggregate reproducibility tables, source attribution and audit ledger. No DOI has been registered for MetaboGuard.

## Reproduce the analysis

Copy `reproducibility/` to a separate working directory. Install dependencies from `requirements.txt` and run `python recover.py` in that copy with internet access to public CDC downloads. Do not overwrite the archival copy or bypass failed checks. Dependencies are not fully pinned. Never use restricted Uganda data in this pipeline.

Run `python verify_release.py` at the repository root to check the 36 immutable research-file checksums, model/protocol links and 440 comparison ledger entries. The manifest intentionally excludes mutable repository metadata, the license and the manifest itself. `browser_test.py` is the offline browser test harness; see `browser_verification.txt` for the historical recorded checks. Automated direct local-file navigation was blocked, so automated tests used injected HTML. The owner reported the application works on their device; offline conditions were not separately documented.

See LICENSE for software licensing. Underlying data terms remain separate.

###Cite this software

Olajide, H. A. (2026). MetaboGuard: Measurement Robustness and Screening Research (Version 0.1.0-rc1) [Computer software]. Zenodo. [https://doi.org/10.5281/zenodo.25228440](https://doi.org/10.5281/zenodo.25228440).
