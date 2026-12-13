# CAPM and Portfolio Optimization

Aleksander Kiudorf
University of Toronto · RSM338 · Winter 2026

This project connects single-asset CAPM analysis with portfolio construction. I estimate market risk and compare realized returns with the Security Market Line, then use mean-variance optimization to show how short-selling and long-only constraints change the available portfolios.

## Code and outputs

[`Portfolio_Report_4.ipynb`](Portfolio_Report_4.ipynb) contains the complete code, figures, tables, interpretation, and saved outputs. The source price files are intentionally not included in this public repository.

The notebook uses Python with `pandas`, `numpy`, `matplotlib`, `seaborn`, `statsmodels`, and `cvxpy`.

## Method

- Calculated annualized return, volatility, correlation, and covariance estimates for a balanced sample of 472 equities.
- Estimated monthly CAPM alpha, beta, and R² values.
- Used the Security Market Line to interpret stocks above and below the model benchmark.
- Compared sampled portfolios with unconstrained and long-only minimum-variance solutions.

## Main result

The exercise showed that CAPM captures only one dimension of risk and that portfolio constraints materially change the efficient set. In this sample, the lowest-volatility randomly sampled long-only portfolio had annualized volatility of 0.1219, compared with 0.0814 for the unconstrained global minimum-variance solution.

## Limitations

The balanced panel introduces survivorship bias. Optimized weights are sensitive to historical return and covariance estimates, the investment universe, solver assumptions, and the permission to short. Results are historical and educational, not investment advice.

## AI Assistance Acknowledgement

ChatGPT assisted with code refinement and locating Reuters coverage for background on the firms discussed. The financial analysis and interpretation were written by the author.
