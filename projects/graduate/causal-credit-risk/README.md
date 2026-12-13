# Previous Default and Loan Interest Rates

This project examines whether a previous default changes the interest rate assigned to a new loan. The central goal is not only to estimate the difference, but also to state the assumptions required for a causal interpretation and show where the analysis remains uncertain.

## Code and outputs

[`causal_inference_v1.ipynb`](causal_inference_v1.ipynb) contains the complete code, diagnostics, treatment-effect estimates, interpretation, and saved outputs. The public synthetic dataset is intentionally not redistributed in this repository.

## Method

- Defined previous-default status as the treatment and loan interest rate as the outcome.
- Documented the adjustment set and the overlap and no-unobserved-confounding assumptions.
- Compared a DoWhy backdoor estimate with linear and gradient-boosted treatment-effect models.
- Examined heterogeneous effects across borrower profiles and ran a random-common-cause refutation as a limited robustness check.

## Main result

The estimators were closely aligned: the DoWhy estimate was 4.0640 percentage points, while the linear and XGBoost treatment-effect estimates were approximately 4.13 percentage points. That agreement supports a stable positive association within the modelling setup, but it cannot rule out bias from omitted variables.

## Limitations

The analysis is observational and uses synthetic data. Agreement across estimators does not validate the causal assumptions, and the result is not evidence that a particular pricing premium is fair or required.
