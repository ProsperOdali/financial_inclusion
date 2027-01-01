# Financial Inclusion in Africa — An Exploratory Machine Learning Project

## Project Overview

This repository documents my ongoing exploration of the **[Financial Inclusion in Africa](https://zindi.world/competitions/financial-inclusion-in-africa)** knowledge competition hosted on Zindi.

The competition provides a binary classification problem: predict whether an individual is likely to have or use a bank account, based on demographic, socioeconomic, and household characteristics.

However, the primary motivation for this project extends beyond producing a competitive model or achieving a high leaderboard position. I am using the task as an opportunity to develop my understanding of data analysis, statistical relationships, machine learning algorithms, model evaluation, and the practical considerations involved in building predictive models.

The project is therefore experimental and continuously evolving. I expect to investigate new questions, formulate hypotheses, test different modelling approaches, and learn from both successful and unsuccessful experiments.

## Exploratory Data Analysis

My initial investigations focus on understanding the dataset and identifying relationships between its features and the target variable, `bank_account`.

### Rural and urban differences

One of the first observations was a difference in bank account ownership between rural and urban respondents.

I introduced two descriptive measures:

- **Rural No Account Rate (RNAR):** the proportion of rural respondents without a bank account.
- **Urban No Account Rate (UNAR):** the proportion of urban respondents without a bank account.

Using the observed counts:

\[
\text{RNAR} =
\frac{12,672}{12,672+1,671}\times100
\approx 88.35\%
\]

\[
\text{UNAR} =
\frac{7,540}{7,540+1,641}\times100
\approx 82.13\%
\]

The rural no-account rate is approximately **6.22 percentage points higher** than the urban no-account rate.

This observation motivated a further investigation into whether models trained on rural and urban observations exhibit differences in predictive performance.

### Age and bank account ownership

Another investigation considered respondents aged 18 or younger.

Among the 1,524 respondents in this group:

- 1,488 reported having no bank account.
- 36 reported having a bank account.
- Approximately 97.64% reported having no bank account.

This raises questions about the relationship between age and bank account ownership, which may warrant further investigation.

### Other relationships

I have also explored bank account ownership across combinations of:

- `location_type`
- `relationship_with_head`

Further investigations will consider other demographic and socioeconomic characteristics, including employment type, education level, household size, and access to mobile phones.

These observations are exploratory. Associations should not be interpreted as evidence of causation.

## Machine Learning Experiments

I have begun experimenting with supervised classification models using scikit-learn.

### Rural and urban comparisons

The first modelling experiment involves constructing two separate datasets:

- A rural dataset containing only observations with `location_type == "Rural"`.
- An urban dataset containing only observations with `location_type == "Urban"`.

The intention is to train and evaluate models independently on these populations and investigate whether their predictive performance differs.

The experiments currently use the same modelling procedures, hyperparameter search spaces, and evaluation configuration to make the results more comparable.

### Classification algorithms

The initial set of algorithms includes:

1. K-Nearest Neighbors (KNN)
2. Random Forest
3. Logistic Regression
4. Stochastic Gradient Descent (SGD) Classifier

### Preprocessing and model selection

The current preprocessing approach uses:

- `OneHotEncoder` for categorical features.
- Passthrough transformation for numerical features.
- `ColumnTransformer` to apply transformations to the appropriate columns.
- `Pipeline` to combine preprocessing and classification.

Hyperparameter optimization is performed using `RandomizedSearchCV`, with five-fold cross-validation.

The following quantities are recorded for each model:

- Best cross-validation score.
- Training accuracy.
- Test accuracy.

The experiments use stratified train/test splitting and a fixed random state for reproducibility.

## Questions and Hypotheses Under Investigation

An important part of this project is developing questions about the data and attempting to investigate them empirically.

Some initial questions include:

- **Age:** Is bank account ownership substantially less common among respondents aged 18 or younger? How does ownership vary across different age groups?
- **Employment:** How strongly is bank account ownership associated with job type? Are some employment categories substantially more likely to have bank accounts than others?
- **Residence:** Does the relationship between demographic characteristics and bank account ownership differ between rural and urban populations?
- **Education:** Is higher educational attainment associated with a greater likelihood of bank account ownership?
- **Household characteristics:** Do household size and relationship with the household head provide useful predictive information?
- **Mobile phone access:** How strongly is access to a mobile phone associated with bank account ownership?

These are questions to investigate, not conclusions already established. New hypotheses and experiments will be added as the project develops.

## Tools and Technologies

- **Python** — general programming and analysis.
- **pandas** — data manipulation, filtering, grouping, and statistical summaries.
- **Matplotlib** — data visualisation.
- **scikit-learn** — preprocessing, classification, cross-validation, pipelines, and hyperparameter optimization.

## Project Philosophy

This is a work in progress, not a finished modelling solution.

I intend to approach the task through experimentation and investigation rather than simply applying algorithms until I obtain a satisfactory score.

That includes:

- Formulating hypotheses from observations.
- Testing assumptions against the data.
- Comparing different algorithms and modelling approaches.
- Understanding why models perform differently.
- Investigating underfitting, overfitting, and generalisation.
- Learning new statistical and machine learning techniques along the way.

Not every experiment is expected to produce an improvement. Failed approaches, unexpected results, and observations that challenge initial assumptions are all part of the learning process.

## Project Status

**Ongoing — exploratory data analysis and comparative classification experiments.**

Work completed so far includes initial exploratory analysis, investigation of rural/urban differences, examination of age-related patterns, and the implementation of preliminary classification experiments using separate rural and urban datasets.

Future work will include completing these experiments, investigating additional hypotheses, experimenting with other modelling techniques, and eventually training models on the complete dataset.

The scope of this project is intentionally open-ended. Its direction will evolve as new questions arise and new things are learned.