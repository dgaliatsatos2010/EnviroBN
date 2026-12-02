# Model card

**Purpose.** Estimation of the probability of four next-day PM2.5 concentration states using daily current and preceding values, with an optional fixed source prior. Not a general DBN learner or an alert system.

**Inputs.** Arrays of matched station days. Training current, lag, future; prediction current, lag. The caller must verify that the lag and future are exactly one calendar day away and that current observations are available at prediction time.

**Encoding.** Current edges 5, 10, 15, 25, 35, 50, 75, 100, 150; trend edges -0.5, -0.15, 0.15, 0.5 on log((current+1)/(lag+1)); outcome edges 15, 35, 55. All digitization uses right-inclusive boundaries. 10 current bins × 5 trend bins × 4 states. Static counts are summed across trend and smoothed with 0.5 in each outcome state; dynamic counts add eight times the static conditional probabilities and 0.5 per outcome state. Optional source contributes 20 times the corresponding source dynamic CPT. Normalize each outcome vector.

**Limitations.** No meteorological inputs, seasonal predictors, uncertainty intervals from a full hierarchical posterior, causal inference or arbitrary DAG structure learning. Performance depends on monitoring coverage and regional distribution. EEA data are value-added, potentially gap filled. Complete-triplet selection can be informative. Regional source-only transfer can be severely miscalibrated. Logistic regression remained competitive or better in the three-region study. Independent EPA verification was PM-only. This package preserves the original estimator and is not a new experiment or a guarantee of future performance.
