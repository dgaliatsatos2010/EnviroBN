# EnviroBN Transition

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24758115.svg)](https://doi.org/10.5281/zenodo.24758115)

Research release candidate `1.0.0rc1` — [published GitHub release](https://github.com/dgaliatsatos2010/EnviroBN/releases/tag/v1.0.0rc1). Companion software for *Temporal Bayesian Transition Modelling of PM2.5 Exceedances: Transportability and Negative Transfer across Three Monitoring Archives* (manuscript in preparation).

EnviroBN is a NumPy-only fixed-structure, four-state conditional transition estimator. It is not a general Bayesian-network structure learner, causal model, operational air-quality warning service, or health-risk calculator. It provides positive conditional probabilities and optional source-informed pseudocount borrowing. Neither general predictive superiority nor benefits of transfer in every environment are established.

## Install locally

Python >= 3.10; NumPy >= 1.24. Python 3.13.5 was tested locally. Other supported versions are proposed for CI, not verified here.

```sh
python -m pip install .
python -m unittest discover -s tests -v
python examples/quickstart.py
```

```python
from envirobn import TransitionModel
source = TransitionModel().fit([8,24,45,80], [7,30,30,60], [10,30,50,90])
local = TransitionModel().fit([12,25,40], [10,30,37], [14,22,44], source=source)
p = local.predict_proba([20,40], [12,32])
risk = local.predict_exceedance([20,40], [12,32])
```

Rows must represent aligned, finite, nonnegative daily PM2.5 triplets for the same station on consecutive calendar days. Values are in µg/m³. The caller must enforce station, date, time zone and data availability alignment; the array interface cannot verify dates. Training uses the next day's observed concentration (`future`). Prediction uses only current and lag concentrations. Four output columns correspond to `[0,15]`, `(15,35]`, `(35,55]`, `(55,∞)`. `predict_exceedance` sums the last two columns, P(next day >35). These are study thresholds, not a medical or regulatory classification.

Set `temporal=False` for the static comparator. `source` must be a fitted `TransitionModel`; the supplied source temporal CPT provides a fixed weight of 20 pseudocounts per target cell. This is empirical borrowing, not a fully hierarchical posterior uncertainty model. Exact edges and smoothing constants are recorded in `docs/MODEL_CARD.md`. The example above is synthetic and for API demonstration only.

## Evidence and datasets

The full research archive is separate from this code-only repository and has not been publicly archived. Beijing and European analyses are exploratory. EPA 2025 is an independently timed evaluation of the frozen PM-only estimator. The earlier multivariate DAG prototypes are not part of this package.

- Beijing: Chen, S. (2017), UCI, https://doi.org/10.24432/C5RK5G (CC BY 4.0).
- Europe: EEA-derived archive, https://doi.org/10.5281/zenodo.14513586 (daily Parquet MD5 `2a63b2dd9b0a795692cc7e5ac6d2b706`). Upstream PM2.5 gap filling limits interpretation; independent standard-reader replay remains pending.
- USA: EPA AirData, https://aqs.epa.gov/aqsweb/airdata/download_files.html (daily parameter 88101, 2024 and 2025).

Raw or derived monitoring data, manuscript files and prediction archives are deliberately not included in this repository. Before public redistribution verify each source's applicable terms and credit. The separate evidence package contains the retained inputs, archived predictions and replay scripts.

## Citation and licensing

The software author is Dimitrios Galiatsatos. Source code is distributed under the MIT license (see [LICENSE](LICENSE)). Cite using [CITATION.cff](CITATION.cff). Zenodo displays the repository DOI [10.5281/zenodo.24758115](https://doi.org/10.5281/zenodo.24758115). For reproducibility, use the tagged release `v1.0.0rc1`; the exact version-specific Zenodo DOI has not yet been independently verified. PyPI upload is pending. The MIT license covers the software, not third-party monitoring data or the unpublished manuscript. See `docs/PUBLICATION_CHECKLIST.md` before formal release.
