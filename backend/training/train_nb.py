import pandas as pd
import joblib
import pickle
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

train_df = pd.read_csv("data/processed/train_cleaned.csv")
test_df = pd.read_csv("data/processed/test_cleaned.csv")

with open("models/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

X_train = vectorizer.transform(train_df["code"])
y_train = train_df["label"]

X_test = vectorizer.transform(test_df["code"])
y_test = test_df["label"]

model = MultinomialNB()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("📊 NB Accuracy:", accuracy_score(y_test, y_pred))

joblib.dump(model, "models/saved_models/naive_bayes.pkl")

print("✅ NB model saved")