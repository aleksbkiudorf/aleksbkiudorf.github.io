/*
  YOUR PORTFOLIO CONTENT
  ----------------------
  This is the only file you need to edit for your biography, project cards,
  project details, contact links, and future undergraduate projects.

  PUBLICATION CHECKLIST:
  - Update github, linkedin, and email with URLs you have verified.
  - Review graduate project descriptions and remove any you don't want public.
  - Add future undergraduate project titles/details as you approve them.
  - Add actual GitHub repository links when those repositories are public.
  - Never put confidential client data, private coursework, keys, or tokens here.
*/
window.PORTFOLIO = {
  name: "Aleksander Kiudorf",
  initials: "AK",
  field: "Management Analytics · Finance · Machine Learning",
  shortBio: "I'm a Master of Management in Analytics student at McGill University with a background in finance and data science from the University of Toronto. I enjoy connecting analytical methods with practical business problems.",
  personal: "My interests span machine learning, financial modelling, operations, and how technical work translates into better decisions. I value clear communication as much as sound methodology.",
  // Keep blank until these details are confirmed; blank links do not appear on the site.
  email: "",
  linkedin: "",
  github: "",
  projects: [
    {
      slug: "credit-risk-loan-pricing",
      level: "graduate",
      title: "Credit Risk & Loan Pricing",
      category: "Machine learning",
      course: "Graduate coursework",
      year: "2026",
      image: "assets/img/credit-risk.svg",
      imageAlt: "Abstract scatterplot and fitted regression relationship",
      summary: "An end-to-end regression workflow exploring how borrower and loan characteristics relate to interest rates.",
      technologies: ["Python", "scikit-learn", "Pandas", "Regression"],
      question: "How well can we predict a loan's interest rate from applicant and loan information?",
      overview: "Using a public credit-risk dataset, I built and assessed a regression workflow to predict loan interest rates. The project followed a full machine-learning process, from exploratory analysis and a train/test split to preprocessing pipelines, feature transformation, modelling, and evaluation.",
      methods: [
        "Explored borrower, loan, and credit-history variables to understand distributions, missingness, and relationships with the target.",
        "Used preprocessing pipelines for missing-value imputation and categorical encoding, reducing the risk of train/test leakage.",
        "Compared a baseline linear specification with selected feature transformations, including a polynomial test, using out-of-sample R² and MAE."
      ],
      takeaway: "The project reinforced the importance of careful feature preparation, transparent baselines, and measuring whether additional complexity meaningfully improves prediction.",
      note: "The linked notebook uses a public, synthetic credit-risk dataset and presents the results as an analytical benchmark rather than a lending recommendation.",
      repository: "https://github.com/aleksbkiudorf/aleksbkiudorf.github.io/tree/main/projects/graduate/predicting-interest-rates",
      notebook: "https://github.com/aleksbkiudorf/aleksbkiudorf.github.io/blob/main/projects/graduate/predicting-interest-rates/project_final.ipynb",
      featured: true
    },
    {
      slug: "causal-credit-risk",
      level: "graduate",
      title: "Causal Credit Risk Analysis",
      category: "Causal inference",
      course: "Graduate coursework",
      year: "2026",
      summary: "Estimating how a previous default is associated with loan interest rates while making the limits of causal interpretation explicit.",
      technologies: ["Python", "DoWhy", "CausalML", "XGBoost"],
      question: "What is the estimated effect of a previous default on the interest rate assigned to a new loan?",
      overview: "Using the same public, synthetic credit-risk dataset as the loan-pricing project, I compared several estimators to measure the interest-rate difference associated with a previous default. The methods produced estimates of approximately four percentage points, but the observational design means the result depends on assumptions about overlap, the adjustment set, and unobserved confounding.",
      methods: [
        "Defined previous-default status as the treatment and loan interest rate as the outcome, then documented the assumptions needed for a causal interpretation.",
        "Compared a DoWhy backdoor estimate with linear and gradient-boosted treatment-effect models using a consistent training sample and preprocessing workflow.",
        "Examined heterogeneous treatment-effect estimates by borrower profile and used a random-common-cause refutation as a limited robustness check."
      ],
      takeaway: "Agreement across estimators strengthened the evidence for a positive association, but it did not remove the possibility of unobserved confounding. The analysis was most useful for showing how clearly causal assumptions and limitations need to be stated.",
      note: "The notebook uses a public, synthetic dataset. Its estimates are an observational analysis, not evidence of a fair or required loan-pricing premium.",
      repository: "https://github.com/aleksbkiudorf/aleksbkiudorf.github.io/tree/main/projects/graduate/causal-credit-risk",
      notebook: "https://github.com/aleksbkiudorf/aleksbkiudorf.github.io/blob/main/projects/graduate/causal-credit-risk/causal_inference_v1.ipynb",
      featured: true
    },
    {
      slug: "movie-revenue-regression",
      level: "graduate",
      title: "Movie Revenue Regression & Diagnostics",
      category: "Statistical modelling",
      course: "Graduate coursework",
      year: "2026",
      image: "assets/img/movie-regression.svg",
      imageAlt: "Abstract residual diagnostic scatterplot",
      summary: "Exploring opening-weekend revenue drivers through regression, model specification, and diagnostic testing.",
      technologies: ["Python", "statsmodels", "OLS", "Diagnostics"],
      question: "Which film characteristics help explain opening-weekend box-office performance?",
      overview: "This project used multiple linear regression to examine the relationship between opening-weekend revenue, production budget, number of opening theatres, and runtime. I then assessed model specification, interpreted coefficients, and tested key regression assumptions.",
      methods: [
        "Estimated a baseline ordinary least squares model and a reduced specification after reviewing coefficient significance.",
        "Examined fitted-versus-residual plots, leverage, and the interpretation of model fit.",
        "Used the Durbin–Watson statistic and White’s test to investigate residual autocorrelation and heteroskedasticity."
      ],
      takeaway: "Diagnostic tests matter alongside predictive fit. In this analysis, the Durbin–Watson statistic was approximately 1.99, while White’s test indicated heteroskedasticity.",
      note: "The summary reflects a course analysis. Confirm the material and dataset can be publicly redistributed before linking any files.",
      repository: "",
      featured: true
    },
    {
      slug: "country-risk-clustering",
      level: "undergraduate",
      title: "Country Risk Clustering",
      category: "Unsupervised learning",
      course: "Undergraduate coursework",
      year: "2026",
      summary: "Grouping countries into interpretable risk profiles using institutional, peace, legal, and economic indicators.",
      technologies: ["Python", "scikit-learn", "K-Means", "Hierarchical clustering"],
      question: "Can countries be grouped into meaningful risk profiles using a small set of institutional and economic indicators?",
      overview: "I standardized corruption, peace, legal-protection, and GDP-growth measures for 122 countries, then compared K-Means with hierarchical clustering. A two-cluster solution produced the strongest statistical separation, while three clusters preserved a useful middle profile for interpreting institutional risk.",
      methods: [
        "Explored feature ranges and correlations before standardizing all four indicators for clustering.",
        "Compared elbow and silhouette diagnostics, then interpreted a three-cluster K-Means solution through its standardized centres and country assignments.",
        "Used Ward's hierarchical linkage and a dendrogram cut as a robustness check, matching 101 of 122 assignments across the two methods."
      ],
      takeaway: "The choice of cluster count is partly analytical and partly practical. Two groups provided the cleanest separation, while three produced a more informative middle profile; neither should replace deeper country-level due diligence.",
      note: "The source dataset is not included with the notebook. The resulting profiles are descriptive screening tools, not investment recommendations.",
      repository: "https://github.com/aleksbkiudorf/aleksbkiudorf.github.io/tree/main/projects/undergraduate/country-risk-clustering",
      notebook: "https://github.com/aleksbkiudorf/aleksbkiudorf.github.io/blob/main/projects/undergraduate/country-risk-clustering/Portfolio_Report_2.ipynb",
      featured: true
    },
    {
      slug: "stock-return-predictability",
      level: "undergraduate",
      title: "Stock Return Predictability",
      category: "Financial modelling",
      course: "Undergraduate coursework",
      year: "2026",
      summary: "Testing whether public financial predictors improve monthly excess-return forecasts in real time and in economic value.",
      technologies: ["Python", "statsmodels", "scikit-learn", "Regularization"],
      question: "Can publicly available financial predictors improve forecasts of monthly excess stock returns?",
      overview: "I compared individual and multivariate predictive regressions with Ridge, Lasso, and Elastic Net using an expanding-window design. Most apparent in-sample relationships weakened out of sample, and the regularized models mainly helped by limiting the damage from unstable signals.",
      methods: [
        "Constructed lagged valuation, yield, return, inflation, and issuance predictors and evaluated individual OLS models in and out of sample.",
        "Measured both forecast accuracy and investor utility through out-of-sample R² and the change in certainty-equivalent value.",
        "Applied time-series cross-validation to Ridge, Lasso, and Elastic Net and compared them with multivariate OLS and a historical-mean benchmark."
      ],
      takeaway: "A carefully chosen single predictor or a conservative regularized model performed better than unrestricted multivariate OLS, but the improvements remained modest. The broader lesson was how difficult it is to turn public predictors into stable forecasting gains.",
      note: "The source spreadsheet is not included with the notebook. Results depend on the sample, timing assumptions, portfolio constraints, and exclusion of transaction costs.",
      repository: "https://github.com/aleksbkiudorf/aleksbkiudorf.github.io/tree/main/projects/undergraduate/stock-return-predictability",
      notebook: "https://github.com/aleksbkiudorf/aleksbkiudorf.github.io/blob/main/projects/undergraduate/stock-return-predictability/Portfolio_Report_3.ipynb",
      featured: true
    },
    {
      slug: "capm-portfolio-optimization",
      level: "undergraduate",
      title: "CAPM & Portfolio Optimization",
      category: "Portfolio analytics",
      course: "Undergraduate coursework",
      year: "2026",
      summary: "Connecting CAPM and the Security Market Line with mean-variance portfolios under practical investment constraints.",
      technologies: ["Python", "Pandas", "CVXPY", "CAPM"],
      question: "How do market risk, realized returns, and portfolio constraints shape equity portfolio construction?",
      overview: "I analyzed ten years of equity and market data, estimated CAPM relationships, and compared realized returns with the Security Market Line. I then used mean-variance optimization to examine how short-selling and long-only constraints change the efficient set of portfolios.",
      methods: [
        "Calculated annualized returns, volatility, correlations, and covariance estimates for a balanced sample of equities.",
        "Estimated monthly CAPM alpha, beta, and R² values, then used the Security Market Line to interpret stocks above and below the model benchmark.",
        "Used CVXPY to compare minimum-variance and risk-adjusted portfolios under unconstrained and long-only specifications."
      ],
      takeaway: "CAPM captures one dimension of risk, while portfolio optimization makes the trade-offs across many assets explicit. The results also showed how strongly optimized weights depend on the historical sample, the investment universe, and the constraints imposed.",
      note: "The source price files are not included with the notebook. The analysis is historical and educational, not investment advice.",
      repository: "https://github.com/aleksbkiudorf/aleksbkiudorf.github.io/tree/main/projects/undergraduate/capm-portfolio-optimization",
      notebook: "https://github.com/aleksbkiudorf/aleksbkiudorf.github.io/blob/main/projects/undergraduate/capm-portfolio-optimization/Portfolio_Report_4.ipynb",
      featured: true
    }
  ]
};
