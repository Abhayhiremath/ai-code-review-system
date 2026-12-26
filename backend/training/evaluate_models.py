import pandas as pd
import pickle
import joblib

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Load Test Data
test_df = pd.read_csv("../data/processed/test_cleaned.csv")

with open("../models/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

X_test = vectorizer.transform(test_df["code"])
y_test = test_df["label"]

models = {
    "Logistic Regression": "../models/saved_models/logistic_regression.pkl",
    "Naive Bayes": "../models/saved_models/naive_bayes.pkl",
    "Random Forest": "../models/saved_models/random_forest.pkl",
    "SVM": "../models/saved_models/svm.pkl"
}

results = []

for name, path in models.items():
    model = joblib.load(path)

    y_pred = model.predict(X_test)

    results.append([
        name,
        accuracy_score(y_test, y_pred),
        precision_score(y_test, y_pred, average="weighted", zero_division=0),
        recall_score(y_test, y_pred, average="weighted", zero_division=0),
        f1_score(y_test, y_pred, average="weighted", zero_division=0)
    ])

results_df = pd.DataFrame(
    results,
    columns=["Model", "Accuracy", "Precision", "Recall", "F1 Score"]
)

print("\nMODEL COMPARISON\n")
print(results_df)

print("\nBest Model:")
print(results_df.loc[results_df["Accuracy"].idxmax()])