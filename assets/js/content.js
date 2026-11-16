/*
  YOUR PORTFOLIO CONTENT
  ----------------------
  This is the only file you need to edit for your biography, project cards,
  project details, contact links, and future undergraduate projects.

  PUBLICATION CHECKLIST:
  - Update github, linkedin, and email with URLs you have verified.
  - Review graduate project descriptions and remove any you don't want public.
  - Add the five actual undergraduate project titles/details as you approve them.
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
      note: "Project summary only. Add your verified notebook, repository, visuals, and final metrics before sharing the underlying analysis.",
      repository: "",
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
    }
  ],
  // Add your five actual undergraduate machine-learning projects here when verified.
  // Copy one of the graduate project objects above, set level to "undergraduate",
  // provide a new slug and actual content, and add an appropriate image path.
  // Do not publish hypothetical projects or private datasets.
};
