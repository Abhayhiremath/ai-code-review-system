import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer

# Sample dataset
codes = [
    "print('hello')",
    "for i in range(10): print(i)",
    "if x==1 print(x)",  # bad syntax
    "while True print('loop')"  # bad
]

labels = [1, 1, 0, 0]

# Vectorizer
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(codes)

# Model
model = RandomForestClassifier()
model.fit(X, labels)

# Save properly
with open("models/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

with open("models/saved_models/random_forest.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model recreated successfully")