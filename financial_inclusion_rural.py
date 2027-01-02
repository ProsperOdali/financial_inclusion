"""This program trains several classifers on part of the original dataset. In particular,this program
trains several model on the dataset whose instances have the location_type equal to Rural. The
reason for this is to see if there is any significant difference between model trained here and
model trained on the dataset whose instance have the location_type equal to Urban, since there
is a about a 6% difference in the RNAR and UNAR quantities.
"""

import joblib
import numpy as np
import pandas as pd
from time import perf_counter
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.model_selection import train_test_split, RandomizedSearchCV

RANDOM_STATE = 42 

# Import data and extract parts of interest
df = pd.read_csv("Train.csv")
df_rural = df[df["location_type"] == "Rural"]

# Drop uniqueid columns
df_rural = df_rural.drop(columns=["uniqueid"])

# Extract target from the dataset and then drop it
y = df_rural["bank_account"].map({"Yes": 1, "No": 0})
df_rural = df_rural.drop(columns=["bank_account"])

# Separate into numerical and categorical features
num_attribs = df_rural.select_dtypes(include=["number"]).columns
cat_attribs = df_rural.select_dtypes(exclude=["number"]).columns

# Define column transformer
column_transformer = ColumnTransformer([
    ("cat", OneHotEncoder(), cat_attribs),
    ("num", "passthrough", num_attribs)
])

# Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(
    df_rural, y, stratify=y, shuffle=True, random_state=RANDOM_STATE
)


model = {
    "KNN": Pipeline([
        ("preprocessing", column_transformer),
        ("classifier", KNeighborsClassifier())
    ]),
    "Random Forest": Pipeline([
        ("preprocessing", column_transformer),
        ("classifier", RandomForestClassifier(random_state=RANDOM_STATE))
    ]),
    "Logistic Regression": Pipeline([
        ("preprocessing", column_transformer),
        ("classifier", LogisticRegression(random_state=RANDOM_STATE))
    ]),
    "SGD Classifier": Pipeline([
        ("preprocessing", column_transformer),
        ("classifier", SGDClassifier(random_state=RANDOM_STATE))
    ])
}

# Define hyperparameter search space
parameter_space = {
    "KNN": {
        "classifier__n_neighbors": range(1, 21),
        "classifier__weights": ["uniform", "distance"],
        "classifier__algorithm": ["auto", "brute"],

    },
    "Random Forest": {
        "classifier__max_depth": [None, 1, 5, 10, 20],
        "classifier__n_estimators": [5, 10, 20, 50, 100, 200, 500],
        "classifier__max_features": ["sqrt", "log2", None]

    },
    "Logistic Regression": {"classifier__alpha": np.logspace(-4, 2, 20)},
    "SGD Classifier": {"classifier__alpha": np.logspace(-4, 2, 20)}
}

results = {}
best_classfiers = {}



# Use RandomizedSearchCV to fit and tune the model
start_time = perf_counter()
for name, estimator in model.items():
    randomized_search = RandomizedSearchCV(
        estimator=estimator,
        param_distributions=parameter_space[name],
        n_iter=72,
        cv=5,
        scoring="accuracy",
        n_jobs=-1,
        random_state=RANDOM_STATE
)
    randomized_search.fit(X_train, y_train)
    results[name] = {
        "Best CV score": randomized_search.best_score_,
        "Training score": randomized_search.score(X_train, y_train),
        "Test score": randomized_search.score(X_test, y_test),
        "Parameter configuration": randomized_search.best_params_
    }
    best_classfiers[name] = randomized_search.best_estimator_
end_time = perf_counter()

for name, estimator in best_classfiers.items():
    joblib.dump(estimator, f"{name}_rural.pkl")

pd.DataFrame(results).T.to_csv("classifier_results_rural.csv")
print(f"Loop for RandomizedSearchCV took {end_time - start_time} seconds!")