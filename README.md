## Project Overview

This project explores a classification task involving bank account ownership. The goal is to investigate patterns in the data and develop a machine learning model that can predict whether an individual has a bank account.

The initial work focuses on exploratory data analysis (EDA), particularly the relationship between bank account ownership and demographic or household characteristics.

## Problem Statement

Access to formal financial services is not uniform across populations. Factors such as age, place of residence, and household relationships may be associated with whether an individual owns a bank account.

This project investigates these relationships and uses the findings to inform a classification model.

## Exploratory Data Analysis

The initial analysis examines the relationship between bank account ownership and rural/urban residence.

Two descriptive measures are defined:

- **Rural No Account Rate (RNAR):** the proportion of rural respondents who do not have a bank account.
- **Urban No Account Rate (UNAR):** the proportion of urban respondents who do not have a bank account.

Using the observed counts:


$$\text{RNAR} = \frac{12,672}{12,672 + 1,671} \times 100 \approx 88.35\%
$$

$\quad$

$$
\text{UNAR} = \frac{7,540}{7,540 + 1,641} \times 100 \approx 82.13\%
$$

The rural no-account rate is therefore approximately **6.22 percentage points higher** than the urban no-account rate.

This is an observed association, not evidence that rural residence causes lower bank account ownership.

### Age and household relationship

A further investigation considers respondents aged 18 or younger.

Among the 1,524 respondents in this age group:

- 1,488 reported having no bank account.
- 36 reported having a bank account.
- Approximately 97.64% reported having no bank account.

The analysis also examines bank account ownership across combinations of:
- `location_type`
- `relationship_with_head`

These are exploratory findings and should be validated against sample sizes and, where appropriate, statistical tests.

## Visualisation and Analysis Tools

The analysis uses Python, particularly:

- **pandas** for data manipulation, filtering, grouping, and contingency tables.
- **Matplotlib** for data visualisation.
- **scikit-learn** for subsequent model development and evaluation.

Examples of analytical techniques used include:

- `pd.crosstab()` for examining relationships between categorical variables.
- Boolean indexing for filtering observations.
- Row-normalised contingency tables for comparing proportions across groups.
- Descriptive statistics for examining variable distributions.

## Machine Learning Approach

The task is treated as a supervised classification problem.

The intended workflow is:

1. Inspect the dataset, its columns, data types, and target distribution.
2. Perform exploratory data analysis.
3. Investigate potentially informative relationships between features and the target.
4. Identify and handle missing values and categorical variables.
5. Establish baseline classification models.
6. Train and compare suitable models.
7. Evaluate model performance using metrics appropriate to the competition's evaluation criterion.
8. Investigate errors and improve the modelling approach.

No model performance claims are made at this exploratory stage.

## Important Considerations

- Observed relationships do not establish causation.
- Group percentages should always be considered alongside their underlying sample counts.
- Features that appear strongly associated with the target should be checked for target leakage.
- Any preprocessing that learns from data must be fitted using training data only, ideally within a cross-validation pipeline.
- Model selection should be based on validation performance rather than assumptions about which algorithm is likely to perform best.

## Project Status

**Current stage:** Exploratory data analysis.

The initial analysis has examined rural/urban differences in bank account ownership and patterns among younger respondents. Further data inspection, preprocessing, baseline modelling, and validation remain to be completed.

## Technologies

- Python
- pandas
- Matplotlib
- scikit-learn
"""