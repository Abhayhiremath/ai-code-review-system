import pandas as pd
import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer

PROCESSED_PATH = "data/processed/"
MODEL_PATH = "models/"

def vectorize():
    print("🔄 Loading cleaned data...")

    train_df = pd.read_csv(PROCESSED_PATH + "train_cleaned.csv")

    print("📊 Train:", train_df.shape)

    X = train_df["code"]

    # TF-IDF Vectorizer
    vectorizer = TfidfVectorizer(max_features=5000)

    X_vec = vectorizer.fit_transform(X)

    # Create models folder
    os.makedirs(MODEL_PATH, exist_ok=True)

    # Save vectorizer
    with open(MODEL_PATH + "vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)

    print("✅ Vectorizer created and saved!")


if __name__ == "__main__":
    vectorize()