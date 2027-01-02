# Experimental Results: Financial Inclusion Prediction

**Status:** Work in progress  
**Evaluation metric:** Accuracy  
**Models:** K-Nearest Neighbors (KNN), Random Forest, Logistic Regression, and SGD Classifier

## 1. Overview

This document presents the results of preliminary classification experiments investigating the prediction of bank-account ownership among individuals in rural and urban populations.

The experiments are conducted separately for the two populations to investigate whether the predictive performance of different classification algorithms varies between them.

Four classification algorithms are currently under investigation:

- K-Nearest Neighbors (KNN)
- Random Forest
- Logistic Regression
- Stochastic Gradient Descent (SGD) Classifier

Model selection involves cross-validation and hyperparameter search. The selected models are subsequently evaluated using their training and test scores.

The evaluation metric used throughout these experiments is **accuracy**.

These results are preliminary. Further experiments, hypotheses and model evaluations will be added as the investigation progresses.

## 2. Results

### 2.1 Urban Population

The following results were obtained from the experiments conducted on the urban population.

| Model | Best CV Accuracy | Training Accuracy | Test Accuracy |
|---|---:|---:|---:|
| KNN | 0.8375 | 0.8671 | 0.8419 |
| Random Forest | 0.8700 | 0.8973 | 0.8737 |
| Logistic Regression | 0.8702 | 0.8691 | **0.8746** |
| SGD Classifier | 0.8212 | 0.8212 | 0.8214 |

**Selected hyperparameters:**

| Model | Hyperparameters |
|---|---|
| KNN | `n_neighbors=8`, `weights='uniform'`, `algorithm='brute'` |
| Random Forest | `n_estimators=500`, `max_features='log2'`, `max_depth=10` |
| Logistic Regression | `alpha=0.0008858668` |
| SGD Classifier | `alpha=0.0001` |

Logistic Regression achieved the highest test accuracy of approximately **87.46%**, narrowly outperforming Random Forest at approximately 87.37%.

The training, cross-validation and test scores of Logistic Regression are relatively close, suggesting good generalisation under the current evaluation procedure.

Random Forest achieved a higher training accuracy than test accuracy, indicating a modest generalisation gap.

### 2.2 Rural Population

The following results were obtained from the experiments conducted on the rural population.

| Model | Best CV Accuracy | Training Accuracy | Test Accuracy |
|---|---:|---:|---:|
| KNN | 0.8876 | 0.8885 | 0.8871 |
| Random Forest | **0.8984** | 0.9095 | **0.8971** |
| Logistic Regression | 0.8963 | 0.8952 | **0.8971** |
| SGD Classifier | 0.8839 | 0.8835 | 0.8834 |

**Selected hyperparameters:**

| Model | Hyperparameters |
|---|---|
| KNN | `n_neighbors=19`, `weights='uniform'`, `algorithm='brute'` |
| Random Forest | `n_estimators=500`, `max_features='log2'`, `max_depth=10` |
| Logistic Regression | `alpha=0.0001` |
| SGD Classifier | `alpha=0.0162377674` |

Random Forest and Logistic Regression achieved identical test accuracies of approximately **89.71%**.

Random Forest achieved the highest cross-validation accuracy, approximately 89.84%, while Logistic Regression exhibited a smaller difference between its training and test scores.

KNN also demonstrated relatively consistent performance across training, cross-validation and test evaluation.

## 3. Urban–Rural Comparison

The table below compares the test accuracy obtained by each algorithm across the two populations.

| Model | Urban Accuracy | Rural Accuracy | Difference |
|---|---:|---:|---:|
| KNN | 84.19% | 88.71% | +4.52 percentage points |
| Random Forest | 87.37% | 89.71% | +2.34 percentage points |
| Logistic Regression | 87.46% | 89.71% | +2.25 percentage points |
| SGD Classifier | 82.14% | 88.34% | +6.20 percentage points |

All four algorithms achieved higher test accuracy on the rural population than on the urban population.

The largest difference was observed with SGD Classifier, while Random Forest and Logistic Regression exhibited comparatively smaller differences.

This observation raises interesting questions about differences in the underlying feature distributions, class distributions and relationships between demographic or socioeconomic characteristics and bank-account ownership across the two populations.

However, these results alone do not establish why the differences occur. Further investigation is necessary.

## 4. Preliminary Observations

Several observations can be made from the current experiments:

1. **Logistic Regression is competitive with Random Forest.** Despite its relative simplicity, Logistic Regression achieved the highest urban test accuracy and matched Random Forest on the rural test set.

2. **The rural classification task currently exhibits higher accuracy.** Every evaluated algorithm performed better on the rural test set. The underlying reasons remain to be investigated.

3. **SGD Classifier currently performs less favourably.** It achieved the lowest test accuracy in both populations, although its performance was relatively consistent across training and test evaluation.

4. **The observed generalisation gaps are generally modest.** None of the selected models exhibits an especially large discrepancy between training and test accuracy in the current experiments.

These observations are preliminary and should not be interpreted as definitive conclusions about the relative predictability of the two populations.

## 5. Further Experiments and Research Questions

The investigation is ongoing. Several hypotheses and research questions remain to be explored.

Some potential directions include:

- Investigating the relationship between age and bank-account ownership. For example, is bank-account ownership substantially less common among individuals aged 18 or below?
- Investigating the relationship between employment type and bank-account ownership.
- Examining whether certain employment categories are more strongly associated with bank-account ownership in rural populations than in urban populations.
- Comparing the distributions of important demographic and socioeconomic variables across the two populations.
- Investigating the types of observations misclassified by each algorithm.
- Comparing confusion matrices, precision, recall and F1-scores to obtain a more detailed understanding of classification errors.
- Examining feature importance and model coefficients to understand which variables contribute most to predictions.
- Investigating whether differences in model performance between the two populations are statistically meaningful.

Additional algorithms, feature transformations and hyperparameter configurations may also be explored.

## 6. Limitations and Cautions

The current results should be interpreted with the following considerations:

- Accuracy alone does not describe the distribution of classification errors. In particular, it does not reveal whether one class is being predicted substantially better than the other.
- Differences in class distributions between the rural and urban datasets may influence the observed accuracy scores.
- Test-set performance is subject to sampling variation. A single train–test evaluation is insufficient to establish that one population is inherently easier to classify.
- The current hyperparameter configurations represent the best configurations found within the parameter spaces explored so far. They are not necessarily globally optimal.
- Further validation is required before drawing strong conclusions about model performance.

## 7. Current Conclusion

The preliminary experiments indicate that Logistic Regression and Random Forest are the strongest performers among the four algorithms investigated so far.

Logistic Regression achieved approximately 87.46% test accuracy on the urban population, while both Logistic Regression and Random Forest achieved approximately 89.71% on the rural population.

An interesting pattern is that all four algorithms performed better on the rural dataset.

The next phase of the investigation will focus less on accuracy alone and more on understanding the relationships between the available features, the differences between the two populations, and the specific classification errors made by the models.

**This document will be updated as further experiments are conducted.**