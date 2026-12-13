# Predicting Next-Day Fatigue

MGSC 661 · Multivariate Statistics · Group 4
Alessandro Boccanfuso, Aleksander Kiudorf, Fidan Shiraliyeva, and Thierry Savaria

This project compares linear and nonlinear models for predicting a self-reported next-day fatigue score from sleep, bedtime technology use, and lifestyle measures. The shared evaluation design makes it possible to compare explanatory findings with predictive performance without changing the train-test split or cross-validation folds between models.

## Code and outputs

[`report_code.ipynb`](report_code.ipynb) reproduces the report's figures, tables, model comparisons, and saved outputs in order. The synthetic source CSV is intentionally not redistributed in this public repository.

The notebook uses Python with `numpy`, `pandas`, `statsmodels`, `scikit-learn`, `xgboost`, `matplotlib`, and `seaborn`.

## Method

- Modelled 8,500 synthetic observations using fifteen predictors and an 80/20 train-test split.
- Used the same shuffled five-fold cross-validation folds for every model.
- Compared full and parsimonious OLS, Ridge, Lasso, Elastic Net, random forest, XGBoost, and a neural network.
- Compared predictor blocks and used permutation importance to assess the contribution of individual variables.
- Used robust standard errors for OLS inference after detecting heteroskedasticity.

## Main result

The neural network achieved the lowest test RMSE at 0.5589, approximately 16% below full OLS at 0.6673; XGBoost was close behind. Models using only technology and lifestyle variables had validation RMSE between 1.17 and 1.21, while adding direct sleep measures reduced error substantially. Total sleep hours and morning alarm snoozes were the strongest predictive variables across the nonlinear models.

## Limitations

The data are synthetic and the target is self-reported. The project is a controlled model comparison and proof of concept, not a conclusion about real people or a health assessment tool.
