# Stock Return Predictability

Aleksander Kiudorf
University of Toronto · RSM338 · Winter 2026

This project tests whether publicly available financial predictors can improve monthly excess-return forecasts. I compare individual and multivariate predictive regressions with Ridge, Lasso, and Elastic Net using an expanding-window design that keeps the evaluation close to a real forecasting setting.

## Code and outputs

[`Portfolio_Report_3.ipynb`](Portfolio_Report_3.ipynb) contains the complete code, figures, tables, interpretation, and saved outputs. The source spreadsheet is intentionally not included in this public repository.

The notebook uses Python with `pandas`, `numpy`, `matplotlib`, `seaborn`, `statsmodels`, and `scikit-learn`.

## Method

- Constructed lagged valuation, yield, return, inflation, and issuance predictors.
- Evaluated individual OLS forecasts both in and out of sample.
- Compared forecasts using out-of-sample R² and changes in certainty-equivalent value.
- Tuned Ridge, Lasso, and Elastic Net with time-series cross-validation and compared them with multivariate OLS and the historical-mean benchmark.

## Main result

Most apparent in-sample relationships weakened out of sample. Inflation and the Treasury-bill rate were the only individual predictors with positive out-of-sample R², while Lasso and Elastic Net produced small positive forecast gains and positive changes in certainty-equivalent value. Unrestricted multivariate OLS was less stable.

## Limitations

The results depend on the sample period and data-timing assumptions. Transaction costs are not included, and small statistical improvements do not necessarily translate into a durable investment strategy.

## AI Assistance Acknowledgement

ChatGPT assisted with writing and debugging portions of the code, including forecasting and comparison steps, and with Markdown/table formatting and spelling or clarity edits. The analysis and interpretation were written by the author.
