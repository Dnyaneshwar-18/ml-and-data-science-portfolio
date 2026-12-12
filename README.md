# Machine Learning & Data Science Portfolio

A curated collection of end-to-end machine learning pipelines, statistical hypothesis tests, exploratory data analyses, and Python applications. All metrics, test statistics, and findings below are directly verified from the notebooks in this repository.

## Repository Structure

```text
ml-and-data-science-portfolio/
├── machine-learning/
│   ├── heart-disease-classification/
│   │   ├── heart_disease_classification.ipynb
│   │   └── heart.csv
│   └── medical-insurance-cost-prediction/
│       ├── insurance_cost_prediction.ipynb
│       └── insurance.csv
├── eda-and-statistics/
│   ├── ipl-2022-eda/
│   │   ├── ipl_2022_eda.ipynb
│   │   └── IPL.csv
│   ├── countries-global-eda/
│   │   ├── countries_eda.ipynb
│   │   └── Countries.csv
│   ├── anime-feature-extraction/
│   │   ├── anime_feature_extraction.ipynb
│   │   └── anime.csv
│   └── hypothesis-testing-titanic/
│       ├── titanic_anova.ipynb
│       └── titanic_chi_square.ipynb
└── python-apps/
    └── dvs-bank-streamlit/
        ├── app.py
        ├── hello.py
        └── requirements.txt
```

---

## 1. Machine Learning Projects (`machine-learning/`)

### Heart Disease Classification (`heart-disease-classification/`)
- **Dataset:** `heart.csv` — **918 patient records** across **12 clinical and demographic features** (`Age`, `Sex`, `ChestPainType`, `RestingBP`, `Cholesterol`, `FastingBS`, `RestingECG`, `MaxHR`, `ExerciseAngina`, `Oldpeak`, `ST_Slope`, `HeartDisease`), with 0 missing values and 0 duplicates.
- **Methodology:**
  - Replaced clinically invalid `0` entries in `Cholesterol` and `RestingBP` with the non-zero column means.
  - One-hot encoded categorical predictors (`drop_first=True`, producing 15 features), applied a stratified **80/20 train-test split** (`random_state=42`), and standardized features using `StandardScaler`.
  - Benchmarked 5 classification algorithms on the held-out test set.
- **Verified Benchmark Results:**

| Model | Accuracy | F1 Score |
| --- | --- | --- |
| K-Nearest Neighbors (KNN) | 88.59% | 0.8986 |
| Logistic Regression | 87.50% | 0.8878 |
| Naive Bayes (`GaussianNB`) | 86.96% | 0.8788 |
| SVM (RBF Kernel) | 86.41% | 0.8804 |
| Decision Tree | 74.46% | 0.7513 |

> A standalone Streamlit deployment of the Logistic Regression pipeline (`logistic_heart.pkl`) is maintained in the [`deploy`](https://github.com/Dnyaneshwar-18/deploy) repository.

---

### Medical Insurance Cost Prediction (`medical-insurance-cost-prediction/`)
- **Dataset:** `insurance.csv` — **1,338 records** × **7 columns** (`age`, `sex`, `bmi`, `children`, `smoker`, `region`, `charges`), deduplicated to **1,337 records**.
- **Methodology:**
  - Exploratory distribution, outlier, and correlation analysis across numerical and categorical features.
  - Engineered BMI clinical categories (`Underweight`, `Normal`, `Overweight`, `Obese`), encoded categorical variables, and scaled `age`, `bmi`, and `children` with `StandardScaler`.
  - Conducted dual statistical feature selection: **Pearson correlation** against `charges` and **Chi-Square (`chi2_contingency`)** tests against quartile-binned `charges` (`α = 0.05`).
- **Verified Key Findings & Regression Results:**
  - **Strongest Linear Predictors (Pearson r):** `is_smoker` (`0.7872`), `age` (`0.2983`), `bmi_category_Obese` (`0.2003`), `bmi` (`0.1962`).
  - **Chi-Square Feature Selection (`α = 0.05`):** Retained `is_smoker` (`χ² = 848.22`, `p < 0.001`), `region_southeast` (`χ² = 16.00`, `p = 0.0011`), `is_female` (`χ² = 10.26`, `p = 0.0165`), and `bmi_category_Obese` (`χ² = 8.52`, `p = 0.0365`).
  - **Linear Regression (80/20 split, `random_state=42`):** **R² = 0.8041**, **Adjusted R² = 0.7988**.

---

## 2. EDA & Statistical Analysis (`eda-and-statistics/`)

### IPL 2022 Season Analytics (`ipl-2022-eda/`)
- **Dataset:** `IPL.csv` — **74 matches** × **20 columns** covering venues, toss decisions, innings scores, margins, and top batting/bowling performances.
- **Verified Insights:**
  - **Most Wins:** Gujarat (`12`), Rajasthan (`10`), Banglore (`9`), Lucknow (`9`).
  - **Toss Impact:** Toss winners won **48.65%** of matches.
  - **Top Cumulative Match Top-Scorers:** Jos Buttler (`651` runs across 7 top-scorer awards), Quinton de Kock (`377` runs, including the season-high individual score of `140`), and KL Rahul (`351` runs).
  - **Notable 5-Wicket Hauls:** Jasprit Bumrah (`5--10`), Wanindu Hasaranga (`5--18`), Umran Malik (`5--25`), and Yuzvendra Chahal (`5--40`).
  - **Top Venues:** Wankhede Stadium, Mumbai (`21` matches), Dr DY Patil Sports Academy, Mumbai (`20` matches), Brabourne Stadium, Mumbai (`16` matches).

### Global Socio-Economic Country Analysis (`countries-global-eda/`)
- **Dataset:** `Countries.csv` — **194 countries** × **64 attributes** spanning population, land use, energy mix, emissions, governance, and macroeconomics.
- **Verified Insights:** Multi-criteria Pandas querying identifying population extremes (`India` highest; `Tuvalu` lowest at `11,312`), top democracy scores (`Norway`, `Iceland`, `Sweden`, `New Zealand`, `Denmark`), `22` distinct regions (`10` in Eastern Europe), and `125` nations with `"Republic"` in their official long name.

### Anime Ranking Feature Extraction (`anime-feature-extraction/`)
- **Dataset:** `anime.csv` (`Rank`, `Title`, `Score`).
- **Methodology:** Custom string-parsing functions to extract structured `Episodes` (integer), broadcast `Time Stamp`, and total broadcast duration in `Months` using `dateutil.relativedelta` (e.g., *Fullmetal Alchemist: Brotherhood* at Score `9.10` / `64` episodes / `16` months; *Ginga Eiyuu Densetsu* longest run at `111` months; *Gintama* highest episode count in the dataset at `201`).

### Statistical Hypothesis Testing on Titanic (`hypothesis-testing-titanic/`)
- **One-Way ANOVA (`titanic_anova.ipynb`):** Tested passenger `age` differences across ticket classes (`pclass` 1, 2, 3) using `scipy.stats.f_oneway` — **`F = 57.44`**, **`p = 7.49e-24`** (`p < 0.05`, rejecting the null hypothesis).
- **Chi-Square Test of Independence (`titanic_chi_square.ipynb`):** Tested association between `sex` and `survived` using `scipy.stats.chi2_contingency` — **`χ² = 260.72`**, **`p = 1.20e-58`** (`p < 0.05`, rejecting the null hypothesis).

---

## 3. Python Applications (`python-apps/`)

### DVS Bank — Streamlit Banking Management App (`dvs-bank-streamlit/`)
- Object-oriented banking system (`hello.py`) paired with a 6-module Streamlit web interface (`app.py`): **Create Account**, **Deposit Money**, **Withdraw Money**, **Account Details**, **Update Details**, and **Delete Account**.
- Implements JSON file persistence (`bank_data.json`, auto-initialized locally), minimum age (`18+`) and 4-digit PIN validation, deposit limits (`<= 100,000`), and balance checks.

```bash
cd python-apps/dvs-bank-streamlit
pip install -r requirements.txt
streamlit run app.py
```
