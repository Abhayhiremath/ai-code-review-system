import pandas as pd
import joblib
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

train_df = pd.read_csv("data/processed/train_cleaned.csv")
test_df = pd.read_csv("data/processed/test_cleaned.csv")

with open("models/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

X_train = vectorizer.transform(train_df["code"])
y_train = train_df["label"]

X_test = vectorizer.transform(test_df["code"])
y_test = test_df["label"]

model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("📊 RF Accuracy:", accuracy_score(y_test, y_pred))

joblib.dump(model, "models/saved_models/random_forest.pkl")

print("✅ RF model saved")