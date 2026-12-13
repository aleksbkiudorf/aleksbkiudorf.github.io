# Country Risk Clustering

Aleksander Kiudorf
University of Toronto · RSM338 · Winter 2026

This project asks whether a small set of institutional and economic indicators can separate countries into useful risk profiles. I use corruption, peace, legal-protection, and GDP-growth measures for 122 countries, then compare K-Means with hierarchical clustering.

## Code and outputs

[`Portfolio_Report_2.ipynb`](Portfolio_Report_2.ipynb) contains the analysis, interpretation, figures, and saved outputs. The source dataset is intentionally not included in this public repository.

The notebook uses Python with `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`, and `scipy`.

## Method

- Examined feature distributions and correlations before standardizing all four measures.
- Compared elbow and silhouette diagnostics for alternative K-Means solutions.
- Interpreted a three-cluster solution using standardized centres and country assignments.
- Used Ward's hierarchical linkage as a robustness check.

## Main result

A two-cluster solution produced the cleanest statistical separation, while three clusters provided a more useful middle profile for interpretation. The Ward solution matched 101 of 122 K-Means assignments, suggesting that the broad structure was reasonably stable across methods.

## Limitations

The clusters are descriptive rather than causal. Results depend on the selected indicators, their measurement quality, the scaling choice, and the number of groups imposed. The profiles are best used as a screening tool, not as a replacement for country-level due diligence.

## AI Assistance Acknowledgement

ChatGPT assisted with improving plot labels and presentation, Markdown and table formatting, code and display troubleshooting, and understanding and implementing the dendrogram cluster-comparison step. It was also used for spelling checks. The interpretation of the results was written by the author.
