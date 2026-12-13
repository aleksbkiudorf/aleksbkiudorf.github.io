# Aleksander Kiudorf — Analytics Portfolio

My public portfolio for selected work in machine learning, finance, and applied analytics.

**Live site:** [aleksbkiudorf.github.io](https://aleksbkiudorf.github.io/)

## Published projects

### Graduate work

- **Salmon Scout: BC Salmon Classifier** — transfer learning with ResNet-50, controlled model comparison, external-image testing, and a Streamlit interface. The code, saved analytical outputs, and demo live in the separate [salmon classifier repository](https://github.com/aleksbkiudorf/salmon_classifier); image data, labels, and source records are not redistributed.
- **Predicting Next-Day Fatigue** — comparison of linear models, regularization, random forest, XGBoost, and a neural network using a consistent validation design.
- **Credit Risk and Loan Pricing** — regression workflow for predicting loan interest rates and testing sensitivity to feature availability.
- **Previous Default and Interest Rates** — observational causal analysis using DoWhy and treatment-effect models.

### Undergraduate work

- **Country Risk Clustering** — K-Means and hierarchical clustering across institutional and economic indicators.
- **Stock Return Predictability** — expanding-window forecasts with individual predictors and regularized models.
- **CAPM and Portfolio Optimization** — asset-pricing analysis and mean-variance optimization under alternative constraints.

## Repository structure

- `index.html` is the main portfolio page.
- `project.html?slug=...` renders the detailed project summaries in `assets/js/content.js`.
- `graduate.html` and `undergraduate.html` provide complete project listings.
- `projects/` contains the public report notebooks and a README for each project.

## Publication policy

The portfolio publishes code, narrative analysis, and saved notebook outputs. Source datasets, training images, fitted model files, and other large or restricted assets are not included. This keeps the work inspectable without redistributing data that is unnecessary for reviewing the analysis.

## Local preview

The site is static and has no build step. From the repository root, run:

```sh
python3 -m http.server 8000
```

Then open `http://localhost:8000/`.
