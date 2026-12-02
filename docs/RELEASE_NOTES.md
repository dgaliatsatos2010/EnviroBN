# EnviroBN v1.0.0rc1 — proposed prerelease notes

Research release candidate for the fixed four-state daily PM2.5 Bayesian transition estimator. Implements static and temporal conditional probability tables, optional source-informed pseudocount transfer, four-state probabilities and exceedance probability for the research threshold of 35 µg/m³.

## Verification

The numerical estimator is unchanged. Twenty local unit/property tests passed again on 2 December 2026; the previous release package also passed twenty tests from its installed wheel. GitHub-hosted CI across Python 3.10–3.13 is configured but its execution is not yet verified. Local test results are not a complete empirical audit.

## Scope and limitations

This code-only prerelease does not include third-party monitoring archives, prediction archives or the unpublished article. It is not a general Bayesian-network structure learner or an operational warning system. No claim of universal superiority or guaranteed transfer benefit is made. Software author: Dimitrios Galiatsatos. Software license: MIT. Version-specific DOI and final release publication remain pending; no PyPI upload has been made.
