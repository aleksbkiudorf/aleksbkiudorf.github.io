# Credit Risk and Loan Pricing

This project builds an end-to-end regression workflow for predicting loan interest rates from borrower, loan, and credit-history information. The emphasis is on careful preprocessing, out-of-sample comparison, and determining whether added model complexity produces a meaningful improvement.

## Code and outputs

[`project_final.ipynb`](project_final.ipynb) contains the complete code, figures, evaluation tables, interpretation, and saved outputs. The public source dataset is intentionally not redistributed in this repository.

## Method

- Explored borrower and loan characteristics, missingness, distributions, and relationships with the target.
- Used explicit train-test separation and preprocessing pipelines for imputation and categorical encoding.
- Compared linear, regularized, and tree-based regression approaches using held-out error and cross-validation.
- Tested the sensitivity of performance to the inclusion of loan grade, which may encode information closely related to pricing.

## Main result

The strongest transparent linear specification achieved a test RMSE of approximately 1.01 percentage points when loan grade was included. Removing grade raised the error to approximately 2.74 percentage points, making the availability and interpretation of that variable central to any practical use. More flexible models offered limited improvement and introduced a greater risk of overfitting.

## Limitations

The dataset is synthetic and the definition and timing of loan grade require clarification before the variable could be used in a real decision pipeline. The analysis is an educational benchmark, not a lending recommendation.
